import random
PJ = json.load(open('tools/portal.json', encoding='utf-8'))
def qlist(refs):
    out = []
    for sec, n in refs:
        x = Q['sections'][str(sec)][n - 1]; r = {'t': x['stem'], 'o': x['options'], 'a': x['answer'], 'x': x.get('ex', ''), 'u': x.get('underlinedTokens') if x.get('contextError') else []}
        if x.get('passage'): r['p'] = [P[x['passage']]['title'], P[x['passage']]['body']]
        out.append(r)
    return out
def mk(fn, t, refs):
    open('dawra/' + fn, 'w', encoding='utf-8').write(page(t, TEST.format(t=e(t), data=json.dumps(qlist(refs), ensure_ascii=False).replace('</', '<' + chr(92) + '/')), idx=False))
LAST = D[-1]['dt'] + 'T18:30:00Z'
mk('qabli.html', 'الاختبار القبلي (30 سؤال)', PJ['pre'])
mk('baadi.html', 'الاختبار البعدي (30 سؤال)', PJ['post'])
allc = [r for s in PJ['cls'] for r in s]
random.Random(7).shuffle(allc)
NF = 7
for i in range(NF):
    mk('khitami-' + str(i + 1) + '.html', 'الاختبار الختامي ' + str(i + 1) + ' من ' + str(NF) + ' (أسئلة الحصص)', allc[i * 50:(i + 1) * 50])
def btn(href, label, op=None, k=None):
    return '<a class="btn" style="margin:4px 0 4px 6px"' + (' data-open="' + op + '"' if op else '') + (' data-k="' + k + '"' if k else '') + ' href="' + href + '">' + label + '</a>'
sess = ''
for i, s in enumerate(D, 1):
    sess += '<div class="c"><div class="g">الحصة ' + str(i) + ' · ' + s['d'] + ' ' + s['dt'] + ' · 8:00 – 9:30 مساءً</div><h2>' + e(s['t']) + '</h2><div data-live="' + s['dt'] + 'T17:00:00Z" style="margin:0 0 6px;color:#5b6477;font-size:15px">زرار دخول الحصة (Zoom) بيظهر هنا قبلها بساعة.</div>' + btn('/dawra/' + str(i) + '.html', 'واجب الحصة ' + str(i), s['dt'] + 'T18:30:00Z', 'w' + str(i)) + '</div>'
