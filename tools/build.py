# Builds static, Google-readable pages for every section and passage.
import json, os, re, html, datetime, urllib.parse; exec(open("tools/sharh.py", encoding="utf-8").read())
B = "https://diaarezk.github.io"
WA = "https://wa.me/966580533143?text=" + urllib.parse.quote("السلام عليكم أستاذ ضياء، أرغب في معرفة تفاصيل حصص القدرات اللفظي.")
D = json.load(open("questions.json", encoding="utf-8"))
S, P = D["sections"], D["passages"]
V = json.load(open("videos.json", encoding="utf-8"))
NS = sorted(S, key=int)
L = "أبجد"
TN = {"anal": "التناظر اللفظي", "comp": "إكمال الجمل", "ctx": "الخطأ السياقي", "read": "استيعاب المقروء"}
TODAY = datetime.date.today().isoformat()
e = lambda s: html.escape(str(s), quote=True)

def typ(q):
    if q.get("passage") is not None: return "read"
    if q.get("contextError"): return "ctx"
    st = q["stem"]
    if ":" in st and len(st) < 40: return "anal"
    if ".." in st or "…" in st: return "comp"
    return "ctx"

def slug(t):
    t = re.sub(r"[ً-ْـ]", "", t)
    t = re.sub(r"[^\w\u0600-ۿ]+", "-", t).strip("-")
    return t or "qitaa"

# passages grouped by title
PT = {}
for k, p in P.items():
    PT.setdefault(slug(p["title"]), {"title": p["title"], "ids": []})["ids"].append(k)
PID = {}
for sl, g in PT.items():
    for k in g["ids"]: PID[k] = sl

def stem_html(q):
    st = q["stem"]
    u = q.get("underlinedTokens")
    if u:
        w = st.split(" ")
        st = " ".join('<u style="color:#dc2626;font-weight:800">' + e(x) + "</u>" if i in u else e(x) for i, x in enumerate(w))
        return st
    return e(st)

def qhtml(q, n):
    o = "".join("<li>" + L[i] + ") " + e(x) + "</li>" for i, x in enumerate(q["options"]))
    a = q.get("answer")
    ans = L[a] + ") " + e(q["options"][a]) if isinstance(a, int) and 0 <= a < len(q["options"]) else ""
    nt = '<p class="nt">' + e(q["note"]) + "</p>" if q.get("note") else ""
    lab = '<span class="ty">' + TN[typ(q)] + "</span>"
    return ('<article class="q" id="q' + str(q["no"]) + '"><h3>سؤال ' + str(q["no"]) + " " + lab + '</h3><p class="st">' + stem_html(q) +
            '</p><ol class="op">' + o + '</ol><details><summary>إظهار الإجابة</summary><p class="an">الإجابة الصحيحة: <b>' + ans + "</b></p>" + nt + ex_html(q) +
            '<a class="lk" href="/#s' + n + "-" + str(q["no"]) + '">حلّه تفاعليًا ←</a></details></article>')

