# Builds a/goods.html (Amin look and wording) from the live ration-goods page j/index.html. Re-run after any change to j/index.html.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf8').read()
R=[
('<title>الجمعية – باشكاتب</title>','<title>السلع – أمين حسابات المخابز</title>',1),
('<link rel="icon" href="/favicon.ico">','<link rel="icon" href="/a/logo.svg" type="image/svg+xml">',1),
('<img src="/assets/bashkateb-mark.svg" alt=""><div class="t"><b id="nm">باشكاتب</b><small id="sb">الجمعية</small></div>','<img src="/a/logo.svg" alt=""><div class="t"><b id="nm">أمين</b><small id="sb">السلع</small></div>',1),
('--teal:#00C7D6;--teal2:#E3F8FA','--teal:#F2B632;--teal2:#FFF4D6',1),
('الرابط ناقص. افتح الرابط اللي وصلك على الواتساب.','الرابط ناقص. افتح الرابط اللي استلمته زي ما هو.',1),
('كل واحد ليه كود باسمه، وصله على الواتساب.','كل واحد ليه كود باسمه.',1),
('<body>\n<header>','<body>\n<a class="np" id="bk2" href="/a/" hidden style="background:#06204D;color:#F2B632;text-align:center;padding:7px 10px;font-size:13px;font-weight:700;text-decoration:none">‹ رجوع للرئيسية (المخبز والدقيق والربح)</a>\n<header>',1),
('</body>','<script>(function(){var b=(new URLSearchParams(location.search).get("b")||"").toLowerCase(),a=document.getElementById("bk2");if(a&&/^[a-f0-9]{24,64}$/.test(b)){a.href="/a/?t="+b;a.hidden=false;a.style.display="block"}})();</script>\n</body>',1),
]
for a,b,c in R:
    assert s.count(a)==c,(a,s.count(a))
    s=s.replace(a,b)
assert 'باشكاتب' not in s
open(dst,'w',encoding='utf8').write(s)
print('ok',len(s))
