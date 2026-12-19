const P = require(process.env.HOME + "/.claude/skills/codixel/core/pixel.js");
const c = P.load("tri.png"), W = c.w, H = c.h;
const L = v => 0.3 * (v & 255) + 0.59 * ((v >> 8) & 255) + 0.11 * ((v >> 16) & 255);
const nearBlack = (x, y) => { for (let dy = -5; dy <= 5; dy++) for (let dx = -5; dx <= 5; dx++) { const v = c.px[(y + dy) * W + x + dx]; if (((v >>> 24) & 255) > 200 && L(v) < 34) return true; } return false; };
const X0 = 130, Y0 = 330, X1 = 470, Y1 = 470;
const surf = (x, y) => { const v = c.px[y * W + x]; if (((v >>> 24) & 255) < 220) return false; const r = v & 255, g = (v >> 8) & 255, b = (v >> 16) & 255;
  const l = 0.3 * r + 0.59 * g + 0.11 * b, s = Math.max(r, g, b) - Math.min(r, g, b); return s < 32 && l > 50 && l < 125 && !nearBlack(x, y); };
// plus grande composante connexe de surface, depuis le centre de la plaque
const seen = new Uint8Array(W * H), q = [[300, 400]]; seen[400 * W + 300] = 1; const comp = [];
while (q.length) { const [x, y] = q.pop(); comp.push([x, y]);
  for (const [dx, dy] of [[1,0],[-1,0],[0,1],[0,-1]]) { const a = x + dx, b = y + dy; if (a < X0 || b < Y0 || a >= X1 || b >= Y1) continue; const i = b * W + a; if (seen[i] || !surf(a, b)) continue; seen[i] = 1; q.push([a, b]); } }
const m = P.crop(c, X0, Y0, X1 - X0, Y1 - Y0), w = X1 - X0;
for (let i = 0; i < m.px.length; i++) m.px[i] = 0;
for (const [x, y] of comp) m.px[(y - Y0) * w + (x - X0)] = 0xffffffff;
P.save(m, "masque-brut.png"); console.log("pixels", comp.length);