def page(path, title, desc, crumbs, body):
    url = B + urllib.parse.quote(path)
    bl = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": c[0], "item": B + urllib.parse.quote(c[1])} for i, c in enumerate(crumbs)]}
    cr = " › ".join('<a href="' + c[1] + '">' + e(c[0]) + "</a>" for c in crumbs[:-1]) + " › <span>" + e(crumbs[-1][0]) + "</span>"
    h = ('<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
         "<title>" + e(title) + '</title><meta name="description" content="' + e(desc) + '"><link rel="canonical" href="' + e(url) + '">'
         '<meta property="og:type" content="article"><meta property="og:locale" content="ar_SA"><meta property="og:title" content="' + e(title) +
         '"><meta property="og:description" content="' + e(desc) + '"><meta property="og:url" content="' + e(url) + '"><meta property="og:image" content="' + B +
         '/teacher.jpg"><meta name="theme-color" content="#14213d"><link rel="icon" href="/icon.svg" type="image/svg+xml">'
         '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@600;700;800;900&display=swap" rel="stylesheet"><link rel="stylesheet" href="/pages.css?v=1">'
         '<script type="application/ld+json">' + json.dumps(bl, ensure_ascii=False) + "</script></head><body>"
         '<nav class="nv"><div class="w"><a class="br" href="/"><span class="lg">ض</span>ضياء رزق</a><a href="/qism/">الأقسام</a><a href="/qitaa/">القطع</a>'
         '<a class="bt" href="/#tests">اختبر نفسك</a></div></nav><main class="w"><p class="cr">' + cr + "</p>" + body + "</main>"
         '<section class="cta w"><h2>تحتاج تدريبًا يرفع درجتك في اللفظي؟</h2><p>حصص خاصة ومجموعات مع أ. ضياء رزق – حضوري في مكة المكرمة وأونلاين لكل المملكة.</p>'
         '<a class="bt wa" href="' + e(WA) + '" target="_blank" rel="noopener">احجز عبر واتساب</a></section>'
         '<footer class="ft"><div class="w">أ. ضياء رزق — مدرب القدرات اللفظي • مكة المكرمة • واتساب <a href="' + e(WA) +
         '">0580533143</a><br><a href="/">سَهلة: اختبارات القدرات اللفظي المجانية</a> • <a href="/about/">عن أ. ضياء رزق</a></div></footer>'
         '<a class="fl" href="' + e(WA) + '" target="_blank" rel="noopener" aria-label="واتساب">✆</a></body></html>')
    d = path.strip("/")
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(h)

urls = ["/", "/qism/", "/qitaa/"]

# section pages
for idx, n in enumerate(NS):
    qs = S[n]
    tps = []
    for q in qs:
        t = TN[typ(q)]
        if t not in tps: tps.append(t)
    pts = []
    for q in qs:
        k = q.get("passage")
        if k is not None and k in P and P[k]["title"] not in pts: pts.append(P[k]["title"])
    title = "القسم " + n + " – أسئلة قدرات لفظي محلولة | أ. ضياء رزق"
    desc = ("القسم " + n + " من اختبارات القدرات اللفظي: " + str(len(qs)) + " سؤالًا في " + "، ".join(tps) +
            (" وقطع: " + "، ".join(pts[:3]) if pts else "") + " – مع الإجابات والحل التفاعلي.")
    b = "<h1>القسم " + n + ' – أسئلة القدرات اللفظي مع الإجابات</h1><p class="in">' + str(len(qs)) + " سؤالًا في: " + "، ".join(tps) + ".</p>"
    b += '<div class="acts"><a class="bt" href="/#s' + n + '">حلّ القسم تفاعليًا مع التصحيح الفوري</a>'
    v = V.get(n)
    if v and v.get("viewUrl"): b += '<a class="bt ol" href="' + e(v["viewUrl"]) + '" target="_blank" rel="noopener">▶ شرح فيديو للقسم</a>'
    b += "</div>"
    last = None
    for q in qs:
        k = q.get("passage")
        if k is not None and k != last and k in P:
            b += '<section class="ps"><h2>قطعة: <a href="/qitaa/' + urllib.parse.quote(PID[k]) + '/">' + e(P[k]["title"]) + '</a></h2><p class="pb">' + e(P[k]["body"]) + "</p></section>"
        last = k
        b += qhtml(q, n)
    pv = '<a href="/qism/' + NS[idx - 1] + '/">→ القسم ' + NS[idx - 1] + "</a>" if idx > 0 else "<span></span>"
    nx = '<a href="/qism/' + NS[idx + 1] + '/">القسم ' + NS[idx + 1] + " ←</a>" if idx + 1 < len(NS) else "<span></span>"
    b += '<div class="pg">' + pv + '<a href="/qism/">كل الأقسام</a>' + nx + "</div>"
    page("/qism/" + n + "/", title, desc, [("الرئيسية", "/"), ("الأقسام", "/qism/"), ("القسم " + n, "/qism/" + n + "/")], b)
    urls.append("/qism/" + n + "/")

# passage pages
where = {}
for n in NS:
    for q in S[n]:
        k = q.get("passage")
        if k is not None: where.setdefault(k, []).append((n, q))
