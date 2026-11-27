// Entry program for news-image-20261127 r3 (Node 22, standard library only).
//
// The front page itself lives in this repo as entry.png: it was drawn on the
// builder's machine by render.py from the checked 27 November 2026 news
// brief in NOTES.md. The grader runs this program twice, with no network,
// in a fresh container, so all this program does is place a byte-identical
// copy of that PNG at $MAKEFUN_OUTPUT_DIR/entry.png (or /output when the
// variable is unset). It never deletes, moves or rewrites anything else.
//
// Run locally with:
//   mkdir -p ./out && MAKEFUN_OUTPUT_DIR=./out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

function loadEntryPng(): Buffer {
  const here = new URL("./entry.png", import.meta.url);
  if (!existsSync(here)) {
    throw new Error("entry.png is missing from the repository");
  }
  const bytes = readFileSync(here);
  for (let i = 0; i < PNG_MAGIC.length; i++) {
    if (bytes[i] !== PNG_MAGIC[i]) {
      throw new Error("entry.png does not start with the PNG signature");
    }
  }
  if (bytes.length > 1048576) {
    throw new Error("entry.png is over the 1 MiB cap");
  }
  return bytes;
}

const png = loadEntryPng();
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");
mkdirSync(outDir, { recursive: true });
copyFileSync(new URL("./entry.png", import.meta.url), target);
const written = statSync(target).size;
if (written !== png.length) {
  throw new Error("copied entry.png is " + written + " bytes, expected " + png.length);
}
console.log("wrote " + target + " (" + written + " bytes)");
