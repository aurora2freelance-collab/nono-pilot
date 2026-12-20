/*
 * Jot 2.5D inspection stage
 * -------------------------
 * One unlit textured plane per layer from ./layers/manifest.json, stacked with
 * small depth offsets over a paper studio backdrop. If the manifest is missing
 * (the 2D artist may still be drawing), a labeled placeholder stack is shown
 * and the page polls until the real manifest appears, then swaps itself.
 *
 * No build step: `three` resolves through the import map in stage.html.
 */

import * as THREE from 'three';

/* --------------------------------------------------------------- palette */

const PALETTE = {
  ink: '#1E1B1B',
  paper: '#F7F2E8',
  floor: '#EFE7D8',
  ochre: '#C08A3E',
  rust: '#8C321B',
  moss: '#23584A',
  blue: '#1A5A9B',
  blush: '#E8A79B',
};

/* ---------------------------------------------------------------- config */

const MANIFEST_URL = './layers/manifest.json';
const MANIFEST_RETRY_MS = 2000;

// Manifest z (0 = back, 1 = front) -> world depth, in units. Total spread is
// 0.05 world units, well inside the 0.05 limit logged in ART-DIRECTION.md §10.
const Z_STEP = 0.05;
const EXPLODE_MULTIPLIER = 6;

// Character framing: the brief's character is ~66-70% of the 1600px artboard
// height, and stands 4 world units tall.
const CHARACTER_HEIGHT = 4;
const ARTBOARD_CONTENT_FILL = 0.7;
const MAX_PLANE_HEIGHT = 6.5;
const CHAR_WIDTH = 2; // used only to size the contact shadow

const IDLE = { bob: 0.03, period: 4, breath: 0.006 };

const CAMERA = {
  fov: 30,
  position: new THREE.Vector3(0, 2.2, 9),
  target: new THREE.Vector3(0, 2.0, 0),
  zoomMin: 6.8,
  zoomMax: 11.5,
};

const ORBIT_LIMITS = {
  yaw: THREE.MathUtils.degToRad(8),
  pitch: THREE.MathUtils.degToRad(4),
};

const DAMP = { orbit: 4, zoom: 6, explode: 5 };

/* ------------------------------------------------------------------- dom */

const dom = {
  canvas: document.getElementById('stage'),
  name: document.getElementById('hud-name'),
  count: document.getElementById('hud-count'),
  source: document.getElementById('hud-source'),
  status: document.getElementById('hud-status'),
  legend: document.getElementById('legend'),
  legendList: document.getElementById('legend-list'),
  explode: document.getElementById('explode'),
};

/* -------------------------------------------------------------- renderer */

const renderer = new THREE.WebGLRenderer({ canvas: dom.canvas, antialias: true });
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.NoToneMapping;
renderer.setClearColor(PALETTE.paper, 1);

const scene = new THREE.Scene();
scene.name = 'inspection-stage';

const camera = new THREE.PerspectiveCamera(CAMERA.fov, 1, 0.1, 100);

const maxAnisotropy = Math.min(8, renderer.capabilities.getMaxAnisotropy());

const baseRadius = CAMERA.position.distanceTo(CAMERA.target);
const basePitch = Math.asin((CAMERA.position.y - CAMERA.target.y) / baseRadius);

const orbit = {
  yaw: 0,
  pitch: 0,
  yawTarget: 0,
  pitchTarget: 0,
  radius: baseRadius,
  radiusTarget: baseRadius,
};

/* ------------------------------------------------------- motion prefs */

const motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
let reducedMotion = motionQuery.matches;
motionQuery.addEventListener?.('change', (event) => {
  reducedMotion = event.matches;
});

/* ---------------------------------------------------------------- state */

const textureLoader = new THREE.TextureLoader();
let stack = null;
let explode = 0;
let explodeTarget = 0;

/* ---------------------------------------------------------------- stage */

function buildStage() {
  scene.add(buildBackdrop());
  scene.add(buildGround());
  scene.add(buildContactShadow());
  scene.add(buildLights());
}

