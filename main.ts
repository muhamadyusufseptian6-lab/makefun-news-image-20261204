// news-image-20261204: copy the composed broadsheet to the output directory.
// Node 22, standard library only. Deterministic: a plain byte-for-byte copy
// of the image this repository holds, so both runs write identical bytes.
import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outDir, { recursive: true });
if (!existsSync(source)) {
  throw new Error(`entry image missing: ${source}`);
}
const target = join(outDir, "entry.png");
copyFileSync(source, target);
const inSize = statSync(source).size;
const outSize = statSync(target).size;
if (inSize !== outSize) {
  throw new Error(`copy mismatch: source ${inSize} bytes, wrote ${outSize}`);
}
console.log(`wrote ${target} (${outSize} bytes)`);