fin = ''.join(btn('/dawra/khitami-' + str(i + 1) + '.html', 'الختامي ' + str(i + 1), LAST, 'k' + str(i + 1)) for i in range(NF))
PORTAL = '''<header><h1>دورة إتقان القدرات اللفظي في شهر</h1><p>صفحتك طول الدورة. احفظها في المفضلة، وكل اختبار بيفتح في ميعاده لوحده.</p></header><main><div id="gate" class="c" style="border:2px solid #c9a227"><p>جاري التحميل...</p></div><div id="portal" style="display:none"><p id="hi" style="margin:4px"></p>
<div class="c" style="border:2px solid #c9a227"><h2>ابدأ من هنا</h2><ol><li>حلّ <b>الاختبار القبلي</b> قبل أول حصة. درجتك بتتحفظ لوحدها وبتوصل لأ. ضياء.</li><li>يوم الحصة ادخل الصفحة دي، وزرار <b>دخول الحصة (Zoom)</b> بيظهر قبلها بساعة.</li><li>بعد الحصة بنص ساعة يفتح <b>واجبها</b> هنا.</li><li>في آخر الدورة حلّ <b>الختامية</b> و<b>البعدي</b>، وقارن درجتك بالقبلي في «نتايجي».</li></ol></div>
<div class="c"><h2>نتايجي</h2><div id="myres"></div></div>
<div class="c"><h2>حقيبة المتدرب (PDF)</h2><p style="margin:0 0 6px">كتيب المتدرب وشرح الحصص الثمانية. اضغط على الملف وهينزل عندك.</p><div id="files"></div></div>
<div class="c"><div class="g">قبل أول حصة</div><h2>الاختبار القبلي</h2><p style="margin:0 0 6px">30 سؤال من كل الأنواع، عشان نعرف مستواك من البداية.</p>''' + btn('/dawra/qabli.html', 'ابدأ الاختبار القبلي', None, 'qabli') + '''</div>
<h2 style="margin:18px 4px 4px">الحصص والواجبات</h2>''' + sess + '''
<h2 style="margin:18px 4px 4px">الاختبارات الختامية</h2>
<div class="c"><p style="margin:0 0 6px">كل أسئلة الحصص (350 سؤال) متقسّمة على 7 اختبارات، كل اختبار 50 سؤال مخلوط من كل الأنواع. تفتح بعد آخر حصة.</p>''' + fin + '''<hr style="border:0;border-top:1px solid #e3e6ee;margin:12px 0"><h2>الاختبار البعدي</h2><p style="margin:0 0 6px">30 سؤال بنفس مستوى القبلي، عشان تشوف اتحسنت قد إيه.</p>''' + btn('/dawra/baadi.html', 'الاختبار البعدي', LAST, 'baadi') + '''</div>
<div class="c"><h2>تدريب إضافي مجاني</h2><p style="margin:0 0 6px">لو عايز تحل أكتر بين الحصص:</p>''' + btn('/qism/', 'كل الأقسام (252 قسم بفيديو)') + btn('/masar/', 'خطة المذاكرة 30 يوم') + '''</div>
<div class="c" style="text-align:center"><p style="margin:0 0 6px">أي سؤال أو مشكلة في رابط؟</p><a class="btn" style="background:#25d366" href="https://wa.me/966580533143">كلم أ. ضياء على الواتساب</a></div></div></main><script src="/dawra/gate.js"></script>
<script>document.querySelectorAll('[data-open]').forEach(function(a){if(new Date()<new Date(a.dataset.open)){a.classList.add('off');a.textContent=a.textContent+' (يفتح في ميعاده)'}})</script>'''
open('dawra/index.html', 'w', encoding='utf-8').write(page('صفحة طلاب دورة القدرات اللفظي', PORTAL, idx=False))
SITE = 'https://diaarezk.github.io'
def msg(t, b):
    return '<div class="c"><h2>' + t + '</h2><textarea readonly style="width:100%;min-height:120px;font:inherit;font-size:15px;border:1px solid #d8dce6;border-radius:10px;padding:10px">' + b + '</textarea><button class="btn cp" style="margin-top:6px">نسخ الرسالة</button></div>'
