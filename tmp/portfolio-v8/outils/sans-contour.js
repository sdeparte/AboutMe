const P = require(process.env.HOME + "/.claude/skills/codixel/core/pixel.js");
const c = P.load("tableau.png"), W = c.w, H = c.h, A = v => (v >>> 24) & 255;
const lum = v => 0.3 * (v & 255) + 0.59 * ((v >> 8) & 255) + 0.11 * ((v >> 16) & 255);
const ink = new Uint8Array(W * H); let n = 0;
for (let i = 0; i < W * H; i++) if (A(c.px[i]) > 200 && lum(c.px[i]) < 125) { ink[i] = 1; n++; }
const ink0 = ink.slice(); for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) { const i = y * W + x; if (ink0[i] || A(c.px[i]) < 200 || lum(c.px[i]) > 175) continue; if (ink0[i - 1] || ink0[i + 1] || ink0[i - W] || ink0[i + W]) { ink[i] = 1; n++; } }
// contour extérieur : encre au contact du fond transparent -> on efface (érosion du bord)
const out = []; for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) { const i = y * W + x; if (!ink[i]) continue;
  let near = false; for (let dy = -3; dy <= 3 && !near; dy++) for (let dx = -3; dx <= 3; dx++) if (A(c.px[(y + dy) * W + x + dx]) < 40) { near = true; break; }
  if (near) out.push(i); }
for (const i of out) { c.px[i] = 0; ink[i] = 0; }
// contours intérieurs : remplissage progressif depuis les voisins non encrés
let pass = 0, left = 1;
while (left && pass < 12) { left = 0; pass++; const upd = [];
  for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) { const i = y * W + x; if (!ink[i]) continue;
    let r = 0, g = 0, b = 0, k = 0;
    for (const [dx, dy] of [[1,0],[-1,0],[0,1],[0,-1],[1,1],[-1,-1],[1,-1],[-1,1]]) { const j = (y + dy) * W + x + dx, v = c.px[j]; if (ink[j] || A(v) < 200) continue; r += v & 255; g += (v >> 8) & 255; b += (v >> 16) & 255; k++; }
    if (k >= 2) upd.push([i, (255 << 24) | (Math.round(b / k) << 16) | (Math.round(g / k) << 8) | Math.round(r / k)]); else left++; }
  for (const [i, v] of upd) { c.px[i] = v >>> 0; ink[i] = 0; } }
P.save(c, "tableau-doux.png"); console.log("encre", n, "bord effacé", out.length, "passes", pass, "restants", left);
