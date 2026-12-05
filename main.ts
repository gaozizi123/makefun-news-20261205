// Front page for Saturday 5 December 2026 (UTC), news-image-20261205.
// The finished page image lives beside this file in the repository.
// At grading time this program copies that image into the output
// folder named by MAKEFUN_OUTPUT_DIR, as entry.png.
import { copyFileSync } from "node:fs";
import { existsSync } from "node:fs";
import { mkdirSync } from "node:fs";
import { dirname } from "node:path";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const repoFolder = dirname(fileURLToPath(import.meta.url));
const pageImage = join(repoFolder, "final-v1.png");
const outputFolder = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

if (!existsSync(pageImage)) {
  throw new Error("final-v1.png is missing beside main.ts");
}

mkdirSync(outputFolder, { recursive: true });
copyFileSync(pageImage, join(outputFolder, "entry.png"));
console.log("done: entry.png now holds the Saturday 5 December front page");
