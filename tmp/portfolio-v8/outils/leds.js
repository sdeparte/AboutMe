const P = require(process.env.HOME + "/.claude/skills/codixel/core/pixel.js");
const c = P.load("bts.png"), W = c.w, H = c.h;
const kind = v => { if (((v >>> 24) & 255) < 200) return 0; const r = v & 255, g = (v >> 8) & 255, b = (v >> 16) & 255;
  if (g > 150 && g - r > 50 && g - b > 20) return 1;            // vert
  if (r > 200 && g > 140 && b < 120 && r - b > 100) return 2;   // ambre
  if (b > 190 && g > 150 && r < 150) return 3;                  // bleu/cyan
  if (r > 200 && b > 120 && g < 120) return 4;                  // rose
  return 0; };
const seen = new Uint8Array(W * H), out = [];
for (let y = 140; y < 460; y++) for (let x = 280; x < 560; x++) { const i = y * W + x, k = kind(c.px[i]); if (!k || seen[i]) continue;
  const q = [i]; seen[i] = 1; let sx = 0, sy = 0;
  for (let n = 0; n < q.length; n++) { const j = q[n], a = j % W, b = (j / W) | 0; sx += a; sy += b;
    for (const [dx, dy] of [[1,0],[-1,0],[0,1],[0,-1]]) { const aa = a + dx, bb = b + dy, p = bb * W + aa; if (aa < 0 || bb < 0 || aa >= W || bb >= H || seen[p] || kind(c.px[p]) !== k) continue; seen[p] = 1; q.push(p); } }
  if (q.length >= 3 && q.length <= 90) out.push([k, Math.round(sx / q.length), Math.round(sy / q.length), q.length]); }
console.log(JSON.stringify(out));
