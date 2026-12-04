# THE WORLD IN ONE DAY — 4 December 2026

A single-image summary of world news on 4 December 2026.
The picture gathers the day's stories into one square frame,
so the whole day can be read at a glance.

## The image

- File: `entry.png`, 1024 × 1024 pixels, PNG format.

## The program

`main.ts` copies `entry.png` into the output folder named by
`MAKEFUN_OUTPUT_DIR` (or `/output` when it is not set). Before
copying, it checks the PNG signature, the 1024 × 1024 size,
and that the file is smaller than 1 MiB.

## Notes

- No network access.
- No clock or random numbers: running it twice over the same
  input gives the same output bytes.
