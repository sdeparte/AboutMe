css,bac,bts,lic,tri=open('g14/parts.txt').read().split('\n')
S=0.386
V=[('3adff1fb30b116de77b255e0d82da2dc',829,784,tri,'2011 – 2012','Développeur en alternance','Trixell · Moirans','Détecteurs numériques à rayons X.'),
   ('928d385adda0eb2d935ada52ba678bf9',829,784,lic,'2011 – 2012','Licence pro « Systèmes embarqués »','UJF · Grenoble','Cartes électroniques, oscilloscope et code embarqué.'),
   ('070ade630f38bbad6bb79b3453622580',828,783,bts,'2009 – 2011','BTS IRIS','Meylan','Réseaux, microcontrôleurs et premiers programmes.'),
   ('24b0be64ac22959ef95dcf946e2e43cc',747,759,bac,'2007 – 2009','Bac STI électrotechnique','Vizille','Armoires électriques, câblage et mesures.')]
cols=[]; FOOT=440
for k,(bid,w,h,ov,an,ti,li,de) in enumerate(V):
    cx=210+k*340; dw=w*S; dh=h*S
    cols.append(f'''    <article class="vig" style="position:absolute;left:{cx-160}px;top:24px;width:320px;height:{FOOT+150}px">
      <div style="position:absolute;left:{160-dw/2:.0f}px;top:{FOOT-dh:.0f}px;width:{dw:.0f}px;height:{dh:.0f}px"><div style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;transform:scale({S});transform-origin:0 0">
        <img src="/_blob/{bid}" alt="" style="display:block;width:{w}px">
        {ov}
      </div></div>
      <div style="position:absolute;left:0;right:0;top:{FOOT+14}px;text-align:center">
        <span style="display:inline-block;padding:4px 12px;border-radius:999px;background:#ffcf5a;color:#2a1d0a;font:700 14px 'Chakra Petch',sans-serif">{an}</span>
        <h3 style="margin:9px 0 4px;font:700 19px 'Barlow',sans-serif;color:#f3ecff">{ti}</h3>
        <p style="margin:0;font:500 14px 'Barlow',sans-serif;color:#c9b6ff">{li} — {de}</p>
      </div>
    </article>''')
dots="".join(f'<span aria-hidden="true" style="position:absolute;left:{170+k*340-9}px;top:-8px;width:18px;height:18px;border-radius:50%;background:#ffcf5a;box-shadow:0 0 0 5px rgb(255 207 90 / .25)"></span>' for k in range(4))
html=f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>G · Parcours : les scènes animées (Gemini)</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@500;600;700&amp;family=Barlow:wght@500;700&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#1f1830}}
{css}
</style>
</helmet>
<div style="width:1440px;font-family:'Chakra Petch',sans-serif;color:#f3ecff;background:#1f1830">
  <div style="height:70px;box-sizing:border-box;padding:0 24px;display:flex;align-items:center;gap:12px;background:#17111f">
    <p style="margin:0 auto 0 0;font-weight:700;font-size:16px;letter-spacing:.14em;color:#c9b6ff">PARCOURS · TES SCÈNES GEMINI ANIMÉES · ON REMONTE LE TEMPS VERS LA DROITE</p>
  </div>
  <section aria-label="Parcours" style="position:relative;width:1440px;height:700px;overflow:hidden;background:radial-gradient(ellipse 70% 70% at 50% 35%,#5a3a80 0%,#3d2a5c 45%,#241b36 80%,#1f1830 100%)">
{chr(10).join(cols)}
    <div style="position:absolute;left:40px;right:40px;top:645px;height:3px;background:linear-gradient(90deg,#ffcf5a,#c9b6ff 60%,rgb(201 182 255 / .2))">{dots}
      <span style="position:absolute;left:0;top:14px;font:600 14px 'Chakra Petch',sans-serif;color:#ffcf5a">← vers aujourd’hui</span>
      <span style="position:absolute;right:0;top:14px;font:600 14px 'Chakra Petch',sans-serif;color:#c9b6ff">2007</span>
    </div>
  </section>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":770}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
open('canvas/project/V8G-Parcours.dc.html','w').write(html)
t=html
for bid,f in (('3adff1fb30b116de77b255e0d82da2dc','g18/tri.png'),('928d385adda0eb2d935ada52ba678bf9','g17/lic.png'),('070ade630f38bbad6bb79b3453622580','g16/bts.png'),('24b0be64ac22959ef95dcf946e2e43cc','g12/bac-propre.png')):
    t=t.replace('/_blob/'+bid,'/private/tmp/claude-501/s/332803507034/scratchpad/v8/'+f)
for x in ('<x-dc>','</x-dc>','<helmet>','</helmet>'): t=t.replace(x,'')
open('g14/test9.html','w').write(t); print('ok')
