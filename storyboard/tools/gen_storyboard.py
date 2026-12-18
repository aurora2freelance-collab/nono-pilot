#!/usr/bin/env python3
"""Render NONO storyboard panels & visual-element sheets with local Playwright."""

from __future__ import annotations
import argparse, json, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright
from panels import PANELS, PROJ, SB, PANEL_DIR, SVG_DIR, TMP
from PIL import Image, ImageDraw, ImageFont

STORY = json.loads((PROJ / "storyboard.json").read_text())


def font(size, bold=False):
    files = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
        if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for f in files:
        if Path(f).exists():
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def render_svgs(jobs, browser, scale=1):
    """jobs: list of (svg_string, out_png_path, width, height)."""
    for i, (svg, out, w, h) in enumerate(jobs):
        out = Path(out)
        out.parent.mkdir(parents=True, exist_ok=True)
        page = browser.new_page(
            viewport={"width": w, "height": h}, device_scale_factor=scale
        )
        page.set_content(
            f"<!doctype html><html><head><style>html,body{{margin:0;padding:0;background:#F2E6CE}}svg{{display:block;width:{w}px;height:{h}px}}</style></head><body>{svg}</body></html>"
        )
        page.screenshot(path=str(out), type="jpeg", quality=88, clip={"x": 0, "y": 0, "width": w, "height": h})
        page.close()


def cmd_panels(ids=None):
    PANEL_DIR.mkdir(parents=True, exist_ok=True)
    SVG_DIR.mkdir(parents=True, exist_ok=True)
    TMP.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    jobs = []
    for sid, fn in PANELS.items():
        if ids and sid not in ids:
            continue
        svg = fn()
        (SVG_DIR / f"{sid}.svg").write_text(svg)
        jobs.append((svg, PANEL_DIR / f"{sid}.jpg", 1280, 720))
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, args=["--no-sandbox"])
        render_svgs(jobs, browser)
        browser.close()
    print(f"rendered {len(jobs)} panels in {time.time() - t0:.1f}s -> {PANEL_DIR}")


def make_contact_sheets():
    """4 contact sheets of 12 panels (last sheet 11) with metadata caption strips."""
    shots = STORY["shots"]
    by_id = {s["id"]: s for s in shots}
    cols, rows = 3, 4
    tw, th = 600, 337  # 16:9-ish panel width (plus caption)
    cap_h = 92
    pad = 22
    per = cols * rows
    sheets = [shots[i : i + per] for i in range(0, len(shots), per)]
    out_paths = []
    for si, group in enumerate(sheets, 1):
        Ws = pad * 2 + cols * tw + (cols - 1) * 18
        rows_n = (len(group) + cols - 1) // cols
        Hs = pad * 2 + 86 + rows_n * (th + cap_h + 18)
        img = Image.new("RGB", (Ws, Hs), "#F3E8D2")
        d = ImageDraw.Draw(img)
        # header
        d.rectangle([0, 0, Ws, 66], fill="#2A211A")
        d.text(
            (pad, 16), "NONO  ·  STORYBOARD PANELS", font=font(24, True), fill="#F5F0E4"
        )
        d.text(
            (Ws - 520, 22),
            f"Sheet {si}/{len(sheets)}  ·  shots {group[0]['id']}–{group[-1]['id']}  ·  267s / 47 shots",
            font=font(15),
            fill="#D8C7A8",
        )
        for j, s in enumerate(group):
            cx = pad + (j % cols) * (tw + 18)
            cy = pad + 86 + (j // cols) * (th + cap_h + 18)
            # card bg
            d.rounded_rectangle(
                [cx - 4, cy - 4, cx + tw + 4, cy + th + cap_h - 6],
                radius=8,
                fill="#FBF4E4",
                outline="#CDB99A",
                width=2,
            )
            p = PANEL_DIR / f"{s['id']}.jpg"
            im = Image.open(p).convert("RGB").resize((tw, th), Image.LANCZOS)
            img.paste(im, (cx, cy))
            # caption
            yy = cy + th + 8
            d.text(
                (cx + 2, yy),
                f"{s['id'].upper()}  ·  {s['start_s']:.0f}–{s['start_s'] + s['dur']:.0f}s ({s['dur']:.0f}s)  ·  {s['framing']}  ·  {s['type']}",
                font=font(14, True),
                fill="#2A211A",
            )
            # wrap visual text
            txt = s["visual"]
            maxw = tw - 8
            words = txt.split()
            line = ""
            lines = []
            for w in words:
                test = (line + " " + w).strip()
                if d.textlength(test, font=font(12)) > maxw:
                    lines.append(line)
                    line = w
                else:
                    line = test
            if line:
                lines.append(line)
            for li, ln in enumerate(lines[:2]):
                d.text(
                    (cx + 2, yy + 20 + li * 16),
                    ln + ("…" if li == 1 and len(lines) > 2 else ""),
                    font=font(12),
                    fill="#4A3A2E",
                )
            d.text(
                (cx + 2, yy + 55),
                f"cam: {s['motion'].split(';')[0][:48]}  |  sfx: {s['sfx'].split(',')[0][:34]}",
                font=font(10),
                fill="#7A6754",
            )
        out = SB / f"contact_sheet_{si}.jpg"
        img.save(out, quality=88)
        out_paths.append(out)
        print("wrote", out, img.size)
    return out_paths


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["panels", "sheets", "test"])
    ap.add_argument("ids", nargs="*")
    a = ap.parse_args()
    if a.cmd == "panels":
        cmd_panels(a.ids or None)
        if not a.ids:
            make_contact_sheets()
    elif a.cmd == "sheets":
        make_contact_sheets()
    elif a.cmd == "test":
        cmd_panels(a.ids)
