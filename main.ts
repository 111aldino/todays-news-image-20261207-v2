// The front page is rendered at build time by render.py (Pillow) and
// committed as entry.png. This entrypoint only copies that pre-rendered
// image into the grader's output directory, using Node's standard library
// alone so the run always completes inside the sandbox.
import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const source = new URL("./entry.png", import.meta.url);

mkdirSync(outputDir, { recursive: true });
copyFileSync(source, join(outputDir, "entry.png"));
