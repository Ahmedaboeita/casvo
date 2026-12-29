"""Builds block.html for the cut-panel (قصات) jacket from the first jacket's block. Usage: build.py <commit sha for image links>"""
import re, sys, pathlib
here = pathlib.Path(__file__).parent
sha = sys.argv[1]
s = (here.parent / 'easyorders/block.html').read_text(encoding='utf8')
img = f'https://cdn.jsdelivr.net/gh/Ahmedaboeita/casvo@{sha}/landing/cuts/img/'
css = s[:s.index('</style>')]
# one background colour per jacket colour, sampled from its photo; order of the store's colour buttons
C = [('black', 'أسود', '#232526'), ('burgundy', 'برجندي', '#4a2825'), ('brown', 'بني', '#332c24')]
css = css[:css.index('\n#product-id:has(form>div:first-child')]
for i, (k, n, d) in enumerate(C):
    on = f'#product-id:has(form>div:first-child .button_variation:nth-child({i+1})[aria-checked=true])'
    css += f'\n{on}{{--d:{d};--g:{d}}}'
    if i: css += f'{on} .cj .x0{{display:none!important}}{on} .cj .x{i}{{display:block!important}}'
css = css.replace('body{--d:#1b1c1f;--g:#bdbab6}', 'body{--d:#232526;--g:#232526}')
css += '\n.cj .fit,.cj .fit h2{color:#fff}.cj .fit p{border-color:#ffffff59}#product-id>div:has(.button_variation) :is(.product_name,.product_price,.product_price span){color:#fff!important}#product-id>div:has(.button_variation) :is(s,del,.line-through){color:#ffffffb8!important}'
css += '\n.cj .four{grid-template-columns:repeat(3,1fr)!important}.cj .hero .ph{background:#fff}.cj .hero img,.cj .see img,.cj .four img{object-position:50% 50%}.cj .four img{aspect-ratio:1;background:#fff}.cj .see img{background:#fff}.cj .ship{font-weight:700}.cj .price s{font-size:22px;font-weight:500;opacity:.75;margin-inline-start:10px}'
def pics(lazy): return ''.join(f'<img class="x x{i}" src="{img}{k}.webp" width="1100" height="1467" alt="جاكيت جلد قصات {n}"' + (' loading="lazy"' if i or lazy else ' fetchpriority="high"') + '>' for i, (k, n, d) in enumerate(C))
four = ''.join(f'<figure><img src="{img}{k}.webp" width="1100" height="1467" loading="lazy" alt="الجاكيت اللون ال{n}"><figcaption>{n}</figcaption></figure>' for k, n, d in C)
shot = lambda f, a, b, t: f'<figure><img src="{img}{f}.webp" loading="lazy" width="760" height="950" alt="{a}"><figcaption><b>{b}</b>{t}</figcaption></figure>'
fit = ''.join(f'<p><b dir="ltr">{a}</b><span>من {x} لـ {y} كجم</span></p>' for a, x, y in [('L', 50, 60), ('XL', 60, 70), ('2XL', 70, 80), ('3XL', 80, 90)])
body = f'''<header class="hero"><div class="ph">{pics(False)}</div>
<div><h1>جاكيت جلد قصات</h1><p class="price">1297 <small>جنيه</small><s>1700</s></p><p class="ship">الشحن مجاني</p><a class="btn" href="#cj-buy">اطلب الجاكيت</a><p>قصات على الصدر والكتف، وقصة بوكس فيت واسعة. جلد سكاي، ومتبطن ستان حرير.</p></div></header>
<section class="cols"><div class="in"><h2>تلات ألوان، كلهم من L لـ 3XL</h2><div class="four">{four}</div></div></section>
<section class="det"><div class="in"><h2>قرّب وشوف الشغل</h2><div class="shots">
{shot('cut', 'قصات الصدر في الجاكيت البرجندي', 'قصات بخياطة ظاهرة', 'القصات ماشية على الصدر ومن الكتف لتحت. الصورة من اللون البرجندي.')}
{shot('snap', 'الكباسين فوق سوستة الجاكيت البرجندي', 'سوستة عليها غطا بكباسين', 'تلبسه مقفول أو مفتوح. الصورة من اللون البرجندي.')}
{shot('cuff', 'وسط الجاكيت البني الأستك والأسورة', 'وسط بأستك وأسورة بكباسة', 'وجيبين على الجنب. الصورة من اللون البني.')}
</div></div></section>
<section class="fit"><div class="in"><h2>مقاسك على وزنك</h2>{fit}</div></section>
<section class="ask"><div class="in"><h2>قبل ما تطلب</h2>
<details open><summary>أنا بين مقاسين، آخد أنهي؟</summary><p>القصة واسعة أصلاً. لو وزنك على الحد بين مقاسين، خد الأكبر لو هتلبس تحته تقيل، والأصغر لو بتحبه أقرب للجسم.</p></details>
<details><summary>الخامة إيه؟</summary><p>جلد سكاي، والبطانة ستان حرير.</p></details>
<details><summary>الشحن بكام؟</summary><p>الشحن مجاني، والسعر 1297 جنيه لكل الألوان والمقاسات.</p></details>
</div></section>
<div id="cj-buy"></div><div class="see">{pics(True)}</div>'''
(here / 'block.html').write_text(css + '</style>\n<div class="cj">' + body + '</div>', encoding='utf8')
