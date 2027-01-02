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
NOTYET=[
# Amin only (27 Dec 2026): two more filters on the cards list: no bread taken today (and still has quota), nothing taken this month. With a count and a print button.
("['done','خلّصت'],['review','محتاجة مراجعة']]","['done','خلّصت'],['notoday','ما صرفش النهارده'],['nomonth','ما صرفش الشهر ده'],['review','محتاجة مراجعة']]",1),
("box.innerHTML='';var q=norm(Q);","box.innerHTML='';var q=norm(Q);var NY=FILTER==='notoday'||FILTER==='nomonth',CAP=NY?5000:400,dd=current()?localToday():D.day,tk={};D.moves.forEach(function(m){if(m.kind==='take'&&m.move_date===dd)tk[m.card_id]=1});",1),
("if(FILTER==='review'&&!x.review)return false;","if(FILTER==='notoday'&&(tk[x.id]||!(x.remaining>0)))return false;if(FILTER==='nomonth'&&x.taken>0)return false;if(FILTER==='review'&&!x.review)return false;",1),
("list.slice(0,400).forEach(function(x){","if(NY)box.appendChild(el('div',{cls:'it'},[el('b',{text:fmt(list.length)+' بطاقة '+(FILTER==='notoday'?'ما صرفتش يوم '+dm(dd)+' ولسه ليها باقي':'ما صرفتش خالص في '+monName(D.month))}),el('button',{cls:'btn o np',type:'button',text:'🖨️ طباعة',style:'width:auto;margin:0;padding:6px 14px',onclick:function(){window.print()}})]));list.slice(0,CAP).forEach(function(x){",1),
("if(list.length>400)box.appendChild(el('div',{cls:'it'},[el('span',{cls:'mut',text:'فيه '+(list.length-400)+' بطاقة كمان","if(list.length>CAP)box.appendChild(el('div',{cls:'it'},[el('span',{cls:'mut',text:'فيه '+(list.length-CAP)+' بطاقة كمان",1),
]
SUB=[
# Amin only (1 Jan 2027): a bakery that sells bread by monthly subscription, not ration cards (its per_person is 0). Its customer statement is the short one:
# name, month, total taken, what is left, then the handouts by date. No carried-over line, no flour kilos, no ration wording.
("function statementHtml(c){var s=statementRows(c);",
 "function SUB(){return !!D&&Number(D.per_person)===0}\nfunction d2(d){return d.slice(8,10)+'/'+d.slice(5,7)}\nfunction subSum(c,s){var tk=0;s.rows.forEach(function(x){if(x.m.kind!=='pay')tk=r2(tk+Number(x.m.loaves!=null?x.m.loaves:x.m.qty))});return{sub:r2(c.carried+c.credit+c.adjust),taken:tk,left:c.remaining}}\nfunction subLeft(n){return n<0?'زيادة '+fmt(-n)+' رغيف':fmt(n)+' رغيف'}\nfunction subHtml(c,s){var t=subSum(c,s),d=c.debt||0;return '<div class=\"doc\">'+head('كشف شهري '+esc(monName(D.month)))+'<div><b>'+esc(c.name)+'</b></div>'+'<div class=\"tot\"><span>الاشتراك</span><span>'+fmt(t.sub)+' رغيف</span></div><div class=\"tot\"><span>الإجمالي (اتصرف)</span><span>'+fmt(t.taken)+' رغيف</span></div><div class=\"tot big\"><span>المتبقي</span><span>'+esc(subLeft(t.left))+'</span></div>'+'<table><tr><th>التاريخ</th><th>العدد</th></tr>'+(s.rows.length?s.rows.map(function(x){var m=x.m;return '<tr><td>'+dmy(m.move_date)+'</td><td class=\"n\">'+esc(m.kind==='pay'?'دفع '+fmt(m.amount)+' ج':fmt(m.loaves!=null?m.loaves:m.qty)+(m.on_credit?' (آجل)':''))+'</td></tr>'}).join(''):'<tr><td colspan=\"2\">مفيش صرف الشهر ده</td></tr>')+'</table>'+(d>0.004?'<div class=\"tot big\"><span>عليه آجل</span><span>'+fmt(d)+' جنيه</span></div>':'')+FT+'</div>'}\nfunction subText(c,s){var t=subSum(c,s),d=c.debt||0;return D.name+'\\n📄 كشف شهري كامل:\\n\\nاسم: '+c.name+'\\nشهر: '+monName(D.month)+'\\n\\nالاشتراك: '+fmt(t.sub)+' رغيف\\nالإجمالي: '+fmt(t.taken)+' رغيف\\nالمتبقي: '+subLeft(t.left)+'\\n\\nتفاصيل الصرف:\\n'+(s.rows.length?s.rows.map(function(x){var m=x.m;return d2(m.move_date)+' - '+(m.kind==='pay'?'دفع '+fmt(m.amount)+' ج':fmt(m.loaves!=null?m.loaves:m.qty)+(m.on_credit?' آجل':''))}).join('\\n'):'مفيش صرف الشهر ده')+(d>0.004?'\\n\\nعليه آجل: '+fmt(d)+' جنيه':'')}\nfunction statementHtml(c){var s=statementRows(c);if(SUB())return subHtml(c,s);",1),
("function statementText(c){var s=statementRows(c),d=c.debt||0;","function statementText(c){var s=statementRows(c),d=c.debt||0;if(SUB())return subText(c,s);",1),
("function balTxt2(n){return n>0?","function balTxt2(n){if(SUB())return balTxt(n);return n>0?",1),
("placeholder:'سيبها فاضية: الأفراد × '+D.per_person","placeholder:Number(D.per_person)===0?'عدد أرغفة الاشتراك في الشهر':Number(D.per_day)>0?'سيبها فاضية: الأفراد × '+D.per_day+' × أيام الشهر':'سيبها فاضية: الأفراد × '+D.per_person",1),
]
for a,b,c in SUB:
    assert s.count(a)==c,(a,s.count(a))
    s=s.replace(a,b)
for a,b,c in NOTYET:
    assert s.count(a)==c,(a,s.count(a))
    s=s.replace(a,b)
for a,b,c in OFFLINE:
    assert s.count(a)==c,(a,s.count(a))
    s=s.replace(a,b)
for a,b,c in R:
    assert s.count(a)==c,(a,s.count(a))
    s=s.replace(a,b)
assert 'باشكاتب' not in s, [s[i-40:i+40] for i in [s.find('باشكاتب')]]
open(dst,'w',encoding='utf8').write(s)
print('ok',len(s))
