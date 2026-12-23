p = 'app2.js'; t = open(p, encoding='utf-8').read()
i = t.find('<a href="/dawra-lafzi/" style="display:block;margin:16px 0 60px')
if i >= 0:
    j = t.find('</a>', i) + 4; card = t[i:j]; t = t[:i] + '<!--c-->' + t[j:]
    card = card.replace('margin:16px 0 60px', 'margin:18px 0 0').replace('>جديد · تبدأ السبت 2 يناير<', '>دورة مدفوعة · تبدأ السبت 2 يناير<').replace('التفاصيل وسجّل في الحصة المجانية ←', 'الرسوم والتفاصيل · احجز الحصة التجريبية المجانية ←')
    t = t.replace('<b>مجانًا</b><span>بدون تسجيل أو اشتراك</span></div></div>', '<b>مجانًا</b><span>اختبارات سَهلة بدون تسجيل</span></div></div>' + card, 1)
    open(p, 'w', encoding='utf-8').write(t)
