// Estimated PT-BR caption cues for the NONO pilot (first caption pipeline artifact).
// Timing method: ffmpeg silencedetect boundaries + syllable-proportional estimate; replace with forced alignment for final.
export type CaptionCue = { id: number; start: number; end: number; lines: string[] };

export const CAPTIONS_PT: CaptionCue[] = [
  { id: 1, start: 0.26, end: 1.33, lines: ["No campinho do bairro,"] },
  { id: 2, start: 1.33, end: 3.62, lines: ["Nono desenha duas listras", "de giz em cada pé."] },
  { id: 3, start: 4.39, end: 6.30, lines: ["São as chuteiras mais rápidas", "do bairro."] },
];
