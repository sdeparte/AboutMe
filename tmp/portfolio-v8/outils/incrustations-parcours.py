import re
K=900/903; OX,OY=380,90
S=lambda x,y:(OX+K*x,OY+K*y)
xs=[42,230,420,610]; top=[54,61,62,57]; bot=[262,243,230,224]
def slice_(i):
    return [S(xs[i],top[i]),S(xs[i+1],top[i+1]),S(xs[i+1],bot[i+1]),S(xs[i],bot[i])]
def sub(q,u0,u1,v0,v1):
    def P(u,v):
        a=[q[0][k]+(q[1][k]-q[0][k])*u for k in (0,1)]; b=[q[3][k]+(q[2][k]-q[3][k])*u for k in (0,1)]
        return (a[0]+(b[0]-a[0])*v,a[1]+(b[1]-a[1])*v)
    return [P(u0,v0),P(u1,v0),P(u1,v1),P(u0,v1)]
def m3d(q,w,h):
    (x0,y0),(x1,y1),(x2,y2),(x3,y3)=q
    dx1,dx2,dy1,dy2=x1-x2,x3-x2,y1-y2,y3-y2; sx,sy=x0-x1+x2-x3,y0-y1+y2-y3
    den=dx1*dy2-dx2*dy1; g=(sx*dy2-dx2*sy)/den; hh=(dx1*sy-sx*dy1)/den
    a=x1-x0+g*x1; b=x3-x0+hh*x3; c=x0; d=y1-y0+g*y1; e=y3-y0+hh*y3; f=y0
    a/=w;d/=w;g/=w;b/=h;e/=h;hh/=h
    v=[a,d,0,g,b,e,0,hh,0,0,1,0,c,f,0,1]
    return 'matrix3d('+','.join(f'{n:.6g}' for n in v)+')'
W,H=400,380
win=[('ide',sub(slice_(0),.04,.97,.05,.95)),('herdr',sub(slice_(1),.03,.97,.05,.95)),('claude',sub(slice_(2),.03,.95,.05,.95))]
M={k:m3d(q,W,H) for k,q in win}
code=["<b>#[Route</b>('/{_locale}', name: <s>'home'</s>)<b>]</b>","<i>public function</i> <u>index</u>(): Response","{","  $creations = $this-&gt;creations","      -&gt;<u>findBy</u>([], [<s>'date'</s> =&gt; <s>'DESC'</s>]);","","  <i>return</i> $this-&gt;<u>render</u>(<s>'home.html.twig'</s>, [","    <s>'creations'</s> =&gt; $creations,","    <s>'niveau'</s> =&gt; <em>19</em>,","  ]);","}"]
cl=["<em>&gt;</em> ajoute ma scène setup au portfolio","<s>✻</s> Je lis templates/home.html.twig…","<b>●</b> Edit(assets/styles/setup.css)","   <i>⎿ +42 lignes</i>","<b>●</b> Bash(yarn build)","   <i>⎿ webpack compiled ✓</i>","<b>●</b> Bash(./bin/phpunit)","   <i>⎿ OK (38 tests)</i>","<s>✻</s> Les logos jaillissent de l’écran."]
panes=[('api','tests ✓','#5ee08a'),('front','build…','#ffcf5a'),('claude','review','#ff9a6a'),('docs','README','#8ab4ff'),('assets','pixel ×9','#e58cff'),('deploy','sdeparte.com','#5ee08a')]
def lines(arr,lh): return ''.join(f'<div style="height:{lh}px;white-space:pre">{l}</div>' for l in arr)
ide=(f'<div aria-hidden="true" class="win" style="transform:{M["ide"]}">'
 '<div class="bar"><span class="d" style="background:#ff5f57"></span><span class="d" style="background:#febc2e"></span><span class="d" style="background:#28c840"></span><span class="t">HomeController.php — AboutMe</span></div>'
 '<div style="display:flex;gap:10px;padding:10px 12px;font:600 15px/24px ui-monospace,Menlo,monospace" class="code">'
 '<div style="color:#5b5378;text-align:right">'+''.join(f'<div>{i+1}</div>' for i in range(len(code)))+'</div>'
 f'<div class="reveal" style="--h:{24*len(code)}px;--n:{len(code)}">'+lines(code,24)+'<span class="caret"></span></div></div></div>')
