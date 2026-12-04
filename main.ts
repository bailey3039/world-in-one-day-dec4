// main.ts — graded program for make.fun news-image-20261204.
// Node 22, standard library only. One job: copy the repository's entry.png
// to the output directory, byte for byte. No network, no randomness,
// no timestamps, no reading the clock. Two runs write identical bytes.
//
// Usage:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// Default output directory when the variable is unset: /output
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
