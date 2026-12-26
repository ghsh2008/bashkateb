# Builds a/cards.html (Amin look and wording) from the live bakery page r/index.html. Re-run after any change to r/index.html.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf8').read()
R=[
('<title>بطاقات التموين – باشكاتب</title>','<title>الحصص – أمين حسابات المخابز</title>',1),
('<link rel="icon" href="/favicon.ico">','<link rel="icon" href="/a/logo.svg" type="image/svg+xml">',1),
('<img src="/assets/bashkateb-mark.svg" alt=""><div class="t"><b id="nm">باشكاتب</b><small id="sb">بطاقات التموين</small></div>','<a id="bk" href="/a/" aria-label="رجوع للرئيسية" style="display:flex"><img src="/a/logo.svg" alt=""></a><div class="t"><b id="nm">أمين</b><small id="sb">الحصص</small></div>',1),
('--teal:#00C7D6;--teal2:#E3F8FA','--teal:#F2B632;--teal2:#FFF4D6',1),
("var FT='<div class=\"ft\">باشكاتب · bashkateb.net</div>'","var FT='<div class=\"ft\">أمين حسابات المخابز</div>'",1),
('لو نسيت كودك إنت، ابعت كلمة «كود» على واتساب باشكاتب ويوصلك كود جديد.','لو نسيت كودك إنت، كلّم الدعم ويوصلك كود جديد.',1),
('الرابط ناقص. افتح الرابط اللي وصلك على الواتساب، أو اكتب «كشف» على واتساب باشكاتب.','الرابط ناقص. افتح الرابط اللي استلمته زي ما هو.',1),
('نسيت الكود؟ اكتب «كود» على واتساب باشكاتب ويوصلك كود جديد.','نسيت الكود؟ كلّم الدعم ويوصلك كود جديد.',1),
('أو اكتب «كود» على واتساب باشكاتب.','أو كلّم الدعم.',1),
('اضغط + صرف، أو ابعت على الواتساب: رقم البطاقة والعدد.','اضغط + صرف.',1),
('الكود وصلك على الواتساب مع الرابط.','الكود اللي استلمته مع الرابط.',1),
('<body>\n<header>','<body>\n<a class="np" id="bk2" href="/a/" style="display:block;background:#06204D;color:#F2B632;text-align:center;padding:7px 10px;font-size:13px;font-weight:700;text-decoration:none">‹ رجوع للرئيسية (الدقيق والتحويلات والربح)</a>\n<header>',1),
('</body>','<script>(function(){var t=new URLSearchParams(location.search).get("t")||"";["bk","bk2"].forEach(function(i){var a=document.getElementById(i);if(a)a.href="/a/?t="+encodeURIComponent(t)})})();</script>\n</body>',1),
]
OFFLINE=[
# Amin keeps handouts without internet (the bakery page /r/ does not): last copy on the device + entries wait when the network fails.
("function queue(){","var PERSIST=(function(){try{var S=window.localStorage;S.setItem('bk:t','1');S.removeItem('bk:t');return true}catch(e){return false}})(); function queue(){",1),
("function saveCache(){}","function saveCache(){if(PERSIST&&BASE&&getPin()&&BASE.month===BASE.today.slice(0,7))ls(':d',JSON.stringify(BASE))}",1),
("function loadCache(){ls(':d',null);return null}","function loadCache(){if(!PERSIST)return null;try{return JSON.parse(ls(':d')||'null')}catch(e){return null}}",1),
(".catch(function(e){if(!e.server){ONLINE=false;render()}fail(e.server?e.message:'مفيش نت، والحركة ما اتسجلتش. اتأكد من النت ودوس «سجّل» تاني.')})}",
 ".catch(function(e){if(!e.server&&PERSIST){ONLINE=false;it.at=new Date().toISOString();var q=queue();q.push(it);setQueue(q);derive();render();ok(u);toast('مفيش نت: الحركة اتحفظت على الجهاز وهتتبعت لما النت يرجع');return}if(!e.server){ONLINE=false;render()}fail(e.server?e.message:'مفيش نت، والحركة ما اتسجلتش. اتأكد من النت ودوس «سجّل» تاني.')})}",1),
("'📴 مفيش نت دلوقتي. البرنامج محتاج نت عشان يسجّل، والأرقام دي من آخر تحديث الساعة '+hm(BASE.at)+'. '",
 "(PERSIST?'📴 مفيش نت دلوقتي. الأرقام دي من آخر تحديث الساعة '+hm(BASE.at)+'، وأي صرف أو دفع تسجّله بيتحفظ على الجهاز ويتبعت لما النت يرجع. ':'📴 مفيش نت دلوقتي. البرنامج محتاج نت عشان يسجّل، والأرقام دي من آخر تحديث الساعة '+hm(BASE.at)+'. ')",1),
("msg.textContent='مفيش نت. البرنامج محتاج نت عشان يفتح، اتأكد من النت وافتحه تاني.'","msg.textContent='مفيش نت، ومفيش نسخة محفوظة على الجهاز ده. افتح البرنامج مرة وإنت متصل بالنت وعلّم «افتكرني»، وبعدها هيفتح من غير نت.'",1),
("if('serviceWorker' in navigator){try{navigator.serviceWorker.getRegistrations().then(function(rs){rs.forEach(function(r){r.unregister()})}).catch(function(){})}catch(e){}}","if('serviceWorker' in navigator){try{navigator.serviceWorker.register('/a/sw.js',{scope:'/a/'}).catch(function(){})}catch(e){}}",1),
]
for a,b,c in OFFLINE:
    assert s.count(a)==c,(a,s.count(a))
    s=s.replace(a,b)
for a,b,c in R:
    assert s.count(a)==c,(a,s.count(a))
    s=s.replace(a,b)
assert 'باشكاتب' not in s, [s[i-40:i+40] for i in [s.find('باشكاتب')]]
open(dst,'w',encoding='utf8').write(s)
print('ok',len(s))
