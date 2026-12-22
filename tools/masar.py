MWA = 'https://wa.me/966580533143?text=' + 'السلام عليكم، أبغى أحجز حصة خصوصي قدرات لفظي'.replace(' ', '%20')
NS2 = sorted(Q['sections'], key=int)
days = [NS2[i * 9:(i + 1) * 9] for i in range(28)]
rows = ''
for d, secs in enumerate(days, 1):
    links = ' '.join('<a href="/qism/' + s + '/">' + s + '</a>' for s in secs)
    nq = sum(len(Q['sections'][s]) for s in secs)
    wk = '<h2 style="margin-top:18px">الأسبوع ' + str((d - 1) // 7 + 1) + '</h2>' if (d - 1) % 7 == 0 else ''
    rows += wk + '<label class="dy"><input type="checkbox" data-d="' + str(d) + '"> <b>اليوم ' + str(d) + '</b> · الأقسام ' + secs[0] + '–' + secs[-1] + ' (' + str(nq) + ' سؤال)<br><span class="ln">' + links + '</span></label>'
rows += '<h2 style="margin-top:18px">المراجعة</h2>'
rows += '<label class="dy"><input type="checkbox" data-d="29"> <b>اليوم 29</b> · راجع كل الأسئلة اللي غلطت فيها من كراسة الأخطاء</label>'
rows += '<label class="dy"><input type="checkbox" data-d="30"> <b>اليوم 30</b> · <a href="/mustawa/">اختبر مستواك</a> تاني وقارن درجتك بأول يوم</label>'
MB = '''<header><h1>المسار المنظّم: القدرات اللفظي في 30 يوم</h1><p>خطة يومية جاهزة لكل الأقسام (252 قسم · ''' + str(sum(len(v) for v in Q['sections'].values())) + ''' سؤال) بشرح فيديو لكل قسم – أ. ضياء رزق</p></header><main>
<div class="c"><h2>إزاي تمشي على الخطة؟</h2><ol><li>كل يوم افتح أقسام اليوم، واتفرّج على <b>شرح الفيديو</b> للقسم.</li><li>حلّ القسم <b>تفاعليًا</b> واكتب كل سؤال غلطت فيه في كراسة الأخطاء.</li><li>علّم على اليوم ✔ هنا، والتقدّم بيتحفظ على جهازك.</li></ol><div id="bar" style="background:#e3e6ee;border-radius:8px;height:14px;overflow:hidden"><div id="fill" style="background:#c9a227;height:100%;width:0"></div></div><p id="pct" class="g" style="margin:6px 0 0">0 من 30 يوم</p></div>
<div class="c" style="border:2px solid #c9a227"><h2>عايز تمشي مع أ. ضياء بنفسه؟</h2><ul><li><b>حصة خصوصي لوحدك: 100 ريال</b> للحصة، في الميعاد اللي يناسبك</li><li><b>دورة الشهر في مجموعة: 200 ريال</b> · 8 حصص مباشرة + واجبات إلكترونية · <a href="/dawra-lafzi/">التفاصيل والمقاعد</a></li></ul><a class="btn" href="''' + MWA + '''">احجز على الواتساب</a></div>
<div class="c">''' + rows + '''</div></main>
<style>.dy{display:block;border:1px solid #d8dce6;border-radius:10px;padding:10px 12px;margin:8px 0}.dy input{transform:scale(1.3);margin-left:6px}.ln a{display:inline-block;margin:4px 6px 0 0}</style>
<script>var K='masar-done',D={};try{D=JSON.parse(localStorage.getItem(K)||'{}')}catch(x){}
function up(){var n=0;for(var k in D)if(D[k])n++;document.getElementById('fill').style.width=(n/30*100)+'%';document.getElementById('pct').textContent=n+' من 30 يوم'}
document.querySelectorAll('[data-d]').forEach(function(c){c.checked=!!D[c.dataset.d];c.onchange=function(){D[c.dataset.d]=c.checked;try{localStorage.setItem(K,JSON.stringify(D))}catch(x){}up()}});up()</script>'''
os.makedirs('masar', exist_ok=True)
open('masar/index.html', 'w', encoding='utf-8').write(page('المسار المنظّم للقدرات اللفظي في 30 يوم – أ. ضياء رزق', MB, desc='خطة مذاكرة يومية مجانية لكل أقسام القدرات اللفظي (252 قسم) بشرح فيديو لكل قسم، مجانًا من أ. ضياء رزق، مع حصص خصوصي أو دورة جماعية لمن يريد.'))
sm = open('sitemap.xml', encoding='utf-8').read()
if '/masar/' not in sm: open('sitemap.xml', 'w', encoding='utf-8').write(sm.replace('</urlset>', '<url><loc>https://diaarezk.github.io/masar/</loc></url></urlset>'))
lp = open('dawra-lafzi/index.html', encoding='utf-8').read()
if '/masar/' not in lp: open('dawra-lafzi/index.html', 'w', encoding='utf-8').write(lp.replace('اختبر مستواك مجانًا في 10 دقايق</a></p>', 'اختبر مستواك مجانًا في 10 دقايق</a></p><p style="font-size:14px">مش هتلحق الدورة؟ <a href="/masar/">خطة مذاكرة مجانية 30 يوم، أو حصة خصوصي بـ 100 ريال</a></p>'))
for fp, a, b in [('index.html', '10 مقاعد فقط', 'آخر حجز 31 ديسمبر'), ('dawra-lafzi/index.html', ' · المقاعد 10 فقط', ''), ('dawra-lafzi/index.html', 'واجبات إلكترونية، ومجموعة 10 طلاب.', 'واجبات إلكترونية ومتابعة شخصية.'), ('dawra-lafzi/index.html', '<b>مجموعة صغيرة:</b> 10 طلاب بحد أقصى، والمدرب يتابع كل طالب بنفسه', '<b>متابعة شخصية:</b> المدرب يتابع كل طالب بنفسه ويصحح واجباته')]:
    t = open(fp, encoding='utf-8').read()
    if a in t: open(fp, 'w', encoding='utf-8').write(t.replace(a, b))
print('masar built'); exec(open('tools/portal.py', encoding='utf-8').read())