function buildLights() {
  const group = new THREE.Group();
  group.name = 'stage-lights';

  // Warm key from the upper-right (the same side the 2D art keys from).
  const key = new THREE.DirectionalLight(0xffe3c2, 0.9);
  key.position.set(5, 7, 4);

  const ambient = new THREE.AmbientLight(0xf7f2e8, 0.35);

  group.add(key, ambient);
  return group;
}

function buildBackdrop() {
  const geometry = new THREE.PlaneGeometry(30, 18);
  const material = new THREE.ShaderMaterial({
    name: 'backdrop',
    uniforms: {
      uPaper: { value: new THREE.Color(PALETTE.paper) },
      uInk: { value: new THREE.Color(PALETTE.ink) },
      uFloor: { value: new THREE.Color(PALETTE.floor) },
      uGridSpacing: { value: 0.75 },
      uGridAlpha: { value: 0.03 },
      uVignette: { value: 0.06 },
    },
    vertexShader: BACKDROP_VERTEX,
    fragmentShader: BACKDROP_FRAGMENT,
    depthWrite: false,
  });

  const mesh = new THREE.Mesh(geometry, material);
  mesh.name = 'backdrop';
  mesh.position.set(0, 2, -3);
  mesh.renderOrder = 0;
  return mesh;
}

function buildGround() {
  const geometry = new THREE.PlaneGeometry(44, 12);
  const material = new THREE.MeshStandardMaterial({
    color: PALETTE.floor,
    roughness: 1,
    metalness: 0,
    transparent: true,
    alphaMap: makeGroundFadeTexture(),
    depthWrite: true,
  });

  const mesh = new THREE.Mesh(geometry, material);
  mesh.name = 'ground';
  mesh.rotation.x = -Math.PI / 2;
  mesh.position.set(0, 0, 3); // spans z = -3 (backdrop) .. z = +9 (camera)
  mesh.renderOrder = 1;
  return mesh;
}

// Alpha mask that fades the floor into the backdrop at its far edge so no
// horizon line is visible. v = 1 is the far edge (z = -3), v = 0 the near edge.
function makeGroundFadeTexture() {
  const canvas = document.createElement('canvas');
  canvas.width = 4;
  canvas.height = 256;
  const ctx = canvas.getContext('2d');
  const gradient = ctx.createLinearGradient(0, 0, 0, 256);
  gradient.addColorStop(0, '#000000'); // far edge: fully transparent
  gradient.addColorStop(0.17, '#000000');
  gradient.addColorStop(1, '#ffffff'); // near camera: fully opaque
  ctx.fillStyle = gradient;
  ctx.fillRect(0, 0, 4, 256);

  const texture = new THREE.CanvasTexture(canvas);
  texture.colorSpace = THREE.NoColorSpace;
  return texture;
}

function buildContactShadow() {
  const width = 1.9 * CHAR_WIDTH;
  const depth = 0.6 * CHAR_WIDTH;

  const geometry = new THREE.PlaneGeometry(width, depth);
  const material = new THREE.ShaderMaterial({
    name: 'contact-shadow',
    uniforms: {
      uInk: { value: new THREE.Color(PALETTE.ink) },
      uOpacity: { value: 0.12 },
      uCore: { value: 0.4 },
    },
    vertexShader: SIMPLE_VERTEX,
    fragmentShader: SHADOW_FRAGMENT,
    transparent: true,
    depthTest: false,
    depthWrite: false,
  });

  const mesh = new THREE.Mesh(geometry, material);
  mesh.name = 'contact-shadow';
  mesh.rotation.x = -Math.PI / 2;
  mesh.position.set(0, 0, 0.1);
  mesh.renderOrder = 3;
  return mesh;
}

/* -------------------------------------------------------------- shaders */