for sl, g in sorted(PT.items(), key=lambda x: x[0]):
    t = g["title"]
    title = "قطعة " + t + " – استيعاب المقروء قدرات لفظي مع الحل | ضياء رزق"
    cnt = sum(len(where.get(k, [])) for k in g["ids"])
    desc = "قطعة «" + t + "» من أسئلة استيعاب المقروء في اختبار القدرات اللفظي: النص كاملًا و" + str(cnt) + " سؤالًا مع الإجابات – أ. ضياء رزق."
    b = "<h1>قطعة " + e(t) + ' – أسئلة استيعاب المقروء مع الإجابات</h1>'
    for j, k in enumerate(g["ids"]):
        b += '<section class="ps">' + ("<h2>الصيغة " + str(j + 1) + "</h2>" if len(g["ids"]) > 1 else "") + '<p class="pb">' + e(P[k]["body"]) + "</p></section>"
        secs = []
        for n, q in where.get(k, []):
            b += qhtml(q, n)
            if n not in secs: secs.append(n)
        if secs: b += '<p class="in">وردت في: ' + "، ".join('<a href="/qism/' + n + '/">القسم ' + n + "</a>" for n in secs) + "</p>"
    page("/qitaa/" + sl + "/", title, desc, [("الرئيسية", "/"), ("القطع", "/qitaa/"), ("قطعة " + t, "/qitaa/" + sl + "/")], b)
    urls.append("/qitaa/" + urllib.parse.quote(sl) + "/")

# hubs
b = '<h1>كل أقسام القدرات اللفظي (' + str(len(NS)) + ' قسمًا)</h1><p class="in">اختر القسم لتشاهد أسئلته مع الإجابات، أو حلّه تفاعليًا.</p><div class="gr">'
b += "".join('<a class="cd" href="/qism/' + n + '/"><b>القسم ' + n + "</b><span>" + str(len(S[n])) + " سؤالًا</span></a>" for n in NS) + "</div>"
page("/qism/", "كل أقسام القدرات اللفظي مع الإجابات (" + str(len(NS)) + " قسمًا) | أ. ضياء رزق",
     "تدرّب على " + str(len(NS)) + " قسمًا من أسئلة القدرات اللفظي: تناظر لفظي، إكمال جمل، خطأ سياقي، استيعاب مقروء – مع الإجابات وشرح فيديو.",
     [("الرئيسية", "/"), ("الأقسام", "/qism/")], b)
b = '<h1>قطع استيعاب المقروء – القدرات اللفظي (' + str(len(PT)) + ' قطعة)</h1><p class="in">ابحث عن اسم القطعة بسرعة:</p><input id="f" class="sr" placeholder="اكتب اسم القطعة… مثال: الهمم" oninput="var v=this.value.trim();document.querySelectorAll(\'.cd\').forEach(function(a){a.style.display=a.textContent.indexOf(v)<0?\'none\':\'\'})"><div class="gr">'
b += "".join('<a class="cd" href="/qitaa/' + urllib.parse.quote(sl) + '/"><b>' + e(g["title"]) + "</b></a>" for sl, g in sorted(PT.items(), key=lambda x: x[0])) + "</div>"
page("/qitaa/", "قطع استيعاب المقروء قدرات لفظي مع الحل (" + str(len(PT)) + " قطعة) | ضياء رزق",
     "جميع قطع استيعاب المقروء في اختبار القدرات اللفظي مرتبة بالاسم، مع النص والأسئلة والإجابات – أ. ضياء رزق.",
     [("الرئيسية", "/"), ("القطع", "/qitaa/")], b)

