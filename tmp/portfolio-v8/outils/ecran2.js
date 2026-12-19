const P = require(process.env.HOME + "/.claude/skills/codixel/core/pixel.js");
const c = P.load("tri.png"), W = c.w, d = +process.argv[2];
const ok = (x, y) => { if (x < 415 || x > 700 || y < 75 || y > 310) return false; const v = c.px[y * W + x], r = v & 255, g = (v >> 8) & 255, b = (v >> 16) & 255; return b - r >= d || (0.3*r+0.59*g+0.11*b) > 120; };
const seen = new Uint8Array(W * c.h), q = [[550, 190]], pts = []; seen[190 * W + 550] = 1;
while (q.length) { const [x, y] = q.pop(); pts.push([x, y]); for (const [dx, dy] of [[1,0],[-1,0],[0,1],[0,-1]]) { const a = x + dx, b = y + dy, i = b * W + a; if (seen[i] || !ok(a, b)) continue; seen[i] = 1; q.push([a, b]); } }
const best = f => pts.reduce((m, p) => f(p) > f(m) ? p : m);
// bords : pour chaque ligne/colonne, extrêmes
const rows = {}, cols = {}; for (const [x, y] of pts) { (rows[y] ||= [1e9, -1e9]); rows[y][0] = Math.min(rows[y][0], x); rows[y][1] = Math.max(rows[y][1], x); (cols[x] ||= [1e9, -1e9]); cols[x][0] = Math.min(cols[x][0], y); cols[x][1] = Math.max(cols[x][1], y); }
const s = (o, ks) => ks.map(k => o[k] ? o[k].join('/') : '-').join(' ');
console.log(d, pts.length, JSON.stringify([best(p => -p[0] - p[1]), best(p => p[0] - p[1]), best(p => p[0] + p[1]), best(p => p[1] - p[0])]));
console.log(' rows', s(rows, [110, 140, 170, 200, 230, 250]));
console.log(' cols', s(cols, [460, 500, 540, 580, 620, 650]));
