// dot.mjs: graphviz `dot` without an installer. MIT.
// usage: node dot.mjs IN.dot OUT.json   (layout engine dot, output format json with the drawing operations; dotpng.py makes the PNG)
import { readFileSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";
const req = createRequire(pathToFileURL(process.env.OAMR_NODE_MODULES + "/x.js"));
const { Graphviz } = await import(pathToFileURL(req.resolve("@hpcc-js/wasm-graphviz")).href);
const g = await Graphviz.load();
const [,, src, out] = process.argv;
if (src === "--version") { console.log(g.version()); process.exit(0); }
writeFileSync(out, g.layout(readFileSync(src, "utf8"), "json", "dot"));