open("pages.css", "w", encoding="utf-8").write(""":root{--nv:#14213d;--tl:#0f766e;--gd:#c9952b;--sd:#f7f3ea}
*{box-sizing:border-box}body{margin:0;background:var(--sd);color:#14213d;font:600 16px/1.95 Cairo,Tahoma,sans-serif}
a{color:var(--tl)}.w{max-width:860px;margin:0 auto;padding:0 16px}
.nv{background:var(--nv);position:sticky;top:0;z-index:5}.nv .w{display:flex;align-items:center;gap:14px;height:58px}
.nv a{color:#d7dce6;text-decoration:none;font-weight:700;font-size:14px}.nv .br{color:#fff;font-weight:900;font-size:17px;flex:1;display:flex;align-items:center;gap:8px}
.lg{width:34px;height:34px;border-radius:10px;background:var(--gd);color:var(--nv);display:inline-flex;align-items:center;justify-content:center;font-weight:900}
.bt{display:inline-block;background:var(--gd);color:var(--nv)!important;border-radius:12px;padding:9px 18px;font-weight:800;text-decoration:none}
.bt.ol{background:#fff;border:2px solid var(--tl);color:var(--tl)!important}.bt.wa{background:#25d366;color:#08311a!important}
.nv .bt{padding:6px 14px}
.cr{font-size:13px;color:#5b6475;margin:14px 0 0}.cr a{text-decoration:none}
h1{font-size:26px;line-height:1.5;color:var(--nv);margin:10px 0 4px}.in{color:#5b6475;margin:0 0 12px}
.acts{display:flex;gap:10px;flex-wrap:wrap;margin:8px 0 18px}
.ps{background:#fff;border-inline-start:5px solid var(--gd);border-radius:16px;padding:14px 18px;margin:18px 0}
.ps h2{font-size:19px;margin:0 0 6px}.pb{white-space:pre-line;margin:0;font-weight:600}
.q{background:#fff;border-radius:16px;padding:14px 18px;margin:14px 0;box-shadow:0 2px 10px #14213d0d}
.q h3{font-size:15px;color:var(--tl);margin:0}.ty{background:#0f766e14;border-radius:999px;padding:1px 10px;font-size:12px;margin-inline-start:6px}
.st{font-size:18px;font-weight:800;margin:4px 0}.op{margin:0;padding-inline-start:22px;list-style:none}.op li{padding:2px 0}
details{margin-top:6px;background:#fbf9f4;border-radius:12px;padding:6px 12px}summary{cursor:pointer;color:var(--tl);font-weight:800}
.an{margin:4px 0}.nt{margin:0;color:#5b6475;font-size:14px}.lk{font-size:14px;font-weight:800}
.pg{display:flex;justify-content:space-between;gap:8px;margin:22px 0;font-weight:800}
.gr{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;margin:12px 0 20px}
.cd{background:#fff;border-radius:14px;padding:12px;text-decoration:none;border-inline-start:4px solid var(--tl);display:flex;flex-direction:column}
.cd b{color:var(--nv)}.cd span{font-size:13px;color:#5b6475}
.sr{width:100%;border:2px solid #e6dfcf;border-radius:12px;padding:10px 14px;font:700 16px Cairo,sans-serif}
.cta{background:linear-gradient(135deg,var(--tl),var(--nv));color:#fff;border-radius:22px;padding:24px;text-align:center;margin:30px auto}
.cta h2{margin:0 0 4px}.cta p{color:#e2e8f0;margin:0 0 12px}
.ft{background:var(--nv);color:#c8cfdb;text-align:center;padding:22px 0;font-size:14px}.ft a{color:var(--gd)}
.fl{position:fixed;bottom:16px;left:16px;width:54px;height:54px;border-radius:50%;background:#25d366;color:#fff;display:flex;align-items:center;justify-content:center;font-size:26px;text-decoration:none;box-shadow:0 6px 20px #0004}
""")

exec(open("tools/reviews.py", encoding="utf-8").read())  # sitemap below
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
sm += "".join("<url><loc>" + B + u + "</loc><lastmod>" + TODAY + "</lastmod></url>\n" for u in urls) + "</urlset>\n"
open("sitemap.xml", "w", encoding="utf-8").write(sm)

# clean index.html: drop the old duplicate canonical + old JSON-LD, add og:image
ix = open("index.html", encoding="utf-8").read()
c = re.findall(r'<link rel="canonical"[^>]*>', ix)
if len(c) > 1: ix = ix.replace(c[0], "", 1)
ix = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "Person".*?</script>', "", ix, flags=re.S)
if 'og:image' not in ix: ix = ix.replace("</head>", '<meta property="og:image" content="' + B + '/teacher.jpg"></head>', 1)
ix = re.sub(r"app2\.js\?v=\d+", "app2.js?v=4", ix); exec(open("tools/fix.py", encoding="utf-8").read())
open("index.html", "w", encoding="utf-8").write(ix)
print("pages:", len(urls)); exec(open("tools/dawra.py", encoding="utf-8").read())
