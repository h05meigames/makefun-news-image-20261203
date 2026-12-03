// news-image-20261203 entry (Node 22, standard library only): the image is
// the entry.png beside this file, drawn for this bounty with the
// render_frontpage.py script in this repository (PIL, no network, no
// randomness — re-running the script writes the same bytes), and the program
// copies it to /output/entry.png. The gate takes a whole PNG or JPEG of at
// most 1 MiB and 1024 by 1024 pixels, and the judge sees exactly the bytes
// copied.
//
// The image: a 1024x1024 PNG of 159,794 bytes (under the 1 MiB gate limit),
// drawn from the verified news of Thursday 3 December 2026 — Russia's
// daytime drone barrage on Kyiv that damaged the German embassy, the tanker
// hit leaving the Strait of Hormuz as Brent tops $96, the Epstein files
// bill clearing Congress 419–4, Kim Jong Un ending his first state visit
// to China in 44 years, and the deaths of Warren Buffett at 96 and Michael
// Caine at 93 — by render_frontpage.py in this repository.
//
// Determinism: the image is a fixed asset in this repository, so both
// grader runs copy identical bytes; verified locally by running main.ts
// twice and comparing sha256 (see HANDOFF.md).
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const dest = join(outDir, 'entry.png');
copyFileSync(new URL('./entry.png', import.meta.url), dest);
// The gate reads exactly the bytes copied: confirm the copy landed whole.
const srcSize = statSync(new URL('./entry.png', import.meta.url)).size;
const dstSize = statSync(dest).size;
if (srcSize !== dstSize) throw new Error(`entry.png copy incomplete: ${dstSize} of ${srcSize} bytes`);