const SIMPLE_VERTEX = /* glsl */ `
  varying vec2 vUv;
  void main() {
    vUv = uv;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

const BACKDROP_VERTEX = /* glsl */ `
  varying vec2 vUv;
  varying vec3 vWorldPosition;
  void main() {
    vUv = uv;
    vec4 worldPosition = modelMatrix * vec4(position, 1.0);
    vWorldPosition = worldPosition.xyz;
    gl_Position = projectionMatrix * viewMatrix * worldPosition;
  }
`;

const BACKDROP_FRAGMENT = /* glsl */ `
  uniform vec3 uPaper;
  uniform vec3 uInk;
  uniform vec3 uFloor;
  uniform float uGridSpacing;
  uniform float uGridAlpha;
  uniform float uVignette;
  varying vec2 vUv;
  varying vec3 vWorldPosition;

  void main() {
    vec3 color = uPaper;

    // Floor band: soft darkening near the ground, no horizon line.
    float floorMix = smoothstep(0.445, 0.30, vUv.y) * 0.45;
    color = mix(color, uFloor, floorMix);

    // Dot grid in world space, antialiased by screen-space derivative.
    vec2 grid = vWorldPosition.xy / uGridSpacing;
    vec2 cell = fract(grid) - 0.5;
    float dist = length(cell);
    float aa = fwidth(dist) * 1.5;
    float dotMask = 1.0 - smoothstep(0.022 - aa, 0.022 + aa, dist);
    color = mix(color, uInk, dotMask * uGridAlpha);

    // Radial vignette toward the frame edges.
    vec2 centered = (vUv - 0.5) * vec2(1.0, 1.15);
    float vignette = smoothstep(0.32, 0.95, length(centered)) * uVignette;
    color = mix(color, uInk, vignette);

    gl_FragColor = vec4(color, 1.0);
    #include <colorspace_fragment>
  }
`;

const SHADOW_FRAGMENT = /* glsl */ `
  uniform vec3 uInk;
  uniform float uOpacity;
  uniform float uCore;
  varying vec2 vUv;

  void main() {
    // SDF ellipse, centre nudged lower-left to agree with the upper-right key.
    vec2 point = (vUv - vec2(0.44, 0.44)) * 2.0;
    float dist = length(point);
    float alpha = 1.0 - smoothstep(uCore, 1.0, dist);
    // Keep the plane border invisible.
    alpha *= smoothstep(0.0, 0.06, min(min(vUv.x, vUv.y), min(1.0 - vUv.x, 1.0 - vUv.y)));
    gl_FragColor = vec4(uInk, alpha * uOpacity);
    #include <colorspace_fragment>
  }
