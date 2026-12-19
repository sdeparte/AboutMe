const P = require(process.env.HOME + "/.claude/skills/codixel/core/pixel.js");
const [file, cx, cy, lmax] = [process.argv[2], +process.argv[3], +process.argv[4], +(process.argv[5] || 75)];
const c = P.load(file), W = c.w, H = c.h;
const lum = v => { const r = v & 255, g = (v >> 8) & 255, b = (v >> 16) & 255; return 0.3 * r + 0.59 * g + 0.11 * b; };
const ok = (x, y) => { const v = c.px[y * W + x]; return ((v >>> 24) & 255) > 200 && lum(v) < lmax; };
// remplissage depuis le centre : on traverse le fond sombre de l'écran et on saute par-dessus les lignes de code (rayon 6)
const seen = new Uint8Array(W * H), q = [[cx, cy]]; seen[cy * W + cx] = 1; const pts = [];
while (q.length) { const [x, y] = q.pop(); pts.push([x, y]);
  for (let dy = -2; dy <= 2; dy++) for (let dx = -2; dx <= 2; dx++) { const a = x + dx, b = y + dy; if (a < 0 || b < 0 || a >= W || b >= H) continue; const i = b * W + a; if (seen[i]) continue; seen[i] = 1; if (ok(a, b)) q.push([a, b]); } }
const best = f => pts.reduce((m, p) => f(p) > f(m) ? p : m);
console.log(JSON.stringify({ n: pts.length, TL: best(p => -p[0] - p[1]), TR: best(p => p[0] - p[1]), BR: best(p => p[0] + p[1]), BL: best(p => p[1] - p[0]) }));
