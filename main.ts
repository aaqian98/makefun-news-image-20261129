// Entry program for the 29 Nov 2026 world-news image bounty.
// It copies the image this repository ships (entry.png, 1024x1024)
// to the grader's output directory as entry.png. Node 22, stdlib only.
// Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { copyFileSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
copyFileSync(new URL("./entry.png", import.meta.url), join(outDir, "entry.png"));
