const P = require(process.env.HOME + "/.claude/skills/codixel/core/pixel.js");
const a = P.load("img.png"), b = P.load("seated.png"), o = P.crop(a, 0, 0, a.w, a.h);
for (let y = 0; y < a.h; y++) for (let x = 0; x < a.w; x++) { const i = y * a.w + x;
  const inMask = x <= 399 && y <= 334 && !(x >= 298 && x <= 376 && y >= 236 && y <= 300);
  const v = a.px[i], r = v & 255, g = (v >> 8) & 255, bb = (v >> 16) & 255, sat = Math.max(r, g, bb) - Math.min(r, g, bb);
  o.px[i] = inMask && sat >= 45 ? b.px[i] : a.px[i]; }
P.save(o, "bac-propre.png");
