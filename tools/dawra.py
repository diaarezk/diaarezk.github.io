import json, os, html
Q = json.load(open('questions.json', encoding='utf-8'))
D = json.load(open('tools/dawra.json', encoding='utf-8'))
P = Q['passages']; e = html.escape
WA = 'https://wa.me/966580533143?text=' + 'السلام عليكم، أبغى أحجز في دورة القدرات اللفظي في شهر'.replace(' ', '%20')
CSS = '''*{box-sizing:border-box}body{margin:0;background:#f3f5fa;color:#14213d;font:17px/1.75 Tahoma,Arial,sans-serif}
header{background:#14213d;color:#fff;padding:22px 16px;border-bottom:4px solid #c9a227}header h1{margin:0;font-size:24px}header p{margin:4px 0 0;color:#d6dbe7;font-size:14px}
main{max-width:780px;margin:auto;padding:14px}.c{background:#fff;border-radius:14px;padding:16px;margin:12px 0;box-shadow:0 1px 3px #0001}
.btn{display:inline-block;background:#c9a227;color:#14213d;font-weight:700;border-radius:10px;padding:11px 18px;text-decoration:none;border:0;font:inherit;font-weight:700;cursor:pointer}
.off{background:#e3e6ee;color:#5b6477;pointer-events:none}.g{color:#b0870f;font-weight:700}h2{font-size:21px;margin:4px 0 8px}
footer{text-align:center;color:#5b6477;font-size:14px;padding:22px}a{color:#1f5f80}'''
def page(title, body, idx=True, desc=''):
    return f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>{'' if idx else '<meta name="robots" content="noindex">'}<meta name="description" content="{e(desc)}"><style>{CSS}</style></head><body>{body}
