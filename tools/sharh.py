# Sahla: explanations + red context-error words + new videos. Safe to run every build.
import json as _j, os as _o
def _rd(p): return open(p, encoding='utf-8').read()
def _wr(p, t): open(p, 'w', encoding='utf-8').write(t)
def _rep(p, pairs):
    t = _rd(p); o = t
    for a, b, mark in pairs:
        if mark not in t: t = t.replace(a, b)
    if t != o: _wr(p, t)
# 1) merge explanations.json into questions.json as "ex"
_X = _j.load(open('explanations.json', encoding='utf-8')) if _o.path.exists('explanations.json') else {}; [_X.update(_j.load(open('ex/' + _f, encoding='utf-8'))) for _f in sorted(_o.listdir('ex')) if _f.endswith('.json')] if _o.path.isdir('ex') else None; _X = {_k: _v.replace('مقلوب', 'معكوس') if type(_v) == str else _v for _k, _v in _X.items()}
_D = _j.load(open('questions.json', encoding='utf-8')); _ch = False; _ps = [_k for _k, _a2, _b2 in _X.get('!psg', []) if _a2 in _D['passages'][_k]['body'] and not _D['passages'][_k].__setitem__('body', _D['passages'][_k]['body'].replace(_a2, _b2))]; _ch = bool(_ps)
for _n, _qs in _D['sections'].items():
    for _q in _qs:
        _v = _X.get(_n + '-' + str(_q['no'])); _a = _X.get('!ans:' + _n + '-' + str(_q['no'])); _ch = _ch or (_a is not None and _q.get('answer') != _a); _q['answer'] = _a if _a is not None else _q['answer']; _p = _X.get('!opt:' + _n + '-' + str(_q['no'])); _ch = _ch or (_p is not None and _q.get('options') != _p); _q['options'] = _p if _p is not None else _q['options']
        if _q.get('ex') != _v: _ch = True; (_q.__setitem__('ex', _v) if _v else _q.pop('ex', None))
if _ch: _wr('questions.json', _j.dumps(_D, ensure_ascii=False, separators=(',', ':')))
exec(open('tools/ctxfix.py', encoding='utf-8').read())
# 2) new explanation videos (sections 201-230)
_V = _j.load(open('videos.json', encoding='utf-8')); _vc = False
for _a, _id in ((201, '1JZyJrAZOHHEN7CEduXEv3qeUUoq7Z6-b'), (211, '1Z6I-HVmIHtCjhWUPvpVUPS_0X_YaFL4-'), (221, '1_vylpvlVoASVo33ZvrJ0PheqnEq-rPrR')):
    for _s in range(_a, _a + 10):
        if str(_s) not in _V:
            _V[str(_s)] = {'driveFileId': _id, 'viewUrl': 'https://drive.google.com/file/d/' + _id + '/view', 'videoCoversSections': [_a, _a + 9], 'startMinute': None}; _vc = True
if _vc: _wr('videos.json', _j.dumps(dict(sorted(_V.items(), key=lambda k: int(k[0]))), ensure_ascii=False, indent=1))
# 3) interactive site (index.html; mock.js uses the same global stem/XB)
_XB = '<script>function XB(q){return q&&q.ex?\'<div class="sh-ex"><b>الشرح:</b><br>\'+String(q.ex).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",\'"\':"&quot;"}[c]}).replace(/\\n/g,"<br>")+\'</div>\':""}</script>'
_CSS = '.sh-ex{font:500 14.5px/1.9 Cairo,Tahoma,sans-serif;margin-top:8px;border-radius:12px;padding:10px 12px;background:#f4f6fb;color:#14213d;border:1px solid #dfe4ee;text-align:right}'
_rep('index.html', [
    ('</head>', _XB + '<style>' + _CSS + '</style></head>', 'function XB('),
    ("(q.note?' — '+esc(q.note):'')+'</div>'", "(q.note?' — '+esc(q.note):'')+'</div>'+XB(q)", "'</div>'+XB(q)"),
    ('color:#d97706;font-weight:700}', 'color:#dc2626;font-weight:800}', 'color:#dc2626;font-weight:800}'),
])
_rep('mock.js', [('(q.note?"<br>"+esc(q.note):"")', '(q.note?"<br>"+esc(q.note):"")+(window.XB?XB(q):"")', 'window.XB?XB(q)')])
# 4) static section pages
def ex_html(q):
    return '<p class="ex" style="margin:8px 0 0;background:#f4f6fb;border-radius:10px;padding:8px 12px;font-size:15px;line-height:1.9"><b>الشرح:</b><br>' + html.escape(q['ex']).replace('\n', '<br>') + '</p>' if q.get('ex') else ''
# 5) course / level tests (dawra.py, portal.py)
_R0 = "{'t': x['stem'], 'o': x['options'], 'a': x['answer']}"
_R1 = "{'t': x['stem'], 'o': x['options'], 'a': x['answer'], 'x': x.get('ex', ''), 'u': x.get('underlinedTokens') if x.get('contextError') else []}"
_T = [
    ("${{e(q.t)}}</h3>", "${{q.u&&q.u.length?q.t.split(' ').map((w,k)=>q.u.includes(k)?`<u style=\"color:#dc2626;font-weight:800\">${{e(w)}}</u>`:e(w)).join(' '):e(q.t)}}</h3>", "q.u&&q.u.length"),
    (".join('')}}</div>`).join('');", ".join('')}}<div id=\"x${{i}}\" hidden style=\"background:#f3f5fa;border-radius:8px;padding:8px 12px;margin-top:8px;font-size:15px\">${{q.x?'<b>الشرح:</b><br>'+e(q.x).replace(/\\\\n/g,'<br>'):''}}</div></div>`).join('');", 'id=\"x${{i}}\"'),
    ("document.getElementById(`l${{i}}_${{q.a}}`).classList.add('ok');", "document.getElementById(`l${{i}}_${{q.a}}`).classList.add('ok');if(q.x)document.getElementById('x'+i).hidden=false;", "getElementById('x'+i)"),
]
_rep('tools/dawra.py', [(_R0, _R1, "'x': x.get('ex'")] + _T)
_rep('tools/portal.py', [(_R0, _R1, "'x': x.get('ex'")])
print('sharh applied:', len(_X), 'explanations')
