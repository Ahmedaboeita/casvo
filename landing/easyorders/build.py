import re
s=open('index.html',encoding='utf8').read()
base='https://cdn.jsdelivr.net/gh/Ahmedaboeita/casvo@f47c5867fa00543ae856884f95dbca6c1b6fa89e/landing/'
css=s[s.index('@font-face'):s.index('</style>')]
body=s[s.index('<header'):s.index('<section class="buy"')].replace('<main>','').replace('id="jk" ','')
# keep only the rules the top sections use, scoped under .cj
keep=[]
fonts=re.findall(r'@font-face\{[^}]*\}',css)
rules='''.cj{--d:#1b1c1f;--ink:#1d1614;direction:rtl;text-align:right;background:#fff;color:var(--ink);font:400 17px/1.75 CasvoAlex,Tahoma,sans-serif;overflow-x:clip}
.cj *{box-sizing:border-box;min-width:0;font-family:inherit}
.cj h1,.cj h2,.cj p,.cj figure{margin:0}
.cj h1{font-weight:800;font-size:clamp(40px,10vw,68px);line-height:1.15;color:#fff}
.cj h2{font-weight:800;font-size:clamp(28px,6vw,42px);line-height:1.3;text-wrap:balance;color:var(--ink)}
.cj img{display:block;max-width:100%}
.cj .in{max-width:1120px;margin-inline:auto;padding:clamp(48px,8vw,96px) 20px}
.cj .btn{display:flex;align-items:center;justify-content:center;min-height:58px;padding:10px 28px;border:0;border-radius:10px;background:#fff;color:var(--ink);font:700 19px/1.4 CasvoAlex,Tahoma,sans-serif;text-decoration:none;cursor:pointer}
.cj .btn:focus-visible{outline:3px solid #fff;outline-offset:3px}
.cj .hero{background:#7d7c7c;color:#fff;display:grid}
.cj .hero img{width:100%;height:min(56svh,620px);object-fit:cover;object-position:50% 3%}
.cj .hero>div{background:var(--d);padding:22px 20px 28px;display:grid;gap:12px}
.cj .price{font-weight:800;font-size:34px;line-height:1.3}.cj .price small{font-size:18px;font-weight:500}
.cj .cols{background:#f1efee}.cj .cols .in,.cj .det .in{display:grid;gap:28px}
.cj .four{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.cj .four img{width:100%;height:auto;aspect-ratio:3/4;object-fit:cover;object-position:50% 12%;border-radius:4px}
.cj .four figcaption{font-weight:700;padding-top:8px}
.cj .real{margin-top:-18px}.cj .shots{display:grid;gap:36px}
.cj .shots img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;border-radius:4px}
.cj .shots figcaption{padding-top:14px}.cj .shots figcaption b{display:block;font-size:20px;font-weight:700}
.cj .fit{background:#bdbab6}.cj .fit .in{max-width:760px}.cj .fit h2{margin-bottom:16px}
.cj .fit p{display:flex;justify-content:space-between;align-items:center;border-top:2px solid var(--ink);font-weight:700}.cj .fit b{font-size:44px;font-weight:900;line-height:1.5}
.cj .ask{background:#f1efee}.cj .ask .in{max-width:760px}.cj .ask h2{margin-bottom:18px}
.cj details{border-bottom:1px solid #cbc5c2}.cj summary{cursor:pointer;font-weight:700;font-size:18px;padding:18px 0}.cj details p{padding-bottom:20px}
@media(min-width:820px){.cj .hero{grid-template-columns:1fr 1fr}.cj .hero img{height:min(80svh,760px);order:2}.cj .hero>div{align-content:center;padding:60px 6vw}.cj .hero .btn{justify-self:start;padding-inline:44px}.cj .four{grid-template-columns:repeat(4,1fr);gap:20px}.cj .shots{grid-template-columns:repeat(3,1fr);gap:28px}}'''
ff=''.join(f.replace('Alexandria','CasvoAlex').replace('url(','url('+base) for f in fonts)
body=body.replace('href="#buy"','href="#cj-buy"').replace('src="img/','src="'+base+'img/')
fit='''<section class="fit"><div class="in"><h2>مقاسك على وزنك</h2>'''+''.join(f'<p><b dir="ltr">{a}</b><span>من {x} لـ {y} كجم</span></p>' for a,x,y in[('L',55,70),('XL',70,85),('2XL',85,100),('3XL',100,115)])+'</div></section>\n'
body=body.replace('<section class="ask">',fit+'<section class="ask">')
open('easyorders/block.html','w',encoding='utf8').write('<style>'+ff+rules+'</style>\n<div class="cj">'+body.strip()+'\n<div id="cj-buy"></div></div>')