rows = ''.join('<tr><td>' + s['d'] + ' ' + s['dt'] + '</td><td>الحصة ' + str(i) + ': ' + e(s['t']) + '</td><td>قبلها بساعة: رابط الحصة في الجروب · بعدها: «الواجب فتح»</td></tr>' for i, s in enumerate(D, 1))
IDARA = '''<header><h1>إدارة الدورة – للمدرب فقط</h1><p>كل اللي هيحصل في الدورة، وإنت بتعمل إيه في كل خطوة. الصفحة دي مش ظاهرة في جوجل.</p></header><main>
<div class="c"><h2>الروابط المهمة</h2><ul><li>صفحة الحجز (للتسويق): <a href="/dawra-lafzi/">''' + SITE + '''/dawra-lafzi/</a></li><li>صفحة الطلاب (تبعتها بعد الدفع بس): <a href="/dawra/">''' + SITE + '''/dawra/</a></li><li>اختبار المستوى المجاني: <a href="/mustawa/">''' + SITE + '''/mustawa/</a></li><li>الاختبار القبلي: <a href="/dawra/qabli.html">qabli</a> · البعدي: <a href="/dawra/baadi.html">baadi</a></li></ul></div>
<div class="c"><h2>إزاي الطالب بيمشي</h2><ol><li>يشوف الإعلان ← صفحة الحجز ← يكلمك واتساب.</li><li>تبعتله بيانات التحويل، يحوّل ويبعت صورة الإيصال.</li><li>تديله كود من تاب «الأكواد» في الشيت (اكتب جنبه في الملاحظات إنه اتباع)، وتبعتله «رسالة الترحيب» تحت.</li><li>يدخل صفحة الطلاب باسمه والكود، ويحل القبلي قبل أول حصة.</li><li>كل حصة: زرار Zoom بيظهر له لوحده قبلها بساعة، وبعدها الواجب بيفتح.</li><li>بعد آخر حصة: الختامية والبعدي بيفتحوا لوحدهم، وكل الدرجات بتوصلك هنا.</li></ol><p class="g">كل درجات الطلاب بتتحفظ لوحدها في الشيت «دورة القدرات - الأكواد والنتائج» على حساب الفيديوهات، وتظهر هنا تحت في «نتايج الطلاب».</p></div>
<div class="c"><h2>تجهيزات مرة واحدة</h2><ul><li>اعمل جروب واتساب للدورة، وخلّي الإرسال للمشرفين بس وقت الحصص.</li><li>رابط Zoom الثابت بيتحط في خانة B1 في تاب «الإعدادات» في الشيت، وبيظهر للطلاب لوحده قبل كل حصة بساعة. لو غيّرته، اكتب الجديد مكانه.</li><li>جهّز ملفات العرض PDF على الآيباد.</li></ul></div>
<div class="c"><h2>الجدول</h2><table style="width:100%;border-collapse:collapse;font-size:15px">''' + rows + '''<tr><td>''' + D[-1]['dt'] + '''</td><td>بعد آخر حصة</td><td>اعلن في الجروب: الختامية والبعدي فتحوا</td></tr></table></div>
<div class="c"><h2>نتايج الطلاب</h2><input id="ak" placeholder="مفتاح الإدارة" dir="ltr" style="font:inherit;padding:9px;border:1px solid #ccd;border-radius:10px"> <button class="btn" id="ab">عرض</button><div id="ar" style="overflow:auto;margin-top:10px"></div></div>
''' + msg('رسالة الترحيب بعد الدفع', 'أهلًا بيك في دورة إتقان القدرات اللفظي 🌟&#10;وصلني التحويل، مقعدك اتأكد.&#10;1) صفحتك طول الدورة (احفظها): ' + SITE + '/dawra/&#10;2) ادخل باسمك والكود ده: (حط الكود هنا)&#10;3) حل الاختبار القبلي قبل أول حصة.&#10;4) جروب الدورة للتذكير: (حط رابط الجروب هنا)&#10;أول حصة السبت 2 يناير الساعة 8 مساءً على Zoom، والزرار بيظهر في صفحتك قبلها بساعة.') + msg('تذكير قبل الحصة بساعة', 'تذكير: حصة النهارده الساعة 8 مساءً ⏰&#10;ادخل صفحة الدورة وهتلاقي زرار «ادخل الحصة الآن»: ' + SITE + '/dawra/&#10;جهّز ورقة وقلم.') + msg('بعد الحصة', 'شكرًا على حضوركم 🌟 واجب الحصة فتح دلوقتي على صفحة الدورة:&#10;' + SITE + '/dawra/&#10;حلّه، ودرجتك بتوصلني لوحدها.') + msg('بعد آخر حصة', 'مبروك خلّصتوا الدورة 🎉&#10;الاختبارات الختامية السبعة والاختبار البعدي فتحوا على صفحة الدورة:&#10;' + SITE + '/dawra/&#10;حلّوا البعدي، وهتشوفوا مقارنته بالقبلي في «نتايجي».') + '''</main>
<script src="/dawra/gate.js"></script><script src="/dawra/idara.js"></script><script>document.querySelectorAll('.cp').forEach(function(b){b.onclick=function(){var t=b.previousElementSibling;t.select();try{navigator.clipboard.writeText(t.value)}catch(x){document.execCommand('copy')}b.textContent='اتنسخت ✓'}})</script>'''
os.makedirs('dawra/idara', exist_ok=True)
open('dawra/idara/index.html', 'w', encoding='utf-8').write(page('إدارة دورة القدرات اللفظي', IDARA, idx=False))
import glob
for f in glob.glob('dawra/*.html') + ['mustawa/index.html']:
    if f == 'dawra/index.html': continue
    h = open(f, encoding='utf-8').read()
    if 'gate.js' not in h:
        h = h.replace('</body>', '<script src="/dawra/gate.js"></script></body>')
        open(f, 'w', encoding='utf-8').write(h)
for j in ('gate.js', 'idara.js'):
    open('dawra/' + j, 'w', encoding='utf-8').write(open('tools/' + j, encoding='utf-8').read())
print('portal built'); exec(open('tools/fix_sa.py', encoding='utf-8').read())
