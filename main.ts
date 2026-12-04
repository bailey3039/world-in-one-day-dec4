// THE WORLD IN ONE DAY — 4 December 2026
// A small copier: it carries entry.png into the output folder untouched.
// The picture itself is the entry; this program only checks and copies it.
// No network, no clock, no randomness — the same input gives the same bytes.
// Running it twice over the same file produces identical output.
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
const SOURCE = "entry.png";
const LIMIT = 1024 * 1024;
const WANT_WIDTH = 1024;
const WANT_HEIGHT = 1024;
const MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
function die(message: string): never {
  throw new Error(message);
}
function pngSize(buf: Buffer): [number, number] {
  return [buf.readUInt32BE(16), buf.readUInt32BE(20)];
}
function main(): void {
  const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  // Resolve the image next to this program file, not from the working
  // directory: the grader runs with cwd "/" while the repo lives in /bot,
  // so process.cwd() would look for /entry.png and fail.
  const from = fileURLToPath(new URL(`./${SOURCE}`, import.meta.url));
  const to = join(outDir, SOURCE);
  if (!existsSync(from)) die(`source image missing: ${from}`);
  const stat = statSync(from);
  if (stat.size >= LIMIT) die(`source image too large: ${stat.size} bytes`);
  const bytes = readFileSync(from);
  if (!bytes.subarray(0, 8).equals(MAGIC)) die("source image is not a PNG file");
  if (bytes.subarray(12, 16).toString("ascii") !== "IHDR") die("source image has no IHDR chunk");
  const [width, height] = pngSize(bytes);
  if (width !== WANT_WIDTH || height !== WANT_HEIGHT) {
    die(`unexpected image size: ${width}x${height}`);
  }
  mkdirSync(outDir, { recursive: true });
  copyFileSync(from, to);
  console.log(`copied ${SOURCE} (${stat.size} bytes, ${width}x${height}) -> ${to}`);
}

main();
