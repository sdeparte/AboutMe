const P = require(process.env.HOME + "/.claude/skills/codixel/core/pixel.js");
const c = P.load("seated.png"), W = c.w, H = c.h, A = v => (v >>> 24) & 255;
const ch = v => [v & 255, (v >> 8) & 255, (v >> 16) & 255];
const fr = v => { const [r, g, b] = ch(v); return (r > 110 && Math.abs(r - g) < 35 && g - b > 40) || (g > r + 4 && g > 60) || (b - r > 50 && g - r > 25); };
const bad = new Uint8Array(W * H); let nb = 0;
for (let i = 0; i < W * H; i++) if (A(c.px[i]) && fr(c.px[i])) { bad[i] = 1; nb++; }
for (let it = 0; it < 2; it++) { const add = []; for (let i = 0; i < W * H; i++) { if (!bad[i]) continue; const x = i % W, y = (i / W) | 0; for (const [dx, dy] of [[1,0],[-1,0],[0,1],[0,-1]]) { const xx = x + dx, yy = y + dy; if (xx < 0 || yy < 0 || xx >= W || yy >= H) continue; const j = yy * W + xx; if (!bad[j] && A(c.px[j])) add.push(j); } } add.forEach(j => { if (!bad[j]) { bad[j] = 1; nb++; } }); }
// le liseré peut faire plusieurs pixels : on remplit de l'intérieur vers l'extérieur, en passes
let left = nb, pass = 0, killed = 0;
while (left && pass < 12) { pass++; const upd = [];
  for (let i = 0; i < W * H; i++) { if (!bad[i]) continue; const x = i % W, y = (i / W) | 0; let R = 0, G = 0, B = 0, n = 0;
    for (let dy = -2; dy <= 2; dy++) for (let dx = -2; dx <= 2; dx++) { const xx = x + dx, yy = y + dy; if (xx < 0 || yy < 0 || xx >= W || yy >= H) continue; const j = yy * W + xx; if (bad[j] || A(c.px[j]) < 250) continue; const [r, g, b] = ch(c.px[j]); R += r; G += g; B += b; n++; }
    if (n >= 2) upd.push([i, R / n, G / n, B / n]); }
  if (!upd.length) break;
  for (const [i, r, g, b] of upd) { const a = A(c.px[i]); c.px[i] = ((a << 24) | (Math.round(b) << 16) | (Math.round(g) << 8) | Math.round(r)) >>> 0; bad[i] = 0; left--; } }
for (let i = 0; i < W * H; i++) if (bad[i]) { c.px[i] = 0; killed++; }
P.save(c, "seated.png"); console.log("teintés", nb, "passes", pass, "effacés (isolés)", killed);
