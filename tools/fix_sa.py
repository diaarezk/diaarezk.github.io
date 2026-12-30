# Saudi-dialect wording for student-facing pages + trial-session promo (runs last in the build chain).
MON = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']
def nice(dt): return str(int(dt[8:])) + ' ' + MON[int(dt[5:7]) - 1]
TWA = 'https://wa.me/966580533143?text=' + 'السلام عليكم، أبغى أحضر الحصة التجريبية المجانية للقدرات اللفظي'.replace(' ', '%20')
MWA2 = 'https://wa.me/966580533143?text=' + 'السلام عليكم، أبغى أحجز حصة خاصة قدرات لفظي'.replace(' ', '%20')
sch = ''.join(f'<li><b>{s["d"]} {nice(s["dt"])}</b>: {e(s["t"])}</li>' for s in D)
LP = f'''<header><h1>دورة إتقان القدرات اللفظي في شهر</h1><p>8 حصص أونلاين مباشرة مع أ. ضياء رزق · السبت والثلاثاء 8:00 – 9:30 مساءً بتوقيت مكة · تبدأ السبت 2 يناير 2027</p></header><main>
<div class="c" style="border:2px solid #c9a227;text-align:center"><div class="g" style="font-size:15px">قبل ما تقرر</div><h2>حصة تجريبية مجانية</h2><p>الثلاثاء 29 ديسمبر · 8:00 مساءً · 45 دقيقة على Zoom<br>نشرح فيها التناظر اللفظي ونحل أسئلة مع بعض، وتشوف طريقة الشرح بنفسك.</p><form id="tf" style="max-width:360px;margin:8px auto 0;text-align:right"><input name="tn" placeholder="الاسم" required style="width:100%;box-sizing:border-box;font:inherit;padding:10px;margin:4px 0;border:1px solid #ccd;border-radius:10px"><input name="tp" type="tel" inputmode="tel" placeholder="رقم الواتساب (05xxxxxxxx)" required style="width:100%;box-sizing:border-box;font:inherit;padding:10px;margin:4px 0;border:1px solid #ccd;border-radius:10px" dir="ltr"><select name="tg" style="width:100%;box-sizing:border-box;font:inherit;padding:10px;margin:4px 0;border:1px solid #ccd;border-radius:10px"><option>ثالث ثانوي</option><option>ثاني ثانوي</option><option>خريج</option><option>جامعي</option><option>أخرى</option></select><button class="btn" style="width:100%;border:0;cursor:pointer;font:inherit">سجّل في الحصة التجريبية</button></form><p id="tm" style="font-weight:700"></p><p style="font-size:14px">أو <a href="{TWA}">سجّل على الواتساب</a></p></div>
<div class="c"><h2>ليش هذي الدورة؟</h2><ul><li><b>700 سؤال محلول</b> من الأقسام الأكثر تكرارًا</li><li><b>واجب إلكتروني بعد كل حصة</b> يتصحح فورًا، والمدرب يتابع نتائجك</li><li><b>50 فكرة متكررة في استيعاب المقروء</b> نشرحها فكرة فكرة</li><li><b>اختبار قبلي وبعدي</b> يوضح لك تحسّنك بالأرقام</li><li><b>صفحة خاصة لك بكود</b>: ملفات الدورة والواجبات ورابط الحصة في مكان واحد</li><li>كتيب المتدرب PDF وشهادة إتمام</li></ul></div>
<div class="c"><h2>جدول الحصص</h2><ol>{sch}</ol></div>
<div class="c"><h2>نتائج طلاب سابقين</h2><ul><li>قدرات محوسب: لفظي 100 · كمي 100</li><li>قدرات علمي 2024: لفظي 95.6 · الكلية 98</li></ul><a href="/araa/">شوف النتائج وفيديوهات آراء الطلاب وأولياء الأمور</a></div>
<div class="c" style="text-align:center"><div class="g" style="font-size:15px">رسوم الدورة كاملة</div><div style="font-size:42px;font-weight:700">200 ريال</div><p>يعني 25 ريال للحصة (90 دقيقة)<br>آخر موعد للحجز: الخميس 31 ديسمبر 2026</p><a class="btn" href="{WA}">احجز مقعدك على الواتساب</a><p style="margin-top:12px">مو متأكد من مستواك؟ <a href="/mustawa/">اختبر مستواك مجانًا في 10 دقائق</a></p><p style="font-size:14px">ما تقدر تلحق الدورة؟ <a href="/masar/">خطة مذاكرة مجانية 30 يوم</a>، أو <a href="{MWA2}">حصة خاصة بـ 100 ريال</a></p></div>
<div class="c"><h2>عن المدرب</h2><p>أ. ضياء رزق، خريج دار العلوم بخبرة تزيد على 20 عامًا، والمدرب اللفظي لدورة «سطور». <a href="/about/">اعرف أكثر</a></p></div></main>'''
open('dawra-lafzi/index.html', 'w', encoding='utf-8').write(page('دورة القدرات اللفظي في شهر – أ. ضياء رزق', LP,
    desc='دورة القدرات اللفظي أونلاين في شهر مع أ. ضياء رزق: 8 حصص مباشرة، 700 سؤال محلول، واجبات إلكترونية بتصحيح فوري، وحصة تجريبية مجانية. 200 ريال.'))