her=(f'<div aria-hidden="true" class="win" style="transform:{M["herdr"]}">'
 '<div class="bar"><span class="t" style="color:#7df9c4">herdr</span><span class="t" style="margin-left:auto">6 agents</span></div>'
 '<div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:12px">'+
 ''.join(f'<div class="pane" style="animation-delay:{i*0.55:.2f}s;border-color:{c}"><div style="font:700 15px ui-monospace,Menlo,monospace;color:{c}">◆ {n}</div><div class="ln" style="width:86%"></div><div class="ln" style="width:62%"></div><div class="ln" style="width:74%"></div><div style="font:600 13px ui-monospace,Menlo,monospace;color:#cfc6e6;margin-top:6px">{s}</div></div>' for i,(n,s,c) in enumerate(panes))+
 '</div><div style="margin:2px 12px 0;height:8px;border-radius:4px;background:#2b2342;overflow:hidden"><div class="prog"></div></div></div>')
cla=(f'<div aria-hidden="true" class="win" style="transform:{M["claude"]}">'
 '<div class="bar"><span class="t" style="color:#ff9a6a">✻ Claude Code</span><span class="t" style="margin-left:auto">~/AboutMe</span></div>'
 f'<div class="reveal cl" style="--h:{26*len(cl)}px;--n:{len(cl)};margin:12px 14px;font:600 15px/26px ui-monospace,Menlo,monospace">'+lines(cl,26)+'<span class="caret"></span></div></div>')
css=('.win{position:absolute;left:0;top:0;width:%dpx;height:%dpx;transform-origin:0 0;background:rgb(16 12 28 / .9);border:2px solid #3b305a;border-radius:10px;overflow:hidden;color:#e9e3ff;box-sizing:border-box}'%(W,H)+
 '.win .bar{display:flex;align-items:center;gap:7px;height:30px;padding:0 12px;background:#231b38;border-bottom:2px solid #3b305a}.win .d{width:11px;height:11px;border-radius:50%}.win .t{font:600 14px ui-monospace,Menlo,monospace;color:#a99cc9}'
 '.code b{color:#e58cff;font-weight:600}.code i{color:#ff79c6;font-style:normal}.code u{color:#7df9c4;text-decoration:none}.code s{color:#ffcf5a;text-decoration:none}.code em{color:#ff9a6a;font-style:normal}'
 '.cl b{color:#7df9c4;font-weight:600}.cl i{color:#8f84ad;font-style:normal}.cl s{color:#ff9a6a;text-decoration:none}.cl em{color:#ffcf5a;font-style:normal}'
 '.reveal{overflow:hidden;height:var(--h);animation:reveal 9s steps(var(--n)) infinite}'
 '@keyframes reveal{0%{height:0}75%{height:var(--h)}100%{height:var(--h)}}'
 '.caret{display:inline-block;width:9px;height:17px;background:#7df9c4;vertical-align:middle;animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}'
 '.pane{border:2px solid;border-radius:8px;padding:8px 10px;height:82px;box-sizing:border-box;background:#1b1530;animation:spawn 6.6s ease-out infinite both}'
 '.pane .ln{height:6px;border-radius:3px;background:#3d335c;margin-top:6px}'
 '@keyframes spawn{0%{transform:scale(.3);opacity:0}6%{transform:scale(1.06);opacity:1}10%{transform:scale(1)}86%{opacity:1;transform:scale(1)}94%,100%{opacity:0;transform:scale(.9)}}'
 '.prog{height:100%;background:linear-gradient(90deg,#7df9c4,#e58cff);animation:prog 6.6s linear infinite}@keyframes prog{from{width:4%}to{width:100%}}'
 '.tapA{transform-origin:15.5% 37.7%;animation:tapA .62s ease-in-out infinite}.tapB{transform-origin:44.3% 31.9%;animation:tapB .5s ease-in-out infinite .17s}'
 '@keyframes tapA{0%,100%{transform:none}25%{transform:rotate(-3deg) translateY(1px)}50%{transform:none}70%{transform:rotate(-2deg) translateY(1px)}}'
 '@keyframes tapB{0%,100%{transform:none}30%{transform:rotate(-4deg) translateY(1px)}60%{transform:rotate(-1deg)}}')
