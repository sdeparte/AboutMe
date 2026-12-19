const P = require(process.env.HOME + "/.claude/skills/codixel/core/pixel.js");
const c = P.load("tri.png"), W = c.w;
const lum = v => 0.3 * (v & 255) + 0.59 * ((v >> 8) & 255) + 0.11 * ((v >> 16) & 255);
const out = [];
for (let x = 450; x <= 650; x += 10) { let prev = null;
  for (let y = 200; y < 320; y++) { let ok = true; for (let k = 0; k < 7; k++) { const v = c.px[(y + k) * W + x], r = v & 255, g = (v >> 8) & 255, b = (v >> 16) & 255; if (lum(v) > 50 || Math.max(r, g, b) - Math.min(r, g, b) > 18) { ok = false; break; } } if (ok) { out.push([x, y]); break; } } }
console.log(JSON.stringify(out));
