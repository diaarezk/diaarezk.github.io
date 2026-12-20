# About page (/about/) - the official profile of the teacher. Runs inside build.py (uses page, urls, e, WA, B, json).
_n = len(S) if "S" in dir() else 252
_ld = {"@context": "https://schema.org", "@type": "ProfilePage", "url": B + "/about/",
       "name": "أ. ضياء رزق – مدرب القدرات اللفظي في مكة المكرمة",
       "mainEntity": {"@type": "Person", "@id": B + "/#person", "name": "ضياء رزق",
                      "alternateName": ["ضياء محمود رزق", "أ. ضياء رزق", "Diaa Rizk"],
                      "jobTitle": "مدرب قدرات لفظي", "image": B + "/teacher.jpg", "url": B + "/about/",
                      "telephone": "+966580533143",
                      "address": {"@type": "PostalAddress", "addressLocality": "مكة المكرمة", "addressCountry": "SA"},
                      "knowsAbout": ["اختبار القدرات العامة", "القدرات اللفظي", "التناظر اللفظي", "إكمال الجمل",
                                     "الخطأ السياقي", "استيعاب المقروء", "المفردة الشاذة"],
                      "sameAs": ["https://www.youtube.com/@ضياء-رزق", "https://github.com/diaarezk", "https://sa.linkedin.com/in/ضياء-رزق-2b5bab227", "https://www.modarby.com/ar/instructorprofile/7707b90c-1e14-48e5-a58a-7622330ae354", "https://www.tiktok.com/@diaa_rezk"], "alumniOf": {"@type": "CollegeOrUniversity", "name": "كلية دار العلوم – جامعة القاهرة"}}}
b = ('<script type="application/ld+json">' + json.dumps(_ld, ensure_ascii=False) + '</script>'
     '<div class="ab"><img src="/teacher.jpg" alt="أ. ضياء رزق مدرب القدرات اللفظي" width="140" height="140">'
     '<div><h1>أ. ضياء رزق – مدرب القدرات اللفظي</h1>'
     '<p class="in">الأستاذ ضياء محمود رزق، مدرب متخصص في القسم اللفظي من اختبار القدرات العامة (قياس – هيئة تقويم التعليم والتدريب). '
     'مقره مكة المكرمة، ويدرّس حضوريًا في مكة وأونلاين لطلاب جميع مدن المملكة.</p></div></div>'
     '<h2 class="hd">التخصص</h2><p>القدرات اللفظي فقط: التناظر اللفظي، إكمال الجمل، الخطأ السياقي، المفردة الشاذة، واستيعاب المقروء – '
     'تأسيس من الصفر وتدريب مكثف على أحدث أسئلة الاختبار المحوسب.</p>'
     '<h2 class="hd">الخدمات</h2><ul><li>حصص خصوصية حضورية في مكة المكرمة.</li><li>حصص ومجموعات أونلاين لكل مدن المملكة.</li>'
     '<li>منصة «سَهلة» المجانية: ' + str(_n) + ' قسمًا تدريبيًا محلولًا مع شرح فيديو لكل قسم، واختبارات محاكية للاختبار الحقيقي.</li></ul>'
     '<h2 class="hd">الخبرة</h2><p>خريج كلية دار العلوم – جامعة القاهرة، بخبرة تزيد على 20 عامًا في تدريس اللغة العربية بدأها في الأزهر الشريف. المدرب اللفظي لدورة «سطور»، ودرّب القدرات اللفظي عبر منصات مدربي وفهيم وأستاذ ومسافة.</p><h2 class="hd">النتائج</h2><p>طلاب حصلوا على 100 من 100 في القدرات اللفظي – <a href="/araa/">شاهد النتائج وآراء الطلاب</a>.</p>'
     '<h2 class="hd">روابط رسمية</h2><ul><li>الموقع الرسمي ومنصة سَهلة: <a href="/">diaarezk.github.io</a></li>'
     '<li>قناة يوتيوب: <a href="https://www.youtube.com/@ضياء-رزق" rel="me">ضياء رزق</a></li><li>لينكدإن: <a href="https://sa.linkedin.com/in/ضياء-رزق-2b5bab227" rel="me">ضياء رزق – مدرب قدرات لفظي</a></li><li>منصة مدربي: <a href="https://www.modarby.com/ar/instructorprofile/7707b90c-1e14-48e5-a58a-7622330ae354" rel="me">ملف أ. ضياء رزق</a></li><li>تيك توك: <a href="https://www.tiktok.com/@diaa_rezk" rel="me">@diaa_rezk</a></li>'
     '<li>واتساب للحجز: <a href="' + e(WA) + '">0580533143</a></li></ul>'
     '<style>.ab{display:flex;gap:18px;align-items:center;flex-wrap:wrap}.ab img{border-radius:50%;object-fit:cover;border:4px solid #c9a227}'
     '.ab h1{margin:0 0 6px}main ul{line-height:2}</style>')
page("/about/", "أ. ضياء رزق – مدرب القدرات اللفظي في مكة المكرمة وأونلاين",
     "الملف التعريفي الرسمي للأستاذ ضياء رزق، مدرب القدرات اللفظي في مكة المكرمة وأونلاين لكل المملكة: التخصص، الخدمات، النتائج وروابط التواصل.",
     [("الرئيسية", "/"), ("عن أ. ضياء رزق", "/about/")], b)
urls.append("/about/")