seat=('<div style="position:absolute;left:711px;top:261px;width:359px;opacity:{{seatOp}}">'
 '<img src="{{corps}}" alt="" style="display:block;width:100%;image-rendering:{{ir}}">'
 '<img class="tapA" src="{{hl}}" alt="" style="position:absolute;left:0;top:0;width:100%;image-rendering:{{ir}}">'
 '<img class="tapB" src="{{hp}}" alt="" style="position:absolute;left:0;top:0;width:100%;image-rendering:{{ir}}"></div>')

def m3dr(q,w,h): return m3d(q,w,h)
PW,PH=200,420
qa=sub(slice_(1),.07,.47,.03,.97); qi=sub(slice_(1),.53,.93,.03,.97)
rows=[('Squat','4×8 · 80 kg','#7df9c4',0),('Développé couché','4×6 · 70 kg','#ffcf5a',.8),('Tractions','3×10','#ff9a6a',1.6),('Gainage','3×1 min','#8ab4ff',2.4)]
andr=(f'<div aria-hidden="true" class="phone" style="width:{PW}px;height:{PH}px;transform:{m3dr(qa,PW,PH)};border-radius:22px">'
 '<div style="display:flex;justify-content:space-between;padding:6px 14px;font:600 11px ui-monospace,Menlo,monospace;color:#cfe">'
 '<span>9:41</span><span>▾ ▴ ▮</span></div>'
 '<div style="background:#1f7a5a;color:#fff;padding:10px 14px;font:700 16px system-ui,sans-serif">Workout Manager</div>'
 '<div style="padding:8px 10px;display:grid;gap:8px">'+''.join(
 f'<div style="background:#1d2a2a;border-radius:8px;padding:7px 9px"><div style="font:700 13px system-ui,sans-serif;color:#eafff6">{n}</div><div style="font:500 11px system-ui,sans-serif;color:#9bb">{d}</div><div style="height:6px;border-radius:3px;background:#2c3d3d;margin-top:5px;overflow:hidden"><div class="prog" style="background:{c};animation-delay:-{dl}s"></div></div></div>' for n,d,c,dl in rows)+
 '</div><div class="fab">+</div><div style="position:absolute;left:0;right:0;bottom:8px;display:flex;justify-content:center;gap:34px;color:#9bb;font:700 14px system-ui">◁ ○ ▢</div></div>')
tiles=[('#e58cff','BD'),('#ffcf5a','Vinyles'),('#7df9c4','Jeux'),('#ff9a6a','Livres'),('#8ab4ff','Films'),('#ff79c6','Figurines')]
ios=(f'<div aria-hidden="true" class="phone" style="width:{PW}px;height:{PH}px;transform:{m3dr(qi,PW,PH)};border-radius:34px;background:#f4f1fa">'
 '<div style="position:absolute;left:50%;top:9px;width:64px;height:18px;margin-left:-32px;border-radius:10px;background:#0b0912"></div>'
 '<div style="padding:9px 18px 0;font:700 11px system-ui,sans-serif;color:#222">9:41</div>'
 '<div style="padding:16px 14px 8px;font:800 22px system-ui,sans-serif;color:#1b1530">Ma Collec’</div>'
 '<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:0 12px">'+''.join(
 f'<div class="pane" style="height:76px;border:0;background:{c};animation-delay:{i*0.55:.2f}s;display:flex;align-items:flex-end;font:700 12px system-ui,sans-serif;color:#1b1530">{n}</div>' for i,(c,n) in enumerate(tiles))+
 '</div><div style="position:absolute;left:50%;bottom:8px;width:70px;height:5px;margin-left:-35px;border-radius:3px;background:#1b1530"></div></div>')
