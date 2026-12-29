# Sahla: detect unflagged context-error questions, flag them and mark their words red.
import json as _cj, re as _cr
_SD = _cj.load(open('questions.json', encoding='utf-8')); _sl = [_sq.__setitem__('stem', _X['!stem:' + _sk + '-' + str(_sq['no'])]) for _sk, _sqs in _SD['sections'].items() for _sq in _sqs if _X.get('!stem:' + _sk + '-' + str(_sq['no'])) not in (None, _sq['stem'])]; _sl and open('questions.json', 'w', encoding='utf-8').write(_cj.dumps(_SD, ensure_ascii=False, separators=(',', ':')))
_VV = _cj.load(open('videos.json', encoding='utf-8')); _vl = [_VV.__setitem__(str(_s), {'driveFileId': _i, 'viewUrl': 'https://drive.google.com/file/d/' + _i + '/view', 'videoCoversSections': [_a, _b], 'startMinute': None}) for _a, _b, _i in ((231, 240, '1IUs2wlHoh3d81wfvPXPt4roCw97Ee7cV'), (241, 252, '1r63LHibq_UGQ_kOtQr9iZeFzX3eK2WMp')) for _s in range(_a, _b + 1) if str(_s) not in _VV]; _vl and open('videos.json', 'w', encoding='utf-8').write(_cj.dumps(dict(sorted(_VV.items(), key=lambda k: int(k[0]))), ensure_ascii=False, indent=1))
def _cn(s):
    s = _cr.sub(r'\(.*?\)', ' ', s)
    s = _cr.sub(r'\b(الأولى|الاولى|الثانية|الثانيه)\b', ' ', s)
    s = s.replace('ـ', '')
    for a, b in (('أ', 'ا'), ('إ', 'ا'), ('آ', 'ا'), ('ى', 'ي'), ('ة', 'ه'), ('ؤ', 'و'), ('ئ', 'ي')):
        s = s.replace(a, b)
    return _cr.sub(r'[^\w\s]', '', s).strip()
def _cw(w):
    w = _cn(w)
    return [w] + [w[len(p):] for p in ('وال', 'بال', 'فال', 'كال', 'لل', 'ال', 'و', 'ب', 'ف', 'ل') if w.startswith(p) and len(w) - len(p) > 1]
_CD = _cj.load(open('questions.json', encoding='utf-8')); _cc = 0
for _cqs in _CD['sections'].values():
    for _cq in _cqs:
        _st = _cq['stem']
        if _cq.get('passage') is not None or len(_cq['options']) != 4 or (':' in _st and len(_st) < 40) or '..' in _st or '…' in _st:
            continue
        _st = ' '.join(_st.split()); _tk = _st.split(' '); _tn = [_cw(x) for x in _tk]; _hit = []
        for _o in _cq['options']:
            _ow = _cn(_o).split()
            if not _ow: continue
            _ow = _cw(_ow[0])
            _ix = [i for i, t in enumerate(_tn) if t[0] and set(t) & set(_ow)]
            if _ix: _hit.append(_ix[0] if 'الثاني' not in _o else _ix[-1])
        if len(_hit) < 3: continue
        _u = sorted(set(_hit))
        if not _cq.get('contextError') or not _cq.get('underlinedTokens'):
            _cq['stem'] = _st; _cq['contextError'] = True; _cq['underlinedTokens'] = _u; _cc += 1
if _cc: open('questions.json', 'w', encoding='utf-8').write(_cj.dumps(_CD, ensure_ascii=False, separators=(',', ':')))
print('ctxfix:', _cc)