<footer>أ. ضياء رزق – مدرب القدرات اللفظي · واتساب 0580533143 · <a href="/">diaarezk.github.io</a></footer></body></html>'''
os.makedirs('dawra', exist_ok=True)
TEST = '''<header><h1>{t}</h1><p>اكتب اسمك وحل الأسئلة، وفي الآخر اضغط «تسليم» تظهر درجتك والإجابات الصحيحة.</p></header>
<main><input id="nm" placeholder="اكتب اسمك" style="font:inherit;width:100%;padding:11px;border:1px solid #ccd;border-radius:10px"><div id="qs"></div>
<button class="btn" id="go" style="width:100%;margin:10px 0">تسليم وإظهار النتيجة</button><div id="res" class="c" style="display:none;background:#14213d;color:#fff;text-align:center;font-size:21px"></div>
<p style="text-align:center"><a href="/dawra/">الرجوع لصفحة الدورة</a></p></main>
<style>.q{{background:#fff;border-radius:12px;padding:14px;margin:12px 0}}.q h3{{margin:0 0 8px;font-size:17px}}label{{display:block;border:1px solid #d8dce6;border-radius:8px;padding:9px 12px;margin:6px 0;cursor:pointer}}
label.ok{{background:#e3f4ea;border-color:#2e8b57;font-weight:700}}label.bad{{background:#fbe4e4;border-color:#b33}}details{{background:#f3f5fa;border-radius:8px;padding:6px 10px;margin-bottom:8px;font-size:15px}}</style>
<script>{{const Q={data},L=['أ','ب','ج','د'],e=s=>String(s).replace(/[&<>"']/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]));
document.getElementById('qs').innerHTML=Q.map((q,i)=>`<div class="q"><h3><span class="g">${{i+1}}.</span> ${{q.u&&q.u.length?q.t.split(' ').map((w,k)=>q.u.includes(k)?`<u style="color:#dc2626;font-weight:800">${{e(w)}}</u>`:e(w)).join(' '):e(q.t)}}</h3>${{q.p?`<details><summary>اقرأ القطعة: ${{e(q.p[0])}}</summary>${{e(q.p[1])}}</details>`:''}}${{q.o.map((o,j)=>`<label id="l${{i}}_${{j}}"><input type="radio" name="q${{i}}" value="${{j}}"> ${{L[j]}}) ${{e(o)}}</label>`).join('')}}<div id="x${{i}}" hidden style="background:#f3f5fa;border-radius:8px;padding:8px 12px;margin-top:8px;font-size:15px">${{q.x?'<b>الشرح:</b><br>'+e(q.x).replace(/\\n/g,'<br>'):''}}</div></div>`).join('');
document.getElementById('go').onclick=()=>{{let s=0;Q.forEach((q,i)=>{{const c=document.querySelector(`input[name=q${{i}}]:checked`);document.getElementById(`l${{i}}_${{q.a}}`).classList.add('ok');if(q.x)document.getElementById('x'+i).hidden=false;if(c){{if(+c.value===q.a)s++;else document.getElementById(`l${{i}}_${{c.value}}`).classList.add('bad')}}}});
const r=document.getElementById('res'),n=document.getElementById('nm').value.trim();r.style.display='block';r.textContent=`${{n?n+': ':''}}${{s}} من ${{Q.length}}`;r.scrollIntoView({{behavior:'smooth'}})}}}}</script>'''
cards = []
for i, s in enumerate(D, 1):
    qs = []
    for sec, n in s['h']:
        x = Q['sections'][str(sec)][n - 1]; r = {'t': x['stem'], 'o': x['options'], 'a': x['answer'], 'x': x.get('ex', ''), 'u': x.get('underlinedTokens') if x.get('contextError') else []}
        if x.get('passage'): r['p'] = [P[x['passage']]['title'], P[x['passage']]['body']]
        qs.append(r)
    t = f'واجب الحصة {i}: {s["t"]}'
    open(f'dawra/{i}.html', 'w', encoding='utf-8').write(page(t, TEST.format(t=e(t), data=json.dumps(qs, ensure_ascii=False).replace('</', '<\\/')), idx=False))
    cards.append(f'<div class="c"><div class="g">الحصة {i} · {s["d"]} {s["dt"]} · 8:00 – 9:30 م</div><h2>{e(s["t"])}</h2><a class="btn" data-open="{s["dt"]}T18:30:00Z" href="/dawra/{i}.html">واجب الحصة ({len(qs)} سؤال)</a></div>')
open('dawra/index.html', 'w', encoding='utf-8').write(page('صفحة طلاب دورة القدرات اللفظي', f'''<header><h1>دورة إتقان القدرات اللفظي في شهر</h1><p>صفحتك طول الدورة: احفظها عندك. كل واجب يفتح تلقائيًا بعد الحصة بتاعته.</p></header><main>{"".join(cards)}</main>
<script>document.querySelectorAll('[data-open]').forEach(a=>{{if(new Date()<new Date(a.dataset.open)){{a.classList.add('off');a.textContent='يفتح بعد الحصة'}}}})</script>''', idx=False))
os.makedirs('dawra-lafzi', exist_ok=True)
sched = ''.join(f'<li>{s["d"]} {s["dt"]}: {e(s["t"])}</li>' for s in D)
open('dawra-lafzi/index.html', 'w', encoding='utf-8').write(page('دورة القدرات اللفظي في شهر – أ. ضياء رزق', f'''<header><h1>دورة إتقان القدرات اللفظي في شهر</h1><p>8 حصص أونلاين مباشرة مع أ. ضياء رزق · السبت والثلاثاء 8:00 – 9:30 مساءً · تبدأ 2 يناير 2027</p></header><main>
<div class="c"><h2>ليه الدورة دي؟</h2><ul><li><b>مجموعة صغيرة:</b> 10 طلاب بحد أقصى، والمدرب يتابع كل طالب بنفسه</li><li><b>700 سؤال محلول</b> من الأقسام الأكثر تكرارًا</li><li><b>واجب إلكتروني بعد كل حصة</b> بتصحيح فوري</li><li><b>50 فكرة متكررة في استيعاب المقروء</b> تتشرح فكرة فكرة</li><li><b>اختبار قبلي وبعدي</b> تشوف بيه تحسّنك بالأرقام</li><li>كتيب متدرب PDF وشهادة إتمام</li></ul></div>
<div class="c"><h2>جدول الحصص</h2><ol>{sched}</ol></div>
<div class="c" style="text-align:center"><div class="g" style="font-size:15px">رسوم الدورة كاملة</div><div style="font-size:42px;font-weight:700">200 ريال</div><p>آخر موعد للحجز: الخميس 31 ديسمبر 2026 · المقاعد 10 فقط</p><a class="btn" href="{WA}">احجز مقعدك على الواتساب</a><p style="margin-top:12px">مش متأكد من مستواك؟ <a href="/mustawa/">اختبر مستواك مجانًا في 10 دقايق</a></p></div>
<div class="c"><h2>عن المدرب</h2><p>أ. ضياء رزق، خريج دار العلوم بخبرة تزيد على 20 عامًا، المدرب اللفظي لدورة «سطور». <a href="/about/">اعرف أكثر</a> · <a href="/araa/">آراء الطلاب ونتائجهم</a></p></div></main>''',
    desc='دورة القدرات اللفظي أونلاين في شهر مع أ. ضياء رزق: 8 حصص مباشرة، 700 سؤال محلول، واجبات إلكترونية، ومجموعة 10 طلاب. 200 ريال.'))
if os.path.exists('sitemap.xml'):
    sm = open('sitemap.xml', encoding='utf-8').read()
    if 'dawra-lafzi' not in sm: open('sitemap.xml', 'w', encoding='utf-8').write(sm.replace('</urlset>', '<url><loc>https://diaarezk.github.io/dawra-lafzi/</loc></url></urlset>'))
LV = [[26,4],[45,4],[25,1],[223,3],[44,5],[202,5],[67,7],[144,5],[80,8],[244,3],[191,4],[140,3],[205,9],[165,11],[15,13]]; lq = [dict({'t': x['stem'], 'o': x['options'], 'a': x['answer'], 'x': x.get('ex', ''), 'u': x.get('underlinedTokens') if x.get('contextError') else []}, **({'p': [P[x['passage']]['title'], P[x['passage']]['body']]} if x.get('passage') else {})) for x in (Q['sections'][str(sec)][n - 1] for sec, n in LV)]; LVT = TEST.replace('<p style="text-align:center"><a href="/dawra/">الرجوع لصفحة الدورة</a></p>', '<div id="lv" class="c" style="display:none;text-align:center"></div>').replace("r.scrollIntoView", "const lv=document.getElementById('lv'),k=s>=12?['ممتاز','مستواك عالي، والدورة هتساعدك تثبّت الدرجة وتزوّد السرعة.']:s>=8?['متوسط','عندك أساس كويس، ومحتاج تنظيم واستراتيجيات لكل نوع، ودي بالظبط الدورة.']:['محتاج تأسيس','ابدأ بدري، والدورة هتمشي معاك نوع نوع من الصفر.'];lv.style.display='block';lv.innerHTML=`<h2>مستواك: ${{k[0]}}</h2><p>${{k[1]}}</p><a class='btn' href='/dawra-lafzi/'>شوف تفاصيل الدورة</a> <a class='btn' style='background:#25d366' href='{WA}'>كلم أ. ضياء على الواتساب</a>`;r.scrollIntoView"); os.makedirs('mustawa', exist_ok=True); open('mustawa/index.html', 'w', encoding='utf-8').write(page('اختبار تحديد مستوى القدرات اللفظي مجانًا – أ. ضياء رزق', LVT.format(t='اختبار تحديد المستوى المجاني (15 سؤال)', data=json.dumps(lq, ensure_ascii=False).replace('</', '<' + chr(92) + '/'), WA=WA), desc='اعرف مستواك في القدرات اللفظي في 10 دقائق: 15 سؤالًا من كل الأنواع مع النتيجة فورًا – أ. ضياء رزق.')); sm = open('sitemap.xml', encoding='utf-8').read(); open('sitemap.xml', 'w', encoding='utf-8').write(sm if '/mustawa/' in sm else sm.replace('</urlset>', '<url><loc>https://diaarezk.github.io/mustawa/</loc></url></urlset>')); ixd = open('index.html', encoding='utf-8').read(); bi = ixd.find('>', ixd.find('<body')) + 1; BAN = '<a id="dawra-ban" href="/dawra-lafzi/" style="display:block;background:#14213d;color:#fff;text-align:center;padding:10px 12px;font:700 15px/1.6 Tahoma,Arial,sans-serif;text-decoration:none;border-bottom:3px solid #c9a227">جديد: دورة إتقان القدرات اللفظي في شهر · تبدأ 2 يناير · 10 مقاعد فقط · <span style="color:#c9a227">احجز مقعدك ←</span></a>'; ixd = ixd if 'id="dawra-ban"' in ixd else ixd[:bi] + BAN + ixd[bi:]; open('index.html', 'w', encoding='utf-8').write(ixd); print('dawra pages built'); exec(open('tools/masar.py', encoding='utf-8').read())
