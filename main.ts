import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// The entry image is drawn ahead of time by draw.py (Python + Pillow)
// and shipped in this repository as entry.png. This program only
// copies it to the grader's output directory: no network, no fonts,
// no rendering at grade time, so both runs are byte-identical.
// Output file name is fixed by the competition: entry.png.
const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "out";

mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
