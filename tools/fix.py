# Text fixes run at the end of build.py (data is not changed).
ix = re.sub(r"شرح (بال)?فيديو لـ\d+ قسمًا من \d+", lambda m: "شرح " + (m.group(1) or "") + "فيديو لكل قسم", ix)
_f = "araa/index.html"; _t = open(_f, encoding="utf-8").read()
open(_f, "w", encoding="utf-8").write(_t.replace("object-fit:cover;object-position:top", "object-fit:contain")); ix = ix if "msvalidate.01" in ix else ix.replace("<head>", "<head><meta name=\"msvalidate.01\" content=\"EA4842997E979B1F282F422205F20F2A\">", 1)