her=andr+ios
css+=('.phone{position:absolute;left:0;top:0;transform-origin:0 0;background:#0f1a1a;border:7px solid #0b0912;box-sizing:border-box;overflow:hidden;box-shadow:0 0 0 2px #3b305a}'
 '.fab{position:absolute;right:14px;bottom:40px;width:40px;height:40px;border-radius:12px;background:#7df9c4;color:#0f1a1a;font:700 26px/40px system-ui;text-align:center;animation:fab 2.4s ease-in-out infinite}@keyframes fab{50%{transform:scale(1.12)}}')

SB=['5fdb810416e64111f7cf4c32ee0956b5','0acde631caa8db7c2c4f99036606014c','c58d5885bdacce4b7aaba4ae5649e477']
MC=['36550575492daf328831554ee483412a','b9c57f2cf9ec7b45cd5c27c47a29e0d7','5f8e6d57956c755eeec5f9a9639bc462']
def shots(ids,top,bot):
    return ''.join(f'<img class="shot" src="/_blob/{x}" alt="" style="top:{top}px;height:calc(100% - {top+bot}px);animation-delay:{i*3}s;opacity:{1 if i==0 else 0}">' for i,x in enumerate(ids))
andr=(f'<div aria-hidden="true" class="phone" style="width:{PW}px;height:{PH}px;transform:{m3dr(qa,PW,PH)};border-radius:22px;background:#000">'
 '<div style="display:flex;justify-content:space-between;padding:2px 12px;font:600 10px ui-monospace,Menlo,monospace;color:#cfe"><span>9:41</span><span>▾ ▴ ▮</span></div>'
 +shots(SB,16,22)+
 '<div style="position:absolute;left:0;right:0;bottom:0;height:22px;display:flex;justify-content:center;align-items:center;gap:34px;color:#9bb;font:700 12px system-ui">◁ ○ ▢</div></div>')
ios=(f'<div aria-hidden="true" class="phone" style="width:{PW}px;height:{PH}px;transform:{m3dr(qi,PW,PH)};border-radius:34px;background:#111">'
 +shots(MC,0,0)+
 '<div style="position:absolute;left:50%;top:8px;width:60px;height:17px;margin-left:-30px;border-radius:10px;background:#000"></div>'
 '<div style="position:absolute;left:50%;bottom:6px;width:70px;height:4px;margin-left:-35px;border-radius:3px;background:#ddd"></div></div>')
her=andr+ios
css+=('.shot{position:absolute;left:0;width:100%;object-fit:cover;object-position:top;animation:shot 9s infinite both}'
 '@keyframes shot{0%{opacity:0}3%{opacity:1}33%{opacity:1}36%{opacity:0}100%{opacity:0}}')
open('parts.txt','w').write(css+'\n'+ide+her+cla+'\n'+seat)
# page de test
g='/private/tmp/claude-501/s/332803507034/scratchpad/v8/'
t=seat.replace('{{corps}}',g+'g7/corps.png').replace('{{hl}}',g+'g7/main-loin.png').replace('{{hp}}',g+'g7/main-pres.png').replace('{{seatOp}}','1').replace('{{ir}}','auto')
open('test.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>body{{margin:0}}{css}</style></head><body><div style="position:relative;width:1440px;height:810px;background:#3b2a57;overflow:hidden"><img src="{g}g6/setup.png" style="position:absolute;left:380px;top:90px;width:900px">{ide}{her}{cla}{t}</div></body></html>')
print({k:[tuple(round(c) for c in p) for p in q] for k,q in win})