`;

/* -------------------------------------------------------------- manifest */

async function tryLoadManifest() {
  try {
    const response = await fetch(MANIFEST_URL, { cache: 'no-store' });
    if (!response.ok) return null;
    const data = await response.json();
    return isValidManifest(data) ? data : null;
  } catch {
    return null;
  }
}

function isValidManifest(data) {
  if (!data || typeof data !== 'object') return false;
  const master = data.master;
  if (!master || !Number.isFinite(master.width) || !Number.isFinite(master.height)) return false;
  if (master.width <= 0 || master.height <= 0) return false;
  if (!Array.isArray(data.layers) || data.layers.length === 0) return false;
  return data.layers.every(
    (layer) => layer && typeof layer.name === 'string' && Number.isFinite(layer.z),
  );
}

// Anchor may be { x, y } normalized (0..1) or [x, y] pixels (ART-DIRECTION §7).
function resolveAnchor(manifest) {
  const master = manifest.master ?? { width: 1200, height: 1600 };
  const raw = manifest.anchor;

  if (Array.isArray(raw) && raw.length >= 2 && Number.isFinite(raw[0]) && Number.isFinite(raw[1])) {
    return { x: clamp01(raw[0] / master.width), y: clamp01(raw[1] / master.height) };
  }
  if (raw && Number.isFinite(raw.x) && Number.isFinite(raw.y)) {
    return {
      x: clamp01(raw.x > 1 ? raw.x / master.width : raw.x),
      y: clamp01(raw.y > 1 ? raw.y / master.height : raw.y),
    };
  }
  return { x: 0.5, y: 1 };
}

// Height of the full artboard plane in world units. A bottom-anchored image is
// assumed to be cropped tight to the character; an artboard-anchored one keeps
// the brief's ~70% content fill so the character itself lands at 4 units.
function resolvePlaneHeight(anchorY) {
  const tight = anchorY > 0.98;
  const fill = tight ? 1 : ARTBOARD_CONTENT_FILL;
  return Math.min(CHARACTER_HEIGHT / fill, MAX_PLANE_HEIGHT);
}

/* ----------------------------------------------------------- placeholder */

const PLACEHOLDER_CANVAS = { width: 480, height: 640 };

const PLACEHOLDER_PARTS = [
  { name: 'tail', z: 0.02, rect: [0.63, 0.5, 0.27, 0.13], color: PALETTE.rust },
  { name: 'wing-far', z: 0.06, rect: [0.56, 0.36, 0.18, 0.2], color: PALETTE.moss },
  { name: 'leg-far', z: 0.1, rect: [0.43, 0.65, 0.05, 0.16], color: PALETTE.ochre },
  { name: 'foot-far', z: 0.14, rect: [0.36, 0.79, 0.14, 0.06], color: PALETTE.ochre },
  { name: 'body', z: 0.3, rect: [0.33, 0.36, 0.34, 0.28], color: PALETTE.ochre },
  { name: 'breast', z: 0.34, rect: [0.3, 0.43, 0.17, 0.15], color: PALETTE.paper },
  { name: 'head', z: 0.5, rect: [0.31, 0.14, 0.37, 0.22], color: PALETTE.ochre },
  { name: 'beak', z: 0.54, rect: [0.66, 0.21, 0.13, 0.05], color: PALETTE.rust },
  { name: 'eye', z: 0.6, rect: [0.4, 0.18, 0.13, 0.09], color: PALETTE.paper },
  { name: 'brow', z: 0.63, rect: [0.37, 0.145, 0.2, 0.03], color: PALETTE.ink },
  { name: 'wing-near', z: 0.68, rect: [0.52, 0.42, 0.2, 0.22], color: PALETTE.moss },
  { name: 'leg-near', z: 0.72, rect: [0.5, 0.65, 0.05, 0.16], color: PALETTE.ochre },
  { name: 'foot-near', z: 0.76, rect: [0.46, 0.79, 0.14, 0.06], color: PALETTE.ochre },
  { name: 'pencil', z: 0.84, rect: [0.64, 0.46, 0.2, 0.035], color: PALETTE.blue },
  { name: 'decor', z: 0.96, rect: [0.79, 0.08, 0.13, 0.08], color: PALETTE.blush },
];

function makePlaceholderManifest() {
  return {
    character: 'Jot',
    placeholder: true,
    master: { width: 1200, height: 1600 },
    scale: 2,
    anchor: { x: 0.5, y: 1360 / 1600 },
    layers: PLACEHOLDER_PARTS.map((part) => ({
      name: part.name,
      file: null,
      z: part.z,
      rect: part.rect,
      color: part.color,
    })),
  };
}

function makePlaceholderTexture(layer) {
  const { width, height } = PLACEHOLDER_CANVAS;
  const canvas = document.createElement('canvas');
  canvas.width = width;
  canvas.height = height;
  const ctx = canvas.getContext('2d');

  const [rx, ry, rw, rh] = layer.rect ?? [0.2, 0.2, 0.6, 0.6];
  const x = rx * width;
  const y = ry * height;
  const w = rw * width;
  const h = rh * height;
  const color = layer.color ?? PALETTE.ochre;

  roundRectPath(ctx, x, y, w, h, Math.min(w, h) * 0.18);
  ctx.fillStyle = withAlpha(color, 0.82);
  ctx.fill();
  ctx.lineWidth = 2.5;
  ctx.strokeStyle = PALETTE.ink;
  ctx.stroke();

  const textColor = readableInk(color);
  const label = layer.name;
  const fontSize = Math.max(10, Math.min(18, h * 0.34, w / (label.length * 0.66)));

  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillStyle = textColor;
  ctx.font = `600 ${fontSize}px ui-monospace, Menlo, Consolas, monospace`;
  ctx.fillText(label, x + w / 2, y + h / 2 - (h > 34 ? fontSize * 0.35 : 0));

  if (h > 34) {
    ctx.font = `500 ${fontSize * 0.7}px ui-monospace, Menlo, Consolas, monospace`;
    ctx.fillText(`z ${layer.z.toFixed(2)}`, x + w / 2, y + h / 2 + fontSize * 0.75);
  }

  const texture = new THREE.CanvasTexture(canvas);
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.anisotropy = maxAnisotropy;
  return texture;
}

/* -------------------------------------------------------------- character */

function buildCharacter(manifest, { placeholder = false } = {}) {
  disposeCharacter();

  const master = manifest.master ?? { width: 1200, height: 1600 };
  const anchor = resolveAnchor(manifest);
  const planeHeight = resolvePlaneHeight(anchor.y);
  const planeWidth = planeHeight * (master.width / master.height);

  const group = new THREE.Group();
  group.name = 'character';
  const geometry = new THREE.PlaneGeometry(planeWidth, planeHeight);

  const layers = [...manifest.layers].sort((a, b) => (a.z ?? 0) - (b.z ?? 0));
  const records = [];

  layers.forEach((layer, index) => {
    const record = createLayer(layer, index, { geometry, planeWidth, planeHeight, anchor, placeholder });
    if (!record) return;
    records.push(record);
    group.add(record.mesh);
  });

  scene.add(group);
  stack = { group, geometry, records, placeholder, manifest };
  applyExplode();
  updateHud(manifest, records, placeholder);
}

function createLayer(layer, index, { geometry, planeWidth, planeHeight, anchor, placeholder }) {
  const material = new THREE.MeshBasicMaterial({
    transparent: true,
    depthWrite: false,
    alphaTest: 0.01,
    toneMapped: false,
    side: THREE.FrontSide,
  });

  const texture = placeholder ? makePlaceholderTexture(layer) : loadLayerTexture(layer, material);
  if (texture) material.map = texture;

  const mesh = new THREE.Mesh(geometry, material);
  mesh.name = `layer:${layer.name ?? index}`;

  const restZ = (layer.z ?? 0) * Z_STEP;
  mesh.position.set(
    (0.5 - anchor.x) * planeWidth,
    (anchor.y - 0.5) * planeHeight,
    restZ,
  );
  mesh.renderOrder = 10 + index;

  return { mesh, restZ, z: layer.z ?? 0, name: layer.name ?? `layer-${index}`, texture };
}

function loadLayerTexture(layer, material) {
  if (!layer.file) return null;

  const [primary, alternate] = layerUrls(layer.file);
  const texture = textureLoader.load(primary, onLoaded, undefined, onError);
  configureTexture(texture);

  function onLoaded() {
    material.needsUpdate = true;
  }

  function onError() {
    texture.dispose();
    if (!alternate || alternate === primary) {
      giveUp();
      return;
    }
    // Manifest-relative and page-relative paths both occur in the wild;
    // retry once with the other resolution before giving up.
    const retry = textureLoader.load(alternate, () => {
      configureTexture(retry);
      material.map = retry;
      material.needsUpdate = true;
    }, undefined, giveUp);
    configureTexture(retry);
  }

  function giveUp() {
    console.warn(`[stage] could not load layer texture: ${layer.file}`);
    material.map = null;
    material.visible = false;
    material.needsUpdate = true;
  }

  return texture;
}

function configureTexture(texture) {
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.anisotropy = maxAnisotropy;
  texture.minFilter = THREE.LinearMipmapLinearFilter;
  texture.magFilter = THREE.LinearFilter;
  return texture;
}

function layerUrls(file) {
  if (/^[a-z][a-z0-9+.-]*:/i.test(file) || file.startsWith('//')) return [file, file];

  const pageBase = new URL('./', window.location.href);
  const manifestDir = new URL('.', new URL(MANIFEST_URL, window.location.href));
  const pageUrl = new URL(file, pageBase).href;
  const manifestUrl = new URL(file, manifestDir).href;

  const looksPageRelative = /[/\\]/.test(file) || file.startsWith('.');
  return looksPageRelative ? [pageUrl, manifestUrl] : [manifestUrl, pageUrl];
}

function disposeCharacter() {
  if (!stack) return;

  const textures = new Set();
  stack.group.traverse((object) => {
    if (!object.isMesh) return;
    const material = object.material;
    if (material.map) textures.add(material.map);
    material.dispose();
  });
  textures.forEach((texture) => texture.dispose());
  stack.geometry.dispose();
  scene.remove(stack.group);
  stack = null;
}

function applyExplode() {
  if (!stack) return;
  const multiplier = 1 + (EXPLODE_MULTIPLIER - 1) * explode;
  stack.records.forEach((record) => {
    record.mesh.position.z = record.restZ * multiplier;
  });
}

/* ------------------------------------------------------------------- hud */

function updateHud(manifest, records, placeholder) {
  dom.name.textContent = manifest.character ?? 'Jot';
  dom.count.textContent = `${records.length} layer${records.length === 1 ? '' : 's'}`;
  dom.source.textContent = placeholder ? 'placeholder stack' : 'layers/manifest.json';

  dom.status.hidden = !placeholder;
  if (placeholder) {
    dom.status.textContent =
      'layers/manifest.json not found yet. Showing labeled placeholder panels in the contract depth order; the stage swaps to the real layers automatically when the manifest appears.';
  }

  dom.legendList.replaceChildren();
  records.forEach((record) => {
    const item = document.createElement('li');

    const rule = document.createElement('span');
    rule.className = 'rule';
    rule.style.width = `${12 + record.z * 26}px`;

    const name = document.createElement('span');
    name.className = 'name';
    name.textContent = record.name;

    const z = document.createElement('span');
    z.className = 'z';
    z.textContent = record.z.toFixed(2);

    item.append(rule, name, z);
    dom.legendList.append(item);
  });
}

function setExplode(next) {
  explodeTarget = next ? 1 : 0;
  dom.explode.setAttribute('aria-pressed', String(explodeTarget === 1));
  dom.legend.hidden = explodeTarget !== 1;
}

/* ----------------------------------------------------------- interaction */

function bindInteraction() {
  window.addEventListener('pointermove', (event) => {
    const nx = (event.clientX / window.innerWidth) * 2 - 1;
    const ny = (event.clientY / window.innerHeight) * 2 - 1;
    orbit.yawTarget = THREE.MathUtils.clamp(nx, -1, 1) * ORBIT_LIMITS.yaw;
    orbit.pitchTarget = THREE.MathUtils.clamp(-ny, -1, 1) * ORBIT_LIMITS.pitch;
  }, { passive: true });

  document.documentElement.addEventListener('pointerleave', () => {
    orbit.yawTarget = 0;
    orbit.pitchTarget = 0;
  });

  dom.canvas.addEventListener('wheel', (event) => {
    event.preventDefault();
    orbit.radiusTarget = THREE.MathUtils.clamp(
      orbit.radiusTarget + event.deltaY * 0.0012,
      CAMERA.zoomMin,
      CAMERA.zoomMax,
    );
  }, { passive: false });

  dom.explode.addEventListener('click', () => setExplode(explodeTarget !== 1));
  window.addEventListener('keydown', (event) => {
    if (event.key === 'e' || event.key === 'E') setExplode(explodeTarget !== 1);
  });

  window.addEventListener('resize', resize);
}

/* -------------------------------------------------------------- lifecycle */

function resize() {
  const width = window.innerWidth;
  const height = window.innerHeight;
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.setSize(width, height, false);
  camera.aspect = width / height;
  camera.updateProjectionMatrix();
}

function update(dt, time) {
  orbit.yaw = THREE.MathUtils.damp(orbit.yaw, orbit.yawTarget, DAMP.orbit, dt);
  orbit.pitch = THREE.MathUtils.damp(orbit.pitch, orbit.pitchTarget, DAMP.orbit, dt);
  orbit.radius = THREE.MathUtils.damp(orbit.radius, orbit.radiusTarget, DAMP.zoom, dt);
  explode = reducedMotion
    ? explodeTarget
    : THREE.MathUtils.damp(explode, explodeTarget, DAMP.explode, dt);

  const pitch = basePitch + orbit.pitch;
  camera.position.set(
    CAMERA.target.x + orbit.radius * Math.cos(pitch) * Math.sin(orbit.yaw),
    CAMERA.target.y + orbit.radius * Math.sin(pitch),
    CAMERA.target.z + orbit.radius * Math.cos(pitch) * Math.cos(orbit.yaw),
  );
  camera.lookAt(CAMERA.target);

  if (!stack) return;

  applyExplode();

  if (reducedMotion) {
    stack.group.position.y = 0;
    stack.group.scale.setScalar(1);
  } else {
    const phase = (time % IDLE.period) / IDLE.period;
    stack.group.position.y = Math.sin(phase * Math.PI * 2) * IDLE.bob;
    stack.group.scale.setScalar(1 + IDLE.breath * (0.5 - 0.5 * Math.cos(phase * Math.PI * 2)));
  }
}

let rafId = null;
let lastTime = 0;

function tick(now) {
  rafId = requestAnimationFrame(tick);
  const dt = Math.min((now - lastTime) / 1000 || 0, 1 / 20);
  lastTime = now;
  update(dt, now / 1000);
  renderer.render(scene, camera);
}

function startLoop() {
  if (rafId !== null) return;
  lastTime = performance.now();
  rafId = requestAnimationFrame(tick);
}

function stopLoop() {
  if (rafId === null) return;
  cancelAnimationFrame(rafId);
  rafId = null;
}

function pollForManifest() {
  window.setTimeout(async () => {
    const manifest = await tryLoadManifest();
    if (manifest) buildCharacter(manifest);
    else pollForManifest();
  }, MANIFEST_RETRY_MS);
}

async function boot() {
  resize();
  buildStage();
  bindInteraction();
  startLoop();

  document.addEventListener('visibilitychange', () => {
    if (document.hidden) stopLoop();
    else startLoop();
  });

  const manifest = await tryLoadManifest();
  if (manifest) {
    buildCharacter(manifest);
  } else {
    buildCharacter(makePlaceholderManifest(), { placeholder: true });
    pollForManifest();
  }
}

/* --------------------------------------------------------------- helpers */

function clamp01(value) {
  return Math.min(1, Math.max(0, value));
}

function withAlpha(hex, alpha) {
  const value = parseInt(hex.slice(1), 16);
  const r = (value >> 16) & 255;
  const g = (value >> 8) & 255;
  const b = value & 255;
  return `rgba(${r}, ${g}, ${b}, ${alpha})`;
}

function readableInk(hex) {
  const color = new THREE.Color(hex);
  const luminance = 0.2126 * color.r + 0.7152 * color.g + 0.0722 * color.b;
  return luminance > 0.25 ? PALETTE.ink : PALETTE.paper;
}

function roundRectPath(ctx, x, y, width, height, radius) {
  const r = Math.min(radius, width / 2, height / 2);
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.arcTo(x + width, y, x + width, y + height, r);
  ctx.arcTo(x + width, y + height, x, y + height, r);
  ctx.arcTo(x, y + height, x, y, r);
  ctx.arcTo(x, y, x + width, y, r);
  ctx.closePath();
}

boot();
