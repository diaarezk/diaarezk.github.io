# Text fixes run at the end of build.py (data is not changed).
_np = len(P); _nt = len(PT)
ix = re.sub(r"شرح (بال)?فيديو لـ\d+ قسمًا من \d+", lambda m: "شرح " + (m.group(1) or "") + "فيديو لكل قسم", ix)
_f = "qitaa/index.html"; _t = open(_f, encoding="utf-8").read()
_t = _t.replace("(" + str(_nt) + " قطعة)</h1>", "(" + str(_nt) + " قطعة بعنوان مختلف)</h1><p class=\"in\">هنا تظهر كل قطعة مرة واحدة حسب عنوانها. أما داخل الأقسام فيوجد " + str(_np) + " نص قطعة، لأن بعض العناوين تتكرر في أكثر من قسم أو تأتي بأكثر من صيغة، وتُعرض الصيغ معًا في صفحة القطعة.</p>", 1)
_t = _t.replace("(" + str(_nt) + " قطعة)", "(" + str(_nt) + " قطعة بعنوان مختلف)")
open(_f, "w", encoding="utf-8").write(_t)
