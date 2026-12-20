# Testimonials & results page (/araa/). Runs inside build.py (uses page, urls, e, WA, B).
import base64 as _b64, subprocess as _sp, urllib.request as _ur
os.makedirs("img", exist_ok=True); [open("img/" + _n + ".jpg", "wb").write(_b64.b64decode(open("tools/" + _n + ".b64").read().strip())) for _n in ("r1", "r2") if os.path.exists("tools/" + _n + ".b64")]
if os.path.exists("tools/r2.b64"):
    open("img/r2.jpg", "wb").write(_b64.b64decode(open("tools/r2.b64").read().strip()))
if not os.path.exists("img/r1.jpg"):
    try:
        _sp.run(["python3", "-m", "pip", "install", "-q", "--break-system-packages", "pillow"], check=True)
        from PIL import Image as _I, ImageDraw as _D
        _ur.urlretrieve("https://drive.usercontent.google.com/download?id=1el1lVOkbL1kaCVmaV2ROlgQt0wUKp_Lb&export=download", "/tmp/r1src.jpg")
        _im = _I.open("/tmp/r1src.jpg").convert("RGB").crop((170, 60, 1175, 700))
        _D.Draw(_im).rectangle((470, 150, 1000, 410), fill=(22, 26, 32))
        _im.resize((640, 408)).save("img/r1.jpg", quality=60, optimize=True)
    except Exception as _x:
        print("r1 skipped:", _x)

RES = [
    ("img/r1.jpg", "قدرات علمي – محوسب", "لفظي 100 • كمي 100 • الكلية 100"),
    ("img/r2.jpg", "قدرات – محوسب", "لفظي 100 • كمي 100 • الكلية 100"),
]
QQ = [
    ("قدرات لفظي", "أنت أفضل معلم لفظي عملت معه.", "عبدالله ع."),
    ("قدرات لفظي", "ما شاء الله تبارك الله، شفت جزءًا من الحصة الأولى، تبارك الله مميز في دقة الشرح.", "والد الطالب علي"),
    ("طالب سابق", "الحمد لله يا مستر… بذرتك وتربيتك طرحت مهندس ❤️", "الطالب عبدالرحمن ع."),
    ("اللغة العربية", "والله يا مستر ضياء حضرتك إضافة كبيرة وقيمة غالية لابني ولي شخصيًا… معاه بقالي خمس سنين ما بيتقدمش خطوة، والسنة دي الفرق واضح جدًا جدًا.", "والدة الطالب يوسف"),
    ("اللغة العربية", "ويبقى الأثر… نعم معلمنا الفاضل يبقى ويدوم، ونسير في دروب الحياة بنصيحة معلم مخلص يكون لنا قدوة ومثلًا يُحتذى به.", "والدة الطالب إياد"),
    ("اللغة العربية", "حضرتك تستحق كل التقدير، ومعاذ فعلًا بيحب اللغة العربية جدًا، وبيحس بفرق كبير بينه وبين الأولاد في العائلة في مستوى اللغة العربية.", "ولي أمر الطالب معاذ"),
    ("اللغة العربية", "والله يا مستر لا كلام يوفيك حقك… وكل حرف بيتعلموه من حضرتك في ميزان حسناتك يا رب العالمين.", "والدة الطالب عبدالرحمن"),
]
b = '<h1>آراء الطلاب وأولياء الأمور ونتائجهم</h1><p class="in">نتائج حقيقية لطلاب درّبهم أ. ضياء رزق، ورسائل وصلته من الطلاب وأولياء الأمور (أُخفيت البيانات الشخصية).</p>'
b += '<h2 class="hd">نتائج في اختبار القدرات</h2><div class="rs">'
for src, t, s in RES:
    if os.path.exists(src):
        b += '<figure class="rf"><img src="/' + src + '" alt="نتيجة طالب في اختبار القدرات ' + e(s) + '" loading="lazy"><figcaption><b>' + e(t) + "</b>" + e(s) + "</figcaption></figure>"
b += '<figure class="rf tx"><div class="big">98</div><figcaption><b>قدرات علمي – 2024</b>لفظي 95.6 • كمي 100 • الكلية 98</figcaption></figure></div>'
b += '<h2 class="hd">قالوا عن أ. ضياء</h2><div class="qs">'
for tag, q, who in QQ:
    b += '<blockquote class="qt"><span class="tg">' + e(tag) + "</span><p>" + e(q) + "</p><cite>— " + e(who) + "</cite></blockquote>"
b += "</div>"
b += '<div class="acts" style="margin-top:20px"><a class="bt" href="/#mock">جرّب الاختبار المحاكي مجانًا</a><a class="bt wa" href="' + e(WA) + '" target="_blank" rel="noopener">احجز حصتك الأولى</a></div>'
b += """<style>.hd{font-size:21px;color:var(--nv);margin:22px 0 10px}.rs{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(240px,1fr))}
.rf{margin:0;background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 2px 12px #14213d14;display:flex;flex-direction:column}.rf img{width:100%;display:block;background:#0f1624;max-height:330px;object-fit:cover;object-position:top}
.rf figcaption{padding:10px 14px;font-size:14px;color:#5b6475}.rf figcaption b{display:block;color:var(--nv);font-size:15px}
.rf.tx{justify-content:center}.rf .big{font:900 64px Cairo,sans-serif;color:var(--tl);text-align:center;padding:20px 0 0}
.qs{display:grid;gap:12px}@media(min-width:760px){.qs{grid-template-columns:1fr 1fr}}
.qt{margin:0;background:#fff;border-radius:16px;padding:16px 18px;border-inline-start:5px solid var(--gd);box-shadow:0 2px 10px #14213d0d}
.qt p{margin:6px 0;font-size:16px;line-height:1.95}.qt cite{font-style:normal;color:var(--tl);font-weight:800;font-size:14px}
.tg{display:inline-block;background:#0f766e14;color:var(--tl);border-radius:999px;padding:1px 10px;font-size:12px;font-weight:800}</style>"""
page("/araa/", "آراء الطلاب ونتائجهم – أ. ضياء رزق مدرب القدرات اللفظي",
     "نتائج حقيقية لطلاب أ. ضياء رزق في اختبار القدرات (100 من 100 في اللفظي)، وآراء الطلاب وأولياء الأمور.",
     [("الرئيسية", "/"), ("آراء الطلاب", "/araa/")], b)
urls.append("/araa/")
