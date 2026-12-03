// news-image-20261203 entry (Node 22, standard library only).
//
// The entry image is the entry.png that sits next to this file. It was
// drawn for this bounty by render_frontpage.py in the same repository:
// a 1024x1024 newspaper front page for Thursday 3 December 2026 —
// Russia's daytime drone barrage on Kyiv, the tanker hit leaving the
// Strait of Hormuz as Brent tops $96, the Epstein files bill clearing
// Congress 419-4, Kim Jong Un ending his first state visit to China in
// 44 years, and the deaths of Warren Buffett at 96 and Michael Caine
// at 93. The drawing script uses Pillow only, with no network and no
// randomness, so re-running it always writes the same bytes.
//
// This program's only job is to place that PNG at /output/entry.png,
// where the gate expects it (a whole PNG or JPEG, at most 1 MiB and
// 1024 by 1024 pixels). The judge sees exactly the bytes written here.
//
// Determinism: the source image is a fixed file in this repository, so
// every run of this program writes identical bytes. Verified locally by
// running main.ts twice and comparing sha256 sums (see HANDOFF.md).
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
// /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const sourcePath = join(here, 'entry.png');

const targetDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(targetDir, { recursive: true });
const targetPath = join(targetDir, 'entry.png');

const imageBytes = readFileSync(sourcePath);
writeFileSync(targetPath, imageBytes);

// The gate reads exactly the bytes written: refuse a short write.
const expected = statSync(sourcePath).size;
const written = statSync(targetPath).size;
if (written !== expected) {
  throw new Error(`entry.png incomplete: wrote ${written} of ${expected} bytes`);
}
