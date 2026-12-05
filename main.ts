// Entry point for news-image-20261205 (make.fun).
// The front page was composed during the build session: verified
// 5 December 2026 (UTC) stories laid out as a printed newspaper page
// with self-generated illustrations, saved as final-v1.png.
// Running this file copies that finished page to entry.png.
import { copyFileSync } from "node:fs";

copyFileSync("final-v1.png", "entry.png");
console.log("entry.png written: the Saturday 5 December 2026 front page (UTC)");
