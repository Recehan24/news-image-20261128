// news-image-20261128 entry (Node 22, standard library only).
//
// The program writes one image summing up the world news of Saturday
// 28 November 2026 to /output/entry.png. The artwork is a dense newspaper
// front page: masthead "THE WORLD TODAY", one dominant hero panel for
// Netanyahu offering to step aside, and 20 further stories in 6 region
// groups (Middle East, Europe & Ukraine, Asia, Americas, Markets & Tech,
// World), 21 stories in total, all drawn programmatically by
// gen_frontpage.py so every glyph is crisp and spelled exactly as
// written, plus a footer ticker (FAO-WFP: 16 hunger hotspots). The image
// file committed beside this program is copied unchanged; before copying,
// this program validates the image's own header and size and refuses to
// emit an out-of-spec file instead of silently altering it.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const MAX_BYTES = 1024 * 1024;
const MAX_DIMENSION = 1024;
const EDITION = 'v1-front-page';

function fail(message) {
  console.error(`error: ${message}`);
  process.exit(1);
}

// Read width/height from the image header without decoding the pixels.
function dimensions(buf) {
  // PNG: 8-byte signature, then the IHDR chunk carries width/height as
  // big-endian uint32 at offsets 16 and 20.
  if (buf.length >= 24 && buf.subarray(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]))) {
    if (buf.toString('ascii', 12, 16) !== 'IHDR') fail('PNG file has no IHDR chunk');
    return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
  }
  fail('entry.png is not a PNG file');
}

const here = fileURLToPath(new URL('.', import.meta.url));
const source = join(here, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
const target = join(outDir, 'entry.png');

const buf = readFileSync(source);
const size = statSync(source).size;
if (size > MAX_BYTES) fail(`entry.png is ${size} bytes, over the 1 MiB limit`);
const { width, height } = dimensions(buf);
if (width > MAX_DIMENSION || height > MAX_DIMENSION) {
  fail(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
}
if (width !== height) fail(`entry.png is ${width}x${height}, expected a square image`);

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
// Integrity check: the emitted file must be byte-for-byte the validated one.
const emitted = readFileSync(target);
if (!emitted.equals(buf)) fail('emitted entry.png differs from the validated source');
console.log(`${EDITION}: wrote ${target} (${width}x${height}, ${size} bytes)`);