API = 'https://script.google.com/macros/s/AKfycbwifTUiV2dNagkG3do0M81uVUq5ICL04gnY59Vf8lePmbPH7yiT0wzLukbuF7pbyu6N_Q/exec'
TJS = "<script>(function(){var A='" + API + "',f=document.getElementById('tf'),m=document.getElementById('tm');if(!f)return;f.onsubmit=function(ev){ev.preventDefault();var n=f.tn.value.trim(),ph=f.tp.value.replace(/[^0-9+]/g,'');if(n.length<2||ph.length<9){m.textContent='اكتب اسمك ورقم واتساب صحيح';return}var cb='tcb'+Date.now(),s=document.createElement('script');window[cb]=function(d){if(d&&d.ok){f.style.display='none';m.textContent='تم تسجيلك ✓ بنرسل لك رابط الحصة على الواتساب قبل موعدها.'}else{m.textContent='صار خطأ، جرّب مرة ثانية أو سجّل على الواتساب.'}};s.onerror=function(){m.textContent='صار خطأ في الاتصال، سجّل على الواتساب.'};s.src=A+'?action=trial&callback='+cb+'&name='+encodeURIComponent(n)+'&phone='+encodeURIComponent(ph)+'&grade='+encodeURIComponent(f.tg.value);m.textContent='جاري التسجيل...';document.body.appendChild(s)}})()</script>"
h = open('dawra-lafzi/index.html', encoding='utf-8').read(); open('dawra-lafzi/index.html', 'w', encoding='utf-8').write(h.replace('</body>', TJS + '</body>', 1))
ip = 'dawra/idara/index.html'
if os.path.exists(ip):
    h = open(ip, encoding='utf-8').read(); open(ip, 'w', encoding='utf-8').write(h.replace('<div class="c"><h2>نتايج الطلاب</h2>', '<div class="c"><h2>المسجلين في الحصة التجريبية</h2><div id="tr" style="overflow:auto">جاري التحميل...</div></div><div class="c"><h2>نتايج الطلاب</h2>', 1))
    open('dawra/idara.js', 'a', encoding='utf-8').write("""
(function () {
  var D = window.DR, o = document.getElementById('tr'), k = D && D.ls('dr_admin');
  if (!o) return; if (!k) { o.textContent = 'اكتب مفتاح الإدارة تحت وهيظهروا.'; return; }
  D.call({ action: 'trials', key: k }, function (d) {
    if (!d.ok) { o.textContent = 'مفيش بيانات أو المفتاح غلط.'; return; }
    var h = '<p>عدد المسجلين: <b>' + d.rows.length + '</b></p><table style="border-collapse:collapse;font-size:14px;min-width:100%"><tr><td><b>الاسم</b></td><td><b>الواتساب</b></td><td><b>المرحلة</b></td></tr>';
    d.rows.forEach(function (r) { var w = String(r[2]).replace(/^0/, '966'); h += '<tr><td style="padding:6px;border-bottom:1px solid #eee">' + D.esc(r[1]) + '</td><td style="padding:6px;border-bottom:1px solid #eee"><a href="https://wa.me/' + D.esc(w) + '">' + D.esc(r[2]) + '</a></td><td style="padding:6px;border-bottom:1px solid #eee">' + D.esc(r[3]) + '</td></tr>'; });
    o.innerHTML = h + '</table>';
  });
})();
""")
FIX = {
    'mustawa/index.html': [('مستواك عالي، والدورة هتساعدك تثبّت الدرجة وتزوّد السرعة.', 'مستواك عالي، والدورة تساعدك تثبّت درجتك وتزيد سرعتك.'),
        ('عندك أساس كويس، ومحتاج تنظيم واستراتيجيات لكل نوع، ودي بالظبط الدورة.', 'عندك أساس جيد، وتحتاج تنظيم واستراتيجية لكل نوع، وهذا بالضبط اللي تقدمه الدورة.'),
        ('ابدأ بدري، والدورة هتمشي معاك نوع نوع من الصفر.', 'ابدأ بدري، والدورة تمشي معك نوع نوع من الصفر.'),
        ('شوف تفاصيل الدورة', 'تفاصيل الدورة'), ('كلم أ. ضياء على الواتساب', 'تواصل مع أ. ضياء على الواتساب')],
    'masar/index.html': [('إزاي تمشي على الخطة؟', 'كيف تمشي على الخطة؟'), ('واتفرّج على', 'وشاهد'), ('كل سؤال غلطت فيه', 'كل سؤال أخطأت فيه'),
        ('والتقدّم بيتحفظ على جهازك.', 'وتقدّمك ينحفظ على جهازك.'), ('عايز تمشي مع أ. ضياء بنفسه؟', 'تبغى تذاكر مع أ. ضياء مباشرة؟'),
        ('حصة خصوصي لوحدك', 'حصة خاصة لك وحدك'), ('التفاصيل والمقاعد', 'التفاصيل'), ('الأسئلة اللي غلطت فيها', 'الأسئلة اللي أخطأت فيها'),
        ('تاني وقارن درجتك', 'مرة ثانية وقارن درجتك')],
    'dawra/gate.js': [("'فاضل ' + miss.length + ' سؤال ما حلّيتهمش (عليهم إطار أحمر). لازم تحلّهم الأول وبعدين تضغط «تسليم».'", "'باقي ' + miss.length + ' سؤال ما جاوبت عليها (عليها إطار أحمر). جاوب عليها أولًا ثم اضغط «تسليم».'")],
    'mock.js': [('"فاضل "+u+" سؤال ما حلّيتهمش. لازم تحلّهم الأول قبل إنهاء الاختبار."', '"باقي "+u+" سؤال ما جاوبت عليها. جاوب عليها أولًا قبل إنهاء الاختبار."')],
    'index.html': [('app2.js?v=4', 'app2.js?v=8'), ('فرديًا أو في مجموعات صغيرة', 'فرديًا أو في مجموعات')],
    'app2.js': [('margin:16px 0 0;padding:18px', 'margin:16px 0 60px;padding:18px'), ('<div class="dz"><div class="dz-stats">', '<div class="dz"><a href="/dawra-lafzi/" style="display:block;margin:16px 0 60px;padding:18px 18px 16px;border-radius:18px;background:linear-gradient(135deg,#c9a227,#e8c55a);color:#13234a;text-decoration:none;box-shadow:0 8px 24px rgba(201,162,39,.35)"><span style="display:inline-block;background:#13234a;color:#fff;font-size:13px;font-weight:700;padding:3px 10px;border-radius:99px">جديد · تبدأ السبت 2 يناير</span><b style="display:block;font-size:26px;line-height:1.35;margin:8px 0 4px">دورة إتقان القدرات اللفظي في شهر</b><span style="display:block;font-size:15px">8 حصص مباشرة أونلاين مع أ. ضياء · 700 سؤال محلول · حصة تجريبية مجانية الثلاثاء 29 ديسمبر</span><span style="display:inline-block;margin-top:12px;background:#13234a;color:#fff;font-weight:700;padding:10px 18px;border-radius:12px">التفاصيل وسجّل في الحصة المجانية ←</span></a><div class="dz-stats">'), ('<h3>مجموعات صغيرة</h3><p>عدد محدود، تكلفة أقل، ومتابعة حقيقية لأخطاء كل طالب.', '<h3>دورة جماعية أونلاين</h3><p>8 حصص مباشرة بـ 200 ريال، وواجبات بتصحيح فوري ومتابعة لنتائج كل طالب.'), ('فرديًا أو في مجموعات صغيرة', 'فرديًا أو في مجموعات')],
}
for fp, pairs in FIX.items():
    if not os.path.exists(fp): continue
    t = open(fp, encoding='utf-8').read(); o = t
    for a, b in pairs: t = t.replace(a, b)
    if t != o: open(fp, 'w', encoding='utf-8').write(t)
exec(open('tools/fix_card.py', encoding='utf-8').read()); print('saudi fixes applied'); exec(open('tools/wait.py', encoding='utf-8').read())
