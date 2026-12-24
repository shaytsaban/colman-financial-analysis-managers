# Meeting 8 (24.12.2026): five big Excel questions around everything taught in meetings 1 to 7 (Shay, 21.12.2026).
# The numbers come first (flying boards and large live sheets), the written explanations after them. Replaces content_r8.py (15 small questions).
# Companies (all invented): ערכה, קול הרחוב, אולפני צליל, מדיה ישרה, עמוד ראשון.
import html as _h8

_IDX = {}
def _slides_of(l):
    if l not in _IDX:
        t = open(os.path.join(H, '..', 'lectures', f'lecture-{l}', 'presentation.html'), encoding='utf8').read()
        _IDX[l] = re.findall(r'<section class="slide[^"]*" id="([^"]+)" data-title="([^"]*)"', t)
    return _IDX[l]
PEEKS = []
def PK(l, i, t=None):
    """An earlier slide: (meeting, slide number, id, title), read from the built deck, so the number is always the real one."""
    L = _slides_of(l); k = [x[0] for x in L].index(i)
    if (l, i) not in PEEKS: PEEKS.append((l, i))
    return [l, k + 1, i, t or L[k][1]]
def PB(p, short=False):
    if MODE == 'pdf': return f' <span class="pkp">(מפגש {TX(str(p[0]))}, שקף {TX(str(p[1]))}: {TX(p[3])})</span>'
    lab = f'📖 מפגש <span class="n">{p[0]}</span>, שקף <span class="n">{p[1]}</span>' + ('' if short else f': {TX(p[3])}')
    return f'<button class="peek" data-l="{p[0]}" data-n="{p[1]}" data-id="{p[2]}" data-t="{_h8.escape(p[3], quote=True)}">{lab}</button>'

QCOL = {1: '#0b7a70', 2: '#6d4df2', 3: '#c4421f', 4: '#965b00', 5: '#1a5fb4'}   # each reads at 4.5:1 or more, on white and on the paper colour
# header fills of the sheets: given data in navy, columns to build in the colour of the question, statement blocks in the colours of meetings 2 and 3
NAVY, SLATE, C_AS, C_LI, C_EQ, C_PL = '#1b2d55', '#46536f', '#0b7a70', '#b83a18', '#27447f', '#7d5a00'
T_AS, T_LI, T_EQ, T_PL = '#e4f6f3', '#fdeae3', '#e8edfc', '#fff4d6'
def _hd(col, *cells): return {c: {'b': True, 'fill': col, 'al': 'center'} for c in cells}
def _lt(col, *cells): return {c: {'fill': col} for c in cells}
def _bo(*cells): return {c: {'b': True} for c in cells}
XSTY = {}   # sheet id -> extra cell styles for the deck only (the workbooks do not read them)
_cr8 = lambda cols, a, b: [f'{c}{r}' for r in range(a, b + 1) for c in cols]
def _fill_xsty():
    q = QCOL
    XSTY.update({
        # the identity table: the column colours of meetings 2 and 3
        'f1': {**_hd(NAVY, 'A1', 'A2'), **_hd(C_AS, *_cr8('BCDE', 1, 2)), **_hd(C_LI, *_cr8('FGH', 1, 2)), **_hd(C_EQ, *_cr8('IJKL', 1, 2)), **_hd(C_PL, 'K2', 'L2'), **_hd(SLATE, 'M1', 'M2'),
               **_lt('#effaf8', *_cr8('BCDE', 3, 16)), **_lt('#fef3ef', *_cr8('FGH', 3, 16)), **_lt('#f1f4fe', *_cr8('IJ', 3, 16)), **_lt('#fff8e4', *_cr8('KL', 3, 16)),
               **{a: {'b': True, 'fill': f} for cols, f in (('A', _TF), ('BCDE', '#c9efe8'), ('FGH', '#fbd5c9'), ('IJ', '#d3dcfa'), ('KL', '#ffe7a6'), ('M', _TF)) for a in _cr8(cols, 17, 17)},
               **{a: {'b': True, 'fill': f, 'al': 'center'} for cols, f in (('BCDE', '#a9e3d8'), ('FGH', '#f7bba8'), ('IJKL', '#bccaf6'), ('M', _TF)) for a in _cr8(cols, 18, 18)}, 'A18': {'b': True, 'fill': _TF}},
        'f2': {**_hd(C_PL, 'C1', 'D1', 'E1'), **_hd(C_AS, 'F1', 'G1'), **_hd(C_LI, 'H1', 'I1')},
        # question 1: real statements. A title, a heading for every group, and a subtotal for every group
        'x1': {**_hd(C_PL, 'E1', 'F1'), **_lt('#fff4d6', 'E2', 'F2'), **{c: {'b': True, 'fill': '#ffe7a6'} for c in ('E6', 'F6')}, **{c: {'b': True, 'fill': '#fff4d6'} for c in ('E5', 'F5', 'E9', 'F9', 'E10', 'F10', 'E12', 'F12')}, **{c: {'b': True, 'fill': '#ffdf8a'} for c in ('E14', 'F14')},
               **{c: {'b': True, 'fill': _TF} for c in ('A10', 'B10', 'C10')}, **_bo('A13', 'B13')},
        'x1b': {**_hd(NAVY, 'E1', 'F1', 'G1', 'H1'), **_hd(C_AS, 'E2', 'F2'), **_hd(C_LI, 'G2', 'H2'), **{c: {'b': True, 'fill': '#c9efe8'} for c in ('E3', 'F3', 'E8', 'F8')}, **{c: {'b': True, 'fill': '#fbd5c9'} for c in ('G3', 'H3', 'G7', 'H7')}, **{c: {'b': True, 'fill': '#d3dcfa'} for c in ('G11', 'H11')},
                **{c: {'b': True, 'fill': T_AS} for c in ('E7', 'F7', 'E10', 'F10')}, **{c: {'b': True, 'fill': T_LI} for c in ('G6', 'H6', 'G9', 'H9', 'G10', 'H10')}, **{c: {'b': True, 'fill': T_EQ} for c in ('G15', 'H15')}, **{c: {'b': True, 'fill': '#ffdf8a'} for c in ('E16', 'F16', 'G16', 'H16')},
                **{c: {'b': True, 'fill': _TF} for c in ('A11', 'B11', 'C11')}, **_bo('A15', 'B15', 'E17', 'F17')},
        'x1r': {**_hd(q[1], 'E1', 'F1', 'G1', 'H1'), **_bo('E2', 'E3', 'E4', 'H2', 'H3', 'H4')},
        # from here on: given columns are navy, the columns to build carry the colour of the question
        'x2': {**_hd(q[2], 'C1', 'F1', 'I1', 'J1', 'K1'), **_bo(*[f'C{r}' for r in (4, 7, 10, 11, 13, 15)], 'F6', 'F10', 'F17', 'H16', 'H17', *[f'I{r}' for r in (7, 10, 11, 16, 17)], 'K6'), **{c: {'b': True, 'fill': '#fbd5c9'} for c in ('G2', 'G8')}, **{c: {'b': True, 'fill': '#d3dcfa'} for c in ('G12', 'J2')}, 'D2': {'b': True, 'fill': '#c9efe8'}, 'D7': {'b': True, 'fill': '#c9efe8'}, 'J8': {'b': True, 'fill': '#e6defd'}},
        'x3a': {**_hd(q[3], 'D1', 'E1', 'F1', 'G1'), **_bo(*[f'{c}{r}' for c in 'DEFG' for r in (4, 6, 8, 10)])},
        'x3b': {**_hd(q[3], 'D1', 'E1', 'F1', 'G1'), **_hd(C_AS, 'A1', 'B1', 'C1'), **{c: {'b': True, 'fill': '#c9efe8'} for c in ('A2', 'A7')}, **_bo(*[f'{c}{r}' for c in 'DEFG' for r in (6, 9, 10)])},
        'x3e': {**_hd(q[3], 'D1', 'E1', 'F1', 'G1'), **_hd(C_LI, 'A1', 'B1', 'C1'), **{c: {'b': True, 'fill': '#fbd5c9'} for c in ('A2', 'A6')}, 'A10': {'b': True, 'fill': '#d3dcfa'}, **_bo(*[f'{c}{r}' for c in 'DEFG' for r in (5, 8, 9, 13, 14)])},
        'f3': {**_hd(C_AS, 'A1', 'B1', 'C1'), **_hd(C_LI, 'D1', 'E1', 'F1'), **_hd(q[3], 'H1', 'I1', 'J1', 'K1')},
        'x3c': {**_hd(q[3], 'C1', 'D1', 'E1'), **_bo(*_cr8('BCDE', 7, 10))},
        'x4': {**_hd(q[4], 'D1', 'D8', 'E8', 'F8'), **_bo('B6', 'C6', 'D6', 'B12', 'D12', 'F5', 'J11', 'J12')},
        'f5': _hd(q[5], 'E1', 'F1', 'G1', 'H1', 'I1'),
        'x5a': {**_hd(q[5], 'D1', 'E1', 'F1', 'G1'), **_bo('F7', 'G7', 'F9', 'G9', 'G10')},
        'x5c': {**_hd(q[5], 'C1', 'D1', 'E1', 'F1'), **_bo(*_cr8('CDEF', 9, 10))}})
ICO = {'doc': '<path d="M5 2h7l4 4v12H5z" fill="#fff" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M12 2v4h4M8 10h5M8 13.500h5" fill="none" stroke="currentColor" stroke-width="1.500"/>',
       'ff': '<path d="M3 4l7 6-7 6zM10 4l7 6-7 6z" fill="currentColor"/>'}
def IC(k): return f'<svg class="ic8" viewBox="0 0 20 20" aria-hidden="true">{ICO[k]}</svg>'
STAGES = {}
def STRIP(q, cur):
    if MODE == 'pdf': return ''
    L = STAGES[q]
    return (f'<div class="strip8" style="--qc:{QCOL[q]}"><b>שאלה <span class="n">{q}</span></b>' + ''.join(f'<button data-go="{i}" class="{"on" if i == cur else ""}">{TX(t)}</button>' for i, t in L)
            + f'<button class="qpop" data-q="q{q}">{IC("doc")}השאלה המלאה</button></div>')

def QSH(q, title, level, story, data, reqs, mins):
    """The question sheet, as in the exam: a story, the data, and lettered requirements with points."""
    rq = ''.join(f'<li><span>{TX(t)}</span><i>{TX(str(p))} נק׳</i></li>' for t, p in reqs)
    assert sum(p for _, p in reqs) == 20, (q, sum(p for _, p in reqs))
    body = (f'<div class="qsheet" style="--qc:{QCOL[q]}"><div class="qs-h"><b>{TX(title)}</b><span>{TX(level)}</span><span>{TX("20 נקודות · בעבודה עצמית כ-" + str(mins) + " דקות")}</span><a class="xf8" href="../../materials/practice-8.xlsx" download>קובץ התרגול</a></div>'
            f'<div class="qs-s">' + ''.join(f'<p>{TX(x)}</p>' for x in story) + f'</div><div class="qs-b{" wide" if q > 2 else ""}"><div class="qs-d">{data}</div><div class="qs-r"><b class="ct">נדרש, בגיליון Excel</b><ol>{rq}</ol></div></div></div>')
    if MODE == 'pdf':
        body = ('<p>' + TX(f'{level}. 20 נקודות, כ-{mins} דקות.') + '</p>' + ''.join(f'<p>{TX(x)}</p>' for x in story) + data + '<p><b>' + TX('נדרש, בגיליון Excel:') + '</b></p><ol>'
                + ''.join(f'<li>{TX(t)} ({TX(str(p))} נק׳)</li>' for t, p in reqs) + '</ol>')
    S(f'q{q}', f'שאלה {q}: {title}', f'שאלה {q}: {title}', STRIP(q, f'q{q}') + body, kick=f'חלק {CUR[0]} · השאלה המלאה', cls='q8')

def DT(head, rows, cls=''):
    if MODE == 'deck':
        rows = [tuple('<b class="ask8">?</b>' if c == '?' else f'<b class="tot8">{c}</b>' if i == 0 and 'tt' in cls and c.startswith(('סך', 'רווח')) else c for i, c in enumerate(r)) for r in rows]
    return TABLE(head, rows, 'dt8 ' + cls)

def BOARD(sid, q, h, cfg, spec):
    """A flying board. spec: the same sheet for the practice workbook and the summary (data, sol, text, widths, head, fmt)."""
    keep = NACT[0]
    given = dict(spec['data']); txt = spec.get('text', {})
    if MODE == 'pdf': given.update(txt)
    r = _xsheet(sid, spec['task'], {}, spec['sol'], spec['widths'], spec['head'], fmt=spec['fmt'], given=given, title=h, xtitle=spec['x'], qtext=spec.get('qtext'), steps=None)
    XSPECS[-1]['text'] = txt
    if spec.get('merge'): XSPECS[-1]['merge'] = spec['merge']
    if spec.get('look'): XSPECS[-1].update(look=spec['look'], tot=spec.get('tot', []))
    if sid == 'f1': XSPECS[-1]['look'] = {'A1': NAVY, 'A2': NAVY, **{c: C_AS for c in ('B1', 'B2', 'C2', 'D2', 'E2')}, **{c: C_LI for c in ('F1', 'F2', 'G2', 'H2')}, **{c: C_EQ for c in ('I1', 'I2', 'J2')}, 'K2': C_PL, 'L2': C_PL, 'M1': SLATE, 'M2': SLATE}
    if MODE == 'pdf':
        if sid in ('f1', 'f2', 'f3', 'f4'): r = r.replace('class="tbl2 xlp"', 'class="tbl2 xlp xwide"')
        if spec.get('merge'): r = _plook(r, spec['merge'], XSPECS[-1].get('look') or {}, spec.get('tot', []))
        S(sid, h, h, r, kick=f'חלק {CUR[0]} · לוח', cls='qslide'); return
    NACT[0] = keep + 1
    tx = lambda x: TX(FXW(x)) if isinstance(x, str) else x
    cfg = dict(cfg); cfg['sty'] = {**cfg.get('sty', {}), **XSTY.get(sid, {})}; cfg['data'] = {k: str(v) for k, v in spec['data'].items()}; cfg['widths'] = spec['widths']; cfg['fmt'] = spec['fmt']; cfg['head'] = spec['head']
    cfg['cols'] = len(spec['widths']); cfg['rows'] = max(int(re.sub('[A-Z]', '', a)) for a in list(spec['data']) + list(spec['sol']) + list(txt))
    cfg['start'] = tx(cfg['start']); cfg['done'] = tx(cfg['done'])
    def pk4(p): return [p[0], p[1], p[2], _h8.escape(p[3], quote=True)] if p else None
    for it in cfg.get('items', []):
        it['why'] = tx(it['why']); it['pk'] = pk4(it.get('pk'))
        if it.get('hint'): it['hint'] = tx(it['hint'])
        if it.get('no'): it['no'] = {k: tx(v) for k, v in it['no'].items()}
    for x in cfg.get('heads', []): x['q'] = tx(x['q']); x['d'] = tx(x['d'])
    for t in cfg.get('tx', []):
        t['text'] = tx(t['text']); t['hint'] = tx(t.get('hint', '')); t['why'] = tx(t['why']); t['pk'] = pk4(t.get('pk'))
        for c in t['chips']: c['h'] = tx(c['h'])
        for f in t.get('fx', []): f['why'] = tx(f['why'])
    for s in cfg.get('steps', []):
        s['ask'] = tx(s['ask']); s['why'] = tx(s['why']); s['hint'] = tx(s['hint']); s['pk'] = pk4(s.get('pk'))
        if s.get('no'): s['no'] = {k: tx(v) for k, v in s['no'].items()}
    card = '' if cfg['mode'] == 'sort' else '<div class="txc"></div>'
    row = '' if cfg['mode'] == 'sort' else f'<button data-k="row">{IC("ff")}{"השלמת העסקה" if cfg["mode"] == "post" else "השלמת החישוב"}</button>'
    body = (STRIP(q, sid) + f'<div class="act flyb m-{cfg["mode"]}" id="{sid}-b" data-cfg="{_cfg(cfg)}">{card}<div class="sheet"></div>'
            f'<div class="bar8"><button data-k="next" class="nx8">▶ הנתון הבא</button>{row}<button data-k="all">השלמת הלוח</button><button data-k="reset">↺ מההתחלה</button><span class="pg8"><i></i></span><span class="cnt8"></span></div><div class="fb8"></div></div>')
    S(sid, h, h, body, kick=f'חלק {CUR[0]} · לוח: לוחצים, והמספר עובר למקומו', cls='qslide qtslide b8')

def BIG(sid, q, h, task, data, sol, widths, head, steps, pk=(), board='', asks=None, **kw):
    """A large live sheet: the data are given, as in an exam file; every step's values fly into the cell of its formula."""
    if sid in XSTY: kw['sty'] = {**kw.get('sty', {}), **XSTY[sid]}
    XLS(sid, h, h, task, {}, sol, widths, head, given=data, steps=steps, values=True, **kw)
    SL[-1]['cls'] = (SL[-1]['cls'] + ' x8').strip()
    if MODE != 'pdf': SL[-1]['body'] = STRIP(q, sid) + ('<div class="xpk8">' + board + ''.join(PB(PK(*x)) for x in pk) + '</div>' if pk or board else '') + SL[-1]['body']
    if asks and MODE != 'pdf':
        assert all(1 <= k <= len(steps) for k in asks), (sid, 'a question must belong to a step')
        A = {str(k - 1): dict(q=TX(FXW(v if isinstance(v, str) else v[0])), **({} if isinstance(v, str) else dict(o=[TX(x) for x in v[1]], c=v[2]))) for k, v in asks.items()}
        SL[-1]['body'] = SL[-1]['body'].replace('class="act xlq"', f'class="act xlq" data-ask="{_cfg(A)}"', 1); assert 'data-ask' in SL[-1]['body'], sid
    SL[-1]['kick'] = f'חלק {CUR[0]} · גיליון Excel גדול'

def _plook(h, merge, look, tot):
    """The printed summary: the same merged titles, coloured headings and ruled subtotals as in the deck."""
    sp, bold = {}, {q for a in tot for q in (a, chr(ord(a[0]) + 1) + a[1:])}
    for a, z in merge:
        sp[a] = ord(z[0]) - ord(a[0]) + 1; sp.update({chr(ord(a[0]) + i) + a[1:]: 0 for i in range(1, sp[a])})
    def row(m):
        o = ''
        for i, c in enumerate(re.findall(r'<(t[dh])>(.*?)</\1>', m[2], flags=re.S)):
            a = f'{chr(65 + i)}{m[1]}'
            if sp.get(a) == 0: continue
            col = look.get(a); st = ''
            if col: st += f'background:{col};font-weight:700;color:' + ('#fff' if sum(int(col[k:k + 2], 16) for k in (1, 3, 5)) < 380 else '#16213a') + ';'
            if a in bold: st += 'font-weight:700;border-top:.35mm solid #46536f;'
            o += f'<{c[0]}' + (f' colspan="{sp[a]}"' if a in sp else '') + (f' style="{st}"' if st else '') + f'>{c[1]}</{c[0]}>'
        return f'<tr><td class="rn">{m[1]}</td>{o}</tr>'
    return re.sub(r'<tr><td class="rn">(\d+)</td>(.*?)</tr>', row, h, flags=re.S)

def LOOK8(merge=(), look=None, tot=()):
    """The last big sheet is a formal statement: merged titles in the deck and in the workbooks, coloured headings and ruled subtotals in the workbooks."""
    XSPECS[-1].update(merge=list(merge), look=look or {}, tot=list(tot))
    if MODE == 'pdf': SL[-1]['body'] = _plook(SL[-1]['body'], merge, look or {}, tot)
    else: SL[-1]['body'] = SL[-1]['body'].replace('class="act xlq"', 'class="act xlq" data-mg="' + ' '.join(f'{a}:{b}' for a, b in merge) + '"', 1)

GRP = {'as': '#c9efe8', 'li': '#fbd5c9', 'eq': '#d3dcfa'}   # the band of a group heading in every statement of this meeting

def OW(sid, q, h, lead, asks, crit, foot=None, nums=None, begin=''):
    """An open written answer: a text box, then the marking scheme point by point. crit: (points, title, model text, peek)."""
    assert sum(c[0] for c in crit) == 10, (sid, sum(c[0] for c in crit))
    A = ''.join(f'<li>{TX(a)}</li>' for a in asks)
    if MODE == 'pdf':
        S(sid, h, h, f'<p class="qstem">{TX(lead)}</p><ol>{A}</ol>' + (f'<p>{TX(nums)}</p>' if nums else '') + ''.join(f'<p><b>{TX(t)} ({TX(str(p))} נק׳).</b> {TX(m)}{PB(k) if k else ""}</p>' for p, t, m, k in crit) + (f'<p>{TX(foot)}</p>' if foot else '')); return
    NACT[0] += 1
    C = ''.join(ST(i + 1, f'<label><input type="checkbox" data-p="{p}"><b>{TX(t)}</b><i>{TX(str(p))} נק׳</i></label><p>{TX(m)}</p>{PB(k) if k else ""}', cls='cr8') for i, (p, t, m, k) in enumerate(crit))
    S(sid, h, h, STRIP(q, sid) + f'<div class="act ow8" id="{sid}-o"><div class="ol8"><div class="card"><p>{TX(lead)}</p><ol>{A}</ol></div>' + (f'<p class="nb8">{TX(nums)}</p>' if nums else '') + f'<textarea dir="rtl" placeholder="לכל סעיף: משפט תשובה, מספר שתומך בו, ומה הוא אומר. אחר כך לוחצים ״הבא״ וחושפים את המחוון.{begin}"></textarea>' + (f'<p class="fn8">{TX(foot)}</p>' if foot else '') + '</div>'
      f'<div class="or8"><div class="oh8"><b>המחוון: סמנו מה הופיע בתשובה שלכם</b><span class="os8"></span></div>{C}</div></div>', kick=f'חלק {CUR[0]} · מהמספרים להסבר', cls='w8')

_HF = NAVY
def _H(*cells): return {c: {'b': True, 'fill': _HF, 'al': 'center'} for c in cells}
_TF = '#dbe3f6'
def _TT(*cells): return {c: {'b': True, 'fill': _TF} for c in cells}

_fill_xsty()
STAGES.update({
    1: [('q1', 'השאלה'), ('f1', 'לוח העסקאות (א)'), ('f1b', 'מהלוח לדוחות'), ('x1', 'רווח והפסד (ב)'), ('x1b', 'מאזן (ג)'), ('x1r', 'יחסים (ד)'), ('w1', 'ההסבר')],
    2: [('q2', 'השאלה'), ('f2', 'לוח המיון (א)'), ('x2', 'הניתוח (ב, ג, ד)'), ('w2', 'ההסבר')],
    3: [('q3', 'השאלה'), ('x3a', 'רווח והפסד (א)'), ('x3b', 'הנכסים (ב)'), ('x3e', 'המקורות (ב)'), ('f3', 'לוח היחסים (ג)'), ('x3c', 'שלוש פעולות (ד)'), ('w3', 'ההסבר')],
    4: [('q4', 'השאלה'), ('f4', 'לוח הגיול (א)'), ('x4', 'כמה ייגבה (ב, ג, ד)'), ('w4', 'ההסבר')],
    5: [('q5', 'השאלה'), ('f5', 'לוח החילוץ (א, ב)'), ('x5a', 'שנה מול שנה (ב)'), ('f5b', 'מקורות ושימושים (ג)'), ('x5c', 'מעבדת ההחלטה (ד)'), ('w5', 'ההמלצה')]})

SL.append(dict(id='s-title', title='פתיחה', kind='title', part=None, h='חזרה ותרגול למבחן', body='', cls='', kick=None))

# ================================================================= part 1: the envelope
TOPICS = [  # label, meeting, slide, questions
    ('הכנסה, הוצאה ורווח', 1, 's-revexp', '1 2'), ('עסקה או לא', 1, 'a-trans', '1'), ('ארבעת הדוחות', 1, 's-stmts', '1'), ('פיננסית מול ניהולית', 1, 's-two-acc', '1'), ('בסיס מזומן ובסיס מצטבר', 1, 's-accrual', '1 2'),
    ('דוח רווח והפסד', 1, 's-is-build', '1 2'), ('נכסים: שוטף ולא שוטף', 1, 's-assets', '1 2'), ('התחייבויות', 1, 's-liabs', '1 2'), ('הון עצמי', 1, 's-equity', '1 2'),
    ('שימושים ומקורות', 2, 's-uses', '1 5'), ('הון מניות ופרמיה', 2, 's-eqsrc', '1 2'), ('טבלת הזהות', 2, 's-expand', '1'), ('קנייה מול צריכה', 2, 'x-n8', '1'), ('הוצאה שלא שולמה', 2, 'x-n12', '1 2'), ('פירעון קרן', 2, 'x-n6', '1'),
    ('מהטבלה לדוחות', 3, 's-ymap', '1'), ('הרווח נצבר בעודפים', 3, 'r2-re', '1 2'), ('חילוץ מהזהות', 3, 't-7', '2'), ('יתרת פתיחה', 3, 'x-y0', '2'),
    ('ניתוח אופקי', 4, 'k-hor', '3 5'), ('ניתוח אנכי', 4, 'k-ver', '2 3 5'), ('מבנה המאזן', 4, 'k-bs', '2 3'),
    ('יחס שוטף', 5, 's-cr-def', '1 2 3 4 5'), ('יחס נמוך יכול להיות בסדר', 5, 's-cr-why', '3'), ('קישוט חלונות', 5, 's-dress', '3'), ('יחס מהיר ויחס מזומן', 5, 's-q-def', '1 2 3 4 5'), ('הוצאות מראש', 5, 's-ladder', '2'),
    ('גבייה יחסית ודיפרנציאלית', 6, 's-col3', '4'), ('מאיפה באים האחוזים', 6, 's-col8', '4'), ('יחס שוטף מציאותי', 6, 'x-adj', '4'),
    ('ימי לקוחות', 7, 's-dso-def', '4 5'), ('חוק מוסר תשלומים', 7, 's-law', '4'), ('ימי ספקים', 7, 'o-dpo', '5'), ('ימי מלאי', 7, 'o-dio', '5'), ('מחזור המזומנים', 7, 's-ccc', '5'), ('הכסף שמממנים', 7, 'x-ccc', '5')]
QN = {1: 'מעסקאות לדוחות', 2: 'הערימה המעורבבת', 3: 'שנה מול שנה', 4: 'כמה באמת ייגבה', 5: 'פגישה בבנק'}

opener(1, 'המעטפת', 'חמש שאלות גדולות, ומה הן מקיפות', ['מפת כל הנושאים של מפגשים 1 עד 7, לפי שאלה', 'איך עובדים על שאלה גדולה ב-Excel'], 10, art=('book', 'מפת הנושאים'))

def _env():
    if MODE == 'pdf':
        return TABLE(['מפגש', 'הנושא', 'השקף', 'השאלות'], [(str(l), t, str(PK(l, i)[1]), ', '.join(q.split())) for t, l, i, q in TOPICS], 'mapt')
    o = '<div class="act env8"><div class="sheet" hidden></div><div class="eq8">' + ''.join(f'<button data-eq="{q}" style="--qc:{QCOL[q]}"><i>{q}</i>{n}</button>' for q, n in QN.items()) + '</div><div class="eo8"></div><div class="eg8">'
    for l in range(1, 8):
        o += f'<div class="er8"><b>מפגש <span class="n">{l}</span></b><div>'
        for t, ml, i, q in TOPICS:
            if ml != l: continue
            p = PK(l, i)
            o += f'<button class="tp8 peek" data-q="{q}" data-l="{l}" data-n="{p[1]}" data-id="{i}" data-t="{_h8.escape(p[3], quote=True)}">{TX(t)}<span class="dts">' + ''.join(f'<i style="--dc:{QCOL[int(x)]}">{x}</i>' for x in q.split()) + '</span></button>'
        o += '</div></div>'
    return o + '</div></div>'
S('s-env', 'המעטפת: חמש שאלות סביב כל החומר', 'חמש שאלות גדולות, סביב הנושאים של מפגשים 1 עד 7', _env(), kick='חלק 1 · המעטפת')

_hp = lambda x: f'<svg class="hwp" viewBox="0 0 160 84" aria-hidden="true">{x}</svg>'
HOWP = [_hp(x) for x in (   # read, sort, compute, check, write
    '<rect x="44" y="6" width="58" height="74" rx="5" fill="#fff" stroke="#1b2d55" stroke-width="3"/><path d="M54 20h38M54 31h38M54 42h24" stroke="#b9c4dd" stroke-width="4" stroke-linecap="round"/><path d="M54 58h38M54 68h26" stroke="#ff6a4d" stroke-width="5" stroke-linecap="round"/><circle cx="104" cy="50" r="17" fill="#e4f6f3" fill-opacity=".85" stroke="#1b2d55" stroke-width="4"/><path d="M116 63l13 13" stroke="#1b2d55" stroke-width="7" stroke-linecap="round"/>',
    '<rect x="8" y="48" width="42" height="30" rx="5" fill="#c9efe8" stroke="#0b7a70" stroke-width="3"/><rect x="59" y="48" width="42" height="30" rx="5" fill="#fbd5c9" stroke="#b83a18" stroke-width="3"/><rect x="110" y="48" width="42" height="30" rx="5" fill="#d3dcfa" stroke="#27447f" stroke-width="3"/><rect x="66" y="4" width="28" height="18" rx="4" fill="#1b2d55"/><path d="M80 22v24M80 32H29v14M80 32h51v14" fill="none" stroke="#1b2d55" stroke-width="3"/><path d="M18 63h22M69 63h22M120 63h22" stroke="#fff" stroke-width="6" stroke-linecap="round"/>',
    '<rect x="26" y="6" width="108" height="72" rx="5" fill="#fff" stroke="#1b2d55" stroke-width="3"/><path d="M26 24a5 5 0 0 1 0 0h108V11a5 5 0 0 0-5-5H31a5 5 0 0 0-5 5z" fill="#217346"/><path d="M26 42h108M26 60h108M62 24v54M98 24v54" stroke="#b9c4dd" stroke-width="2"/><rect x="99" y="25" width="34" height="16" fill="#dbe8ff"/><rect x="99" y="43" width="34" height="16" fill="#dbe8ff"/><rect x="27" y="61" width="34" height="16" fill="#ffe08a" stroke="#217346" stroke-width="3"/><path d="M98 34C70 34 46 40 44 58M98 51C76 51 60 54 52 60" fill="none" stroke="#ff6a4d" stroke-width="3" stroke-linecap="round" stroke-dasharray="1 6"/>',
    '<path d="M80 12v58M56 76h48" stroke="#1b2d55" stroke-width="5" stroke-linecap="round"/><path d="M32 22h96" stroke="#1b2d55" stroke-width="5" stroke-linecap="round"/><path d="M32 22L16 52h32zM128 22l-16 30h32z" fill="none" stroke="#1b2d55" stroke-width="2.500" stroke-linejoin="round"/><path d="M14 52h36q-3 13-18 13T14 52zM110 52h36q-3 13-18 13t-18-13z" fill="#ffd37a" stroke="#965b00" stroke-width="2.500"/><circle cx="80" cy="14" r="9" fill="#17713c"/><path d="M76 14l3 3.500 5.500-6.500" fill="none" stroke="#fff" stroke-width="2.600" stroke-linecap="round" stroke-linejoin="round"/>',
    '<rect x="26" y="8" width="96" height="70" rx="5" fill="#fffdf6" stroke="#1b2d55" stroke-width="3"/><path d="M108 24H40M108 40H52" stroke="#27447f" stroke-width="4.500" stroke-linecap="round"/><path d="M108 56H78" stroke="#ff6a4d" stroke-width="4.500" stroke-linecap="round"/><g transform="rotate(40 72 58)"><rect x="66" y="8" width="12" height="38" rx="2" fill="#ff6a4d" stroke="#1b2d55" stroke-width="2.600"/><path d="M66 46h12l-6 13z" fill="#ffd37a" stroke="#1b2d55" stroke-width="2.600" stroke-linejoin="round"/></g>')]
S('s-how', 'איך עובדים על שאלה גדולה ב-Excel', 'שאלה גדולה ב-Excel: חמישה צעדים, תמיד באותו סדר',
  ('<p class="hq8">' + TX('חמש תמונות, חמישה צעדים. מה עושים בכל אחד?') + '</p>' if MODE != 'pdf' else '') + '<div class="how8">' + ''.join(ST(i + 1, f'{HOWP[i] if MODE == "deck" else ""}<i>{TX(str(i + 1))}</i>{". " if MODE == "pdf" else ""}<b>{TX(t)}</b><p>{TX(d)}</p>', cls='card') for i, (t, d) in enumerate([
      ('קוראים את הנדרש', 'לפני הנתונים. כל סעיף אומר איזה כלי צריך, וכמה נקודות הוא שווה.'),
      ('מסווגים', 'לכל מספר יש מקום אחד: דוח, קבוצה וסימן. טעות כאן ממשיכה לכל החישובים.'),
      ('מחשבים מהתאים', 'כל תוצאה בנויה מתאי הנתונים. נתון שישתנה יעדכן את הכול.'),
      ('בודקים', 'המאזן מתאזן? היחס הגיוני? האחוזים מסתכמים ל-100%?'),
      ('כותבים משפט', 'מה המספר אומר, למה משווים אותו, ומה כדאי לעשות.')])) + '</div>'
  + BAND('note', 'היום בסדר הזה: בחלקים 2 עד 6 המספרים, ובחלק 7 ההסברים הכתובים לאותן שאלות. כל החברות הומצאו להמחשה.', 6), kick='חלק 1 · דרך העבודה')

# ================================================================= question 1
opener(2, 'שאלה 1: מעסקאות לדוחות', 'שלוש עשרה עסקאות ואירוע אחד: מה נרשם, ואיפה?', ['לוח העסקאות: כל סכום עובר לעמודה שלו', 'דוח רווח והפסד, מאזן ושלושה יחסים'], 30, art=('book', 'רישום'))
_T1 = [  # label, story, effects {col: value}, chips, why per effect
    ('1. הנפקת מניות', 'ב-1.1.2026 הוקמה החברה והנפיקה 20,000 מניות, ערך נקוב 1 ש״ח, תמורת 100,000 ש״ח במזומן.', {'B': 100000, 'I': 20000, 'J': 80000}, '100,000 נכנסו לקופה. הערך הנקוב: 20,000 מניות כפול 1 ש״ח. ההפרש הוא הפרמיה.', (2, 's-eqsrc'),
     ['100,000 נכנסו לקופה: המזומן גדל.', 'הון המניות: 20,000 מניות כפול 1 ש״ח.', 'פרמיה: 100,000 פחות 20,000. הסכום מעל הערך הנקוב.']),
    ('2. הלוואה מהבנק', 'החברה קיבלה מהבנק הלוואה של 60,000 ש״ח, לשלוש שנים.', {'B': 60000, 'H': 60000}, 'מה נכנס, ולמי חייבים?', (2, 'x-n2'), ['הכסף נכנס לקופה.', 'ומולו חוב לבנק. הלוואה אינה הכנסה.']),
    ('3. ציוד', 'נקנה ציוד ב-90,000 ש״ח: 60,000 במזומן, ו-30,000 ישולמו לספק בעוד חודשיים.', {'E': 90000, 'B': -60000, 'F': 30000}, 'הציוד נרשם במחיר המלא. איך מימנו אותו?', (3, 'x-om3'),
     ['הציוד נרשם במחיר המלא, 90,000.', 'רק 60,000 יצאו מהקופה.', 'את היתרה מימן הספק: חוב של 30,000.']),
    ('4. מלאי באשראי', 'נקנו ערכות צילום למכירה ב-80,000 ש״ח, באשראי ספקים (התשלום בהמשך).', {'D': 80000, 'F': 80000}, 'הסחורה הגיעה, והכסף עוד לא יצא.', (2, 'x-n4'), ['הערכות במחסן: המלאי גדל.', 'והחוב לספקים גדל באותו סכום. עוד אין הוצאה.']),
    ('5. תשלום לספקים', 'שולמו לספקים 70,000 ש״ח.', {'B': -70000, 'F': -70000}, 'זה תשלום של חוב קיים.', (2, 'x-n5'), ['70,000 יצאו מהקופה.', 'והחוב לספקים קטן. תשלום חוב אינו הוצאה.']),
    ('6. מכירות', 'נמכרו ערכות ב-240,000 ש״ח: 190,000 במזומן, והיתרה באשראי ללקוחות.', {'K': 240000, 'B': 190000, 'C': 50000}, 'ההכנסה היא כל המכירה, גם החלק שלא נגבה.', (2, 'x-n7'),
     ['ההכנסה היא 240,000: בסיס מצטבר.', '190,000 כבר בקופה.', '50,000 הם חוב של הלקוחות אלינו: נכס.']),
    ('7. ערכות שנמכרו', 'עלות הערכות שנמכרו: 64,000 ש״ח.', {'D': -64000, 'L': -64000}, 'הערכות יצאו מהמחסן. האם יצא כסף?', (2, 'x-n8'), ['הערכות יצאו מהמחסן: המלאי קטן.', 'עכשיו זו הוצאה: המלאי נצרך כדי למכור.']),
    ('8. גבייה מלקוחות', 'הלקוחות שילמו 35,000 ש״ח מתוך החוב שלהם.', {'B': 35000, 'C': -35000}, 'ההכנסה כבר נרשמה בעסקה 6.', (3, 'x-y1'), ['35,000 נכנסו לקופה.', 'וחוב הלקוחות קטן. אין הכנסה חדשה.']),
    ('9. פרסום', 'שולמו 28,000 ש״ח על פרסום ברשתות.', {'B': -28000, 'L': -28000}, 'השירות נצרך השנה, ושולם.', (2, 'x-n10'), ['הכסף יצא מהקופה.', 'הוצאה: במינוס, בתוך ההון העצמי.']),
    ('10. שכירות והנהלת חשבונות', 'שולמו 66,000 ש״ח על שכר דירה והנהלת חשבונות.', {'B': -66000, 'L': -66000}, 'השירות נצרך השנה, ושולם.', (2, 'x-n11'), ['הכסף יצא מהקופה.', 'הוצאות הנהלה וכלליות.']),
    ('11. חשמל דצמבר', 'חשבון החשמל של דצמבר, 3,000 ש״ח, ישולם בינואר 2027.', {'G': 3000, 'L': -3000}, 'החשמל נצרך ב-2026. האם שולם?', (2, 'x-n12'), ['לא שולם: נוצר חוב, הוצאות לשלם.', 'החשמל נצרך ב-2026, ולכן זו הוצאה של 2026.']),
    ('12. ריבית וקרן', 'שולמו לבנק 14,000 ש״ח: 4,000 ריבית, ו-10,000 החזר קרן. היתרה תיפרע אחרי 2027.', {'B': -14000, 'L': -4000, 'H': -10000}, 'איזה חלק הוא מחיר ההלוואה, ואיזה חלק מקטין את החוב?', (2, 'x-n6'), ['כל התשלום יצא מהקופה.', 'הריבית היא מחיר ההלוואה: הוצאות מימון.', 'החזר קרן אינו הוצאה: החוב לבנק קטן ל-50,000.']),
    ('13. מס הכנסה', 'שולם מס הכנסה: 17,250 ש״ח.', {'B': -17250, 'L': -17250}, 'המס שולם במזומן.', (2, 'x-n14'), ['הכסף יצא מהקופה.', 'הכנסות 240,000 פחות הוצאות עד כאן, 165,000, הם 75,000. 23% מהם: 17,250.'])]
exec(open(os.path.join(H, 'art8.py'), encoding='utf8').read())   # a small drawing for each transaction and each ratio
_BND = [('נכסים', 'BCDE', C_AS), ('התחייבויות', 'FGH', C_LI), ('הון עצמי', 'IJKL', C_EQ)]   # the three groups above the columns
# the closed headings of the board, in the order in which they open: cell, columns, the riddle before the click, the explanation after it
_HD1 = [
    ('B1', 'BCDE', 'הקבוצה הראשונה. משאבים בשליטת החברה, שצפויים להביא לה תועלת. איך קוראים להם?', 'הצד האחד של המאזן: מה יש לחברה.'),
    ('B2', 'B', 'הנכס הזמין ביותר: הכסף בקופה ובחשבון הבנק.', 'הוא משתנה רק כשכסף באמת נכנס או יוצא.'),
    ('C2', 'C', 'מי שקנה מאיתנו ועוד לא שילם. באיזו עמודה נרשום את החוב שלו?', 'החוב שלהם אלינו הוא נכס שלנו.'),
    ('D2', 'D', 'ערכות שנקנו כדי להימכר, ועדיין במחסן.', 'כל עוד הסחורה לא נמכרה, היא נכס ולא הוצאה.'),
    ('E2', 'E', 'מצלמות ותאורה שישרתו את החברה כמה שנים, ואינן למכירה.', 'נכס לא שוטף: משרת את העסק יותר משנה.'),
    ('F1', 'FGH', 'הקבוצה השנייה. חובות של החברה לאחרים. מה שמה, ואילו שלושה חשבונות יהיו בה?', 'הצד השני של המאזן: מאיפה בא הכסף. כאן, מהנושים.'),
    ('F2', 'F', 'מי מכר לנו סחורה או ציוד, ועוד לא קיבל את כל הכסף?', 'החוב להם גדל בקנייה באשראי, וקטן בתשלום.'),
    ('G2', 'G', 'שירות שכבר נצרך ועוד לא שולם, כמו חשמל. מה שם החשבון?', 'השירות כבר התקבל, ולכן יש חוב גם בלי תשלום.'),
    ('H2', 'H', 'הכסף שהתקבל מהבנק וצריך להחזיר.', 'כאן רק הקרן. הריבית היא הוצאה.'),
    ('I1', 'IJKL', 'הקבוצה השלישית. מה שנשאר לבעלים, אחרי שמחסירים את החובות מהנכסים? ואילו ארבע עמודות יהיו כאן?', 'ארבע עמודות: מה שהבעלים השקיעו, ומה שהחברה הרוויחה.'),
    ('I2', 'I', 'השקעת הבעלים לפי הערך הנקוב של המניות.', 'מספר המניות כפול הערך הנקוב.'),
    ('J2', 'J', 'ומה ששילמו הבעלים מעל הערך הנקוב?', 'התמורה מהמניות פחות הערך הנקוב.'),
    ('K2', 'K', 'מה שמגדיל את חלקם של הבעלים: מכירות. מה הכותרת?', 'הכנסה מגדילה את ההון העצמי, ולכן היא בקבוצה הזו.'),
    ('L2', 'L', 'ומה שמקטין את חלקם של הבעלים?', 'הוצאה מקטינה את ההון העצמי, ולכן נרשמת במינוס.'),
    ('M2', 'M', 'ואיך נדע שלא שכחנו צד של עסקה?', 'נכסים פחות התחייבויות והון עצמי. בכל שורה חייב לצאת 0.')]
_C1 = ['מזומן', 'לקוחות', 'מלאי', 'ציוד', 'ספקים', 'הוצאות לשלם', 'הלוואה', 'הון מניות', 'פרמיה', 'הכנסות', 'הוצאות (מינוס)']
STO1 = ['״ערכה בע״מ״ מוכרת ערכות צילום ליוצרי תוכן. לפניכם העסקאות של 2026, השנה הראשונה (בש״ח). שיעור המס 23%.']
QSH(1, 'מעסקאות לדוחות', 'חברה חדשה, שנה ראשונה', STO1,
    '<ol class="ev8">' + ''.join(f'<li>{TX(t[1])}</li>' for t in _T1) + f'<li>{TX("ב-28.12.2026 נחתם חוזה עם מכללה: 40 ערכות ב-40,000 ש״ח. האספקה והתשלום בינואר 2027.")}</li></ol>',
    [('רשמו את העסקאות בטבלת הזהות החשבונאית, וסכמו כל עמודה.', 8), ('ערכו דוח רווח והפסד לשנת 2026.', 4), ('ערכו מאזן ליום 31.12.2026.', 5), ('חשבו שיעור רווח נקי, יחס שוטף ויחס מזומן.', 3)], 40)
def _mk8(t, chips):
    """The amounts of a transaction are marked inside its own text; an amount the text does not state stays outside, as a computed one."""
    for i, c in enumerate(chips):
        t, n = re.subn(rf'(?<![\d,.]){c["h"]}(?![\d]|,\d)', f'⟪{chr(97 + i)}⟫', t, count=1)
        if not n: c['x'] = 1
    return t
_d = {'A1': 'קבוצה', 'A2': 'עסקה', 'M1': 'חייב 0', 'M2': 'בקרה', 'A17': 'סך כל עמודה', 'A18': 'סך כל קבוצה'}
for t, cs, _ in _BND: _d[f'{cs[0]}1'] = t
for i, c in enumerate(_C1): _d[f'{chr(66 + i)}2'] = c
_sol, _tx = {}, []
for k, (lab, story, fx, hint, pk, why) in enumerate(_T1):
    r = k + 3; _d[f'A{r}'] = lab
    chips, fl = [], []
    for (c, v), w in zip(fx.items(), why):
        if abs(v) not in [x['v'] for x in chips]:
            chips.append(dict(v=abs(v), h=f'{abs(v):,}'))
        fl.append(dict(col=c, v=v, chip=[x['v'] for x in chips].index(abs(v)), why=w)); _sol[f'{c}{r}'] = str(v)
    text = _mk8(story, chips)
    for x in chips:
        if x.get('x'): x['h'] = {80000: 'ההפרש: ', 50000: 'היתרה: '}[x['v']] + x['h']
    _tx.append(dict(row=r, lab=lab, text=text, chips=chips, fx=fl, hint=hint, why='', pk=PK(*pk), ic=TXI[k]))
_c14 = [dict(v=40000, h='40,000')]
_tx.append(dict(row=16, lab='14. חוזה: אין רישום', text=_mk8('ב-28.12.2026 נחתם חוזה עם מכללה: 40 ערכות ב-40,000 ש״ח. האספקה והתשלום בינואר 2027.', _c14), chips=_c14, none=1, hint='מה כבר התקבל, ומה כבר נמסר?',
                why='נחתם חוזה, אבל עוד לא נמסר דבר ולא שולם דבר. אין מה לרשום ב-2026.', pk=PK(2, 'm-t2'), ic=TXI[13]))
_tx[7]['note'] = TX('בזוגות, 3 דקות: עסקאות 8 עד 11 ו-13 בקובץ התרגול, גיליון 1א. אחר כך ״השלמת העסקה״ לבדיקה.')
_d['A16'] = '14. חוזה עם מכללה'
for r in range(3, 18): _d[f'M{r}'] = f'=SUM(B{r}:E{r})-SUM(F{r}:L{r})'
for i in range(11): _d[f'{chr(66 + i)}17'] = f'=SUM({chr(66 + i)}3:{chr(66 + i)}16)'
for t, cs, _ in _BND: _d[f'{cs[0]}18'] = f'=SUM({cs[0]}17:{cs[-1]}17)'
_d['M18'] = '=B18-F18-I18'
_w1 = [172] + [78] * 10 + [104, 64]
_mrg1 = [(f'{cs[0]}{r}', f'{cs[-1]}{r}') for r in (1, 18) for _, cs, _ in _BND]
BOARD('f1', 1, 'לוח העסקאות: כל סכום, בעמודה ובכיוון שלו',
      dict(mode='post', tx=_tx, hr=2, merge=_mrg1, heads=[dict(a=a, c=c, q=q, d=d) for a, c, q, d in _HD1], grp=[dict(a=f'{cs[0]}18', c=cs, col=c, t=t) for t, cs, c in _BND],
           start='גררו כל סכום צבוע מתוך העסקה אל העמודה שלו (או לחצו על הסכום ואז על העמודה). אחר כך קובעים: גדל או קטן.',
           done='סך הנכסים 250,750, ומולו התחייבויות 93,000 והון עצמי 157,750. שני הצדדים שווים: כך יודעים שלא חסר צד של עסקה.'),
      dict(data=_d, sol=_sol, widths=_w1, head=[1, 2], fmt={f'{chr(65 + c)}{r}': 'acc0' for r in range(3, 19) for c in range(1, 13)}, x='שאלה 1א: טבלת הזהות', merge=_mrg1,
           task='רשמו כל עסקה בשורה שלה: פלוס כשהחשבון גדל, מינוס כשהוא קטן. עמודת הבקרה צריכה להראות 0.', qtext=' '.join(STO1 + [t[1] for t in _T1] + ['ב-28.12.2026 נחתם חוזה עם מכללה, אספקה ותשלום בינואר 2027.'])))

# ---------- where every total comes from: a balance sheet account gives its column total, the revenue and expense columns are opened row by row
_col1 = {c: [(k + 1, t[0].split('. ', 1)[1], t[2][c]) for k, t in enumerate(_T1) if c in t[2]] for c in 'BCDEFGHIJKL'}
_tot1 = {c: sum(x[2] for x in L) for c, L in _col1.items()}
assert [_tot1[c] for c in 'BCDEFGHIJKL'] == [129750, 15000, 16000, 90000, 40000, 3000, 50000, 20000, 80000, 240000, -182250]
_W1B = {'B': 'יתרה ליום 31.12.2026: כל מה שנכנס לקופה, פחות כל מה שיצא ממנה. למאזן עובר סך העמודה.', 'C': 'נמכר באשראי 50,000, ונגבו 35,000. היתרה היא מה שהלקוחות עוד חייבים.', 'D': 'נקנו ערכות ב-80,000, ונמכרו ערכות שעלותן 64,000. מה שנשאר במחסן: 16,000.', 'E': 'רכישה אחת. זה הנכס הלא שוטף היחיד.',
        'F': 'נוצר חוב של 110,000, ומתוכו שולמו 70,000.', 'G': 'חשבון החשמל של דצמבר, שישולם בינואר.', 'H': 'התקבלו 60,000, והוחזרו 10,000 מהקרן.', 'I': 'השקעת הבעלים לפי הערך הנקוב.', 'J': 'מה ששולם מעל הערך הנקוב.'}
_LN1 = [('rev', 'הכנסות ממכירות'), ('cogs', 'עלות המכירות'), ('sell', 'הוצאות מכירה ושיווק'), ('ga', 'הוצאות הנהלה וכלליות'), ('fin', 'הוצאות מימון'), ('tax', 'מסים על ההכנסה')]
_XP1 = {7: ('cogs', 'העלות של מה שנמכר. היא מופיעה לבד, כדי שנראה רווח גולמי.'), 9: ('sell', 'הוצאה כדי למכור.'), 10: ('ga', 'הוצאה כללית של העסק.'), 11: ('ga', 'גם החשמל שלא שולם: הוא נצרך ב-2026. שתי עסקאות מצטרפות לשורה אחת, 69,000.'),
        12: ('fin', 'הריבית תלויה בהלוואה ולא בפעילות, ולכן היא אחרי הרווח התפעולי.'), 13: ('tax', 'המס מחושב על הרווח לפני מס, ולכן הוא אחרון.')}
def _src8():
    if MODE == 'pdf':
        return (TABLE(['החשבון', 'מה לוקחים מהלוח', 'ש״ח', 'לאן'], [(n, f'סך עמודה {c}', _fmtx(_tot1[c], 'acc0'), 'מאזן') for c, n in zip('BCDEFGHIJ', _C1)]
                      + [('הכנסות', 'עסקה 6, עמודה K', '240,000', 'רווח והפסד: הכנסות ממכירות')] + [(l, f'עסקה {k}, עמודה L', _fmtx(v, 'acc0'), 'רווח והפסד: ' + dict(_LN1)[_XP1[k][0]]) for k, l, v in _col1['L']])
                + f'<p>{TX("חשבון של המאזן הוא יתרה ליום אחד, ולכן לוקחים את סך העמודה. הכנסות והוצאות מפרקים לפי השורות, כי דוח רווח והפסד מציג כל סוג של הוצאה בנפרד: רק כך רואים רווח גולמי, תפעולי ולפני מס.")}</p>'
                + f'<p>{TX("הרווח הנקי מתקבל בשתי דרכים: בסוף דוח רווח והפסד, או ישר מהלוח, 240,000 פחות 182,250. בשתיהן 57,750. הוא עובר לעודפים במאזן. העתקה ישירה נכונה רק בחברה שהוקמה השנה. בחברה ותיקה: עודפים לתחילת השנה, ועוד הרווח הנקי (או פחות ההפסד), פחות דיבידנד שחולק.")}</p>')
    cfg = dict(acc=[dict(c=c, n=n, v=_tot1[c], g=0 if c in 'BCDE' else 1 if c in 'FGH' else 2, to='is' if c in 'KL' else 'bs', rows=[list(x) for x in _col1[c]], w=TX(_W1B.get(c, ''))) for c, n in zip('BCDEFGHIJKL', _C1)],
               lines=[dict(k=k, n=n) for k, n in _LN1], xp={str(k): dict(to=a, w=TX(w)) for k, (a, w) in _XP1.items()}, pk=dict(map=PK(3, 's-ymap'), re=PK(3, 'r2-re')))
    t = lambda c: f'<button class="ti9" data-c="{c}"><small>{TX(_C1["BCDEFGHIJKL".index(c)].replace(" (מינוס)", ""))}</small><b class="n">{_fmtx(_tot1[c], "acc0")}</b></button>'
    o = f'<div class="act src9" id="f1b-s" data-cfg="{_cfg(cfg)}"><div class="sheet" hidden></div><div class="tp9"><i class="tl9">{TX("שורה 17 בלוח: סך כל עמודה")}</i>' + ''.join(f'<div class="gr9" style="--gc:{c};flex:{len(cs)}"><b>{n}</b><div>{"".join(t(x) for x in cs)}</div></div>' for n, cs, c in _BND) + '</div>'
    ln = lambda k, n, cls='': f'<p class="ln9 {cls}" data-k="{k}"><span>{n}</span><b class="n"></b></p>'
    o += ('<div class="bd9"><section class="ds9 bs9" data-to="bs"><h4>מאזן ליום 31.12.2026</h4><div><div><h5 style="--gc:' + C_AS + '">נכסים</h5>' + ''.join(ln(c, _C1['BCDEFGHIJKL'.index(c)]) for c in 'BCDE') + ln('ta', 'סך הנכסים', 'tt9') + '</div><div><h5 style="--gc:' + C_LI + '">התחייבויות</h5>' + ''.join(ln(c, _C1['BCDEFGHIJKL'.index(c)]) for c in 'FGH') + ln('sl', 'סך ההתחייבויות', 'sb9')
          + '<h5 style="--gc:' + C_EQ + '">הון עצמי</h5>' + ''.join(ln(c, _C1['BCDEFGHIJKL'.index(c)]) for c in 'IJ') + ln('re', 'עודפים', 're9') + ln('se', 'סך הון עצמי', 'sb9') + ln('tl', 'סך התחייבויות והון', 'tt9') + '</div></div></section>'
          + '<section class="lg9"><div class="lt9"></div><div class="lr9"></div></section>'
          + '<section class="ds9 is9" data-to="is"><h4>דוח רווח והפסד 2026</h4>' + ''.join(ln(k, n) for k, n in _LN1) + ln('ni', 'רווח נקי', 'tt9') + f'<div class="qk9"><b>{TX("הדרך הקצרה, ישר מהלוח")}</b>' + ln('q1', 'סך ההכנסות') + ln('q2', 'סך ההוצאות') + ln('q3', 'רווח נקי', 'tt9') + '</div></section></div>')
    return o + f'<div class="bar8"><button data-k="next" class="nx8">▶ הסכום הבא</button><button data-k="row">{IC("ff")}השלמת השלב</button><button data-k="reset">↺ מההתחלה</button><button data-k="brd">הלוח המלא</button><span class="pg8"><i></i></span><span class="cnt8"></span></div><div class="fb8"></div>' + _full1() + '</div>'
def _full1():
    """The completed board, opened from this slide and from the statements: where is this amount?"""
    h = '<template class="fl9"><div class="ovh"><b>הלוח המלא</b><span>' + TX('שורה לכל עסקה, עמודה לכל חשבון. עמודות B עד J: לוקחים את סך העמודה. עמודות K ו-L: לוקחים כל שורה בנפרד.') + '</span></div><table class="ft9"><tr><th></th>' + ''.join(f'<th colspan="{len(cs)}" style="background:{c}">{n}</th>' for n, cs, c in _BND) + '</tr><tr><th>עסקה</th>' + ''.join(f'<th style="background:{C_AS if i < 4 else C_LI if i < 7 else C_EQ}">{n}<br><i>{chr(66 + i)}</i></th>' for i, n in enumerate(_C1)) + '</tr>'
    for k, t in enumerate(_T1): h += f'<tr><td>{TX(t[0])}</td>' + ''.join(f'<td class="{"pick" if c in "KL" and c in t[2] else ""}">' + (f'<span class="n">{_fmtx(t[2][c], "acc0")}</span>' if c in t[2] else '') + '</td>' for c in 'BCDEFGHIJKL') + '</tr>'
    return h + '<tr class="sm"><td>סך כל עמודה</td>' + ''.join(f'<td class="{"pick" if c < "K" else ""}"><span class="n">{_fmtx(_tot1[c], "acc0")}</span></td>' for c in 'BCDEFGHIJKL') + '</tr></table></template>'
S('f1b', 'מאיפה כל סכום בדוחות', 'מהלוח לדוחות: מאיפה מגיע כל סכום?', STRIP(1, 'f1b') + _src8(), kick=f'חלק {CUR[0]} · מהלוח לדוחות', cls='qslide qtslide b8')
if MODE != 'pdf': NACT[0] += 1

def _hd8(col, *cells): return {c: {'b': True, 'fill': col, 'al': 'center'} for c in cells}
_BRD = '<button class="peek brd9">הלוח המלא</button>'
# ---------- the income statement: its lines come from single rows of the revenue and expense columns
_d = {'A1': 'מהלוח: הכנסות והוצאות', 'B1': 'ש״ח', 'C1': 'המקור בלוח', 'A2': 'מכירות', 'B2': 240000, 'C2': 'עסקה 6, עמודה K', 'A3': 'ערכות שנמכרו', 'B3': 64000, 'C3': 'עסקה 7, עמודה L', 'A4': 'פרסום', 'B4': 28000, 'C4': 'עסקה 9, עמודה L',
      'A5': 'שכירות והנהלת חשבונות', 'B5': 66000, 'C5': 'עסקה 10, עמודה L', 'A6': 'חשמל דצמבר', 'B6': 3000, 'C6': 'עסקה 11, עמודה L', 'A7': 'ריבית', 'B7': 4000, 'C7': 'עסקה 12, עמודה L', 'A8': 'מס הכנסה', 'B8': 17250, 'C8': 'עסקה 13, עמודה L',
      'A10': 'הדרך הקצרה: רווח נקי ישר מהלוח', 'A11': 'סך ההכנסות', 'C11': 'סך עמודה K', 'A12': 'סך ההוצאות', 'C12': 'סך עמודה L, בלי המינוס', 'A13': 'רווח נקי', 'C13': 'הכנסות פחות הוצאות', 'A14': 'הפרש מהדוח', 'C14': 'חייב להיות 0',
      'E1': 'דוח רווח והפסד', 'E2': 'לשנה שהסתיימה ביום 31.12.2026', 'F2': 'ש״ח', 'E3': 'הכנסות ממכירות', 'E4': 'עלות המכירות', 'E5': 'רווח גולמי', 'E6': 'הוצאות תפעוליות', 'E7': 'הוצאות מכירה ושיווק', 'E8': 'הוצאות הנהלה וכלליות', 'E9': 'סך הוצאות תפעוליות',
      'E10': 'רווח תפעולי', 'E11': 'הוצאות מימון', 'E12': 'רווח לפני מסים על ההכנסה', 'E13': 'מסים על ההכנסה', 'E14': 'רווח נקי'}
_s = {'F3': '=B2', 'F4': '=-B3', 'F5': '=F3+F4', 'F7': '=-B4', 'F8': '=-(B5+B6)', 'F9': '=F7+F8', 'F10': '=F5+F9', 'F11': '=-B7', 'F12': '=F10+F11', 'F13': '=-B8', 'F14': '=F12+F13',
      'B11': '=B2', 'B12': '=SUM(B3:B8)', 'B13': '=B11-B12', 'B14': '=B13-F14'}
_IN8 = lambda *cs: {c: {'al': 'right'} for c in cs}
BIG('x1', 1, 'דוח רווח והפסד: שורה לכל סוג של הוצאה', 'בעמודה B ההוצאות כתובות בלי המינוס שבלוח, ובדוח מחזירים אותו. בנו את הדוח, ואז בדקו את הרווח הנקי בדרך הקצרה.', _d, _s, [212, 92, 190, 16, 300, 128], [1], [
        dict(cells={k: _s[k] for k in ('F3', 'F4', 'F5')}, note='המכירות פחות עלות הערכות שנמכרו (עסקה 7), ולא הערכות שנקנו (עסקה 4): רווח גולמי 176,000.'),
        dict(cells={k: _s[k] for k in ('F7', 'F8', 'F9')}, note='כאן רואים למה לא די בסך העמודה: פרסום לשורה אחת, ושכירות, הנהלת חשבונות וחשמל לשורה אחרת. סיכום הביניים (97,000).'),
        dict(cells={k: _s[k] for k in ('F10',)}, note='רווח גולמי פחות ההוצאות התפעוליות: 79,000 מהפעילות עצמה, לפני מימון ומס.'),
        dict(cells={k: _s[k] for k in ('F11', 'F12')}, note='הריבית נפרדת: היא תלויה בהלוואה, ולא בפעילות.'),
        dict(cells={k: _s[k] for k in ('F13', 'F14')}, note='המס כבר רשום בלוח. בדיקה: 23% מ-75,000 הם 17,250. נשארו לבעלים 57,750.'),
        dict(cells={k: _s[k] for k in ('B11', 'B12', 'B13')}, note='אם מבקשים רק את הרווח הנקי, די בשתי העמודות: סך ההכנסות פחות סך ההוצאות.', sel='B13'),
        dict(cells={'B14': _s['B14']}, note='שתי הדרכים חייבות להגיע לאותו מספר. הפרש אחר אומר ששורה נשכחה, או נרשמה פעמיים.')],
    pk=[(1, 's-is-build', 'דוח רווח והפסד')], board=_BRD, signMsg='הסימן הפוך. בדוח רווח והפסד הוצאה נכתבת במינוס.',
    traps={'F4': [('=B3', 'הסימן הפוך. עלות המכירות מקטינה את הרווח, ולכן היא במינוס.')], 'F8': [('=-B5', 'חסר החשמל של דצמבר. הוא נצרך ב-2026, גם אם ישולם בינואר.')], 'F13': [('=-23%*F10', 'המס מחושב על הרווח לפני מסים, אחרי הריבית.')]},
    fmt={**{f'B{r}': 'num0' for r in range(2, 14)}, 'B14': 'acc0', **{f'F{r}': 'acc0' for r in range(3, 15)}}, sty={**_H('A1', 'B1', 'C1')}, asks={1: ('נקנו ערכות ב-80,000, ונמכרו ערכות שעלותן 64,000. איזה סכום נכנס לעלות המכירות?', ['80,000', '64,000', '16,000'], 1), 6: 'יש דרך קצרה יותר לרווח הנקי, ישר משני סיכומים בלוח. אילו שניים?'}, xtitle='שאלה 1ב: דוח רווח והפסד',
    hints=['עלות המכירות היא מה שנמכר (עסקה 7), לא מה שנקנה (עסקה 4).', 'שורת הנהלה וכלליות מחברת שתי עסקאות: 10 ו-11.', 'סיכומי הביניים: גולמי, תפעולי, לפני מס, נקי. כל אחד הוא הקודם ועוד השורות שביניהם.'])
LOOK8(merge=[('E1', 'F1'), ('A10', 'C10')], look={**{c: C_PL for c in ('E1',)}, **{c: '#fff4d6' for c in ('E2', 'F2', 'E6', 'F6')}, 'A10': '#dbe3f6'}, tot=['E5', 'E9', 'E10', 'E12', 'E14', 'A13'])

# ---------- the balance sheet: every line is the total of a whole column
_d = {'A1': 'מהלוח: סך כל עמודה', 'B1': 'ש״ח', 'C1': 'המקור', **{f'A{r}': n for r, n in enumerate(['מזומן', 'לקוחות', 'מלאי', 'ציוד', 'ספקים', 'הוצאות לשלם', 'הלוואה, לפירעון אחרי 2027', 'הון מניות', 'פרמיה'], 2)},
      **{f'B{r}': abs(_tot1[c]) for r, c in enumerate('BCDEFGHIJ', 2)}, **{f'C{r}': f'סך עמודה {c}' for r, c in enumerate('BCDEFGHIJ', 2)},
      'A11': 'העודפים: רווחים שנצברו ולא חולקו', 'A12': 'עודפים לתחילת השנה', 'B12': 0, 'C12': 'הוקמה ב-2026', 'A13': 'רווח נקי של השנה', 'B13': 57750, 'C13': 'דוח רווח והפסד', 'A14': 'דיבידנד שחולק', 'B14': 0, 'C14': 'לא חולק', 'A15': 'עודפים לסוף השנה', 'C15': 'פתיחה ועוד רווח פחות דיבידנד',
      'E1': 'מאזן ליום 31.12.2026, בש״ח', 'E2': 'נכסים', 'G2': 'התחייבויות והון עצמי',
      'E3': 'נכסים שוטפים', 'E4': 'מזומן', 'E5': 'לקוחות', 'E6': 'מלאי', 'E7': 'סך נכסים שוטפים', 'E8': 'נכסים לא שוטפים', 'E9': 'ציוד', 'E10': 'סך נכסים לא שוטפים', 'E16': 'סך הנכסים',
      'G3': 'התחייבויות שוטפות', 'G4': 'ספקים', 'G5': 'הוצאות לשלם', 'G6': 'סך התחייבויות שוטפות', 'G7': 'התחייבויות לא שוטפות', 'G8': 'הלוואה מהבנק', 'G9': 'סך התחייבויות לא שוטפות', 'G10': 'סך ההתחייבויות',
      'G11': 'הון עצמי', 'G12': 'הון מניות', 'G13': 'פרמיה על מניות', 'G14': 'עודפים', 'G15': 'סך הון עצמי', 'G16': 'סך התחייבויות והון עצמי', 'E17': 'בקרה: ההפרש בין הצדדים'}
_s = {'F4': '=B2', 'F5': '=B3', 'F6': '=B4', 'F7': '=SUM(F4:F6)', 'F9': '=B5', 'F10': '=F9', 'F16': '=F7+F10', 'H4': '=B6', 'H5': '=B7', 'H6': '=H4+H5', 'H8': '=B8', 'H9': '=H8', 'H10': '=H6+H9',
      'H12': '=B9', 'H13': '=B10', 'B15': '=B12+B13-B14', 'H14': '=B15', 'H15': '=SUM(H12:H14)', 'H16': '=H10+H15', 'F17': '=F16-H16'}
BIG('x1b', 1, 'המאזן: סך עמודה בכל שורה, והעודפים מדוח רווח והפסד', 'בנו את המאזן. לכל קבוצה כותרת וסיכום ביניים, ובסוף שני הצדדים חייבים להיות שווים.', _d, _s, [206, 82, 208, 14, 176, 90, 196, 90], [1], [
        dict(cells={k: _s[k] for k in ('F4', 'F5', 'F6', 'F7')}, note='שלושה נכסים שיהפכו למזומן, או ייצרכו, בתוך שנה: 160,750.'),
        dict(cells={k: _s[k] for k in ('F9', 'F10')}, note='הציוד משרת שנים, ולכן הוא בקבוצה נפרדת. גם לקבוצה עם שורה אחת יש סיכום.'),
        dict(cells={'F16': _s['F16']}, note='סך הנכסים: שוטפים ועוד לא שוטפים, 250,750.'),
        dict(cells={k: _s[k] for k in ('H4', 'H5', 'H6')}, note='חובות שישולמו בתוך שנה: ספקים וחשמל, 43,000.'),
        dict(cells={k: _s[k] for k in ('H8', 'H9', 'H10')}, note='ההלוואה תיפרע אחרי 2027, ולכן אינה שוטפת. סך ההתחייבויות: 93,000.'),
        dict(cells={k: _s[k] for k in ('H12', 'H13')}, note='מה שהבעלים השקיעו: ערך נקוב ופרמיה.'),
        dict(cells={k: _s[k] for k in ('B15', 'H14')}, note='בלוח אין עמודה של עודפים: הם נוצרים מההכנסות ומההוצאות. כאן הם שווים לרווח של השנה, כי החברה הוקמה השנה. בחברה הוותיקה: 40,000 ועוד 57,750 פחות 10,000, יחד 87,750.', sel='H14'),
        dict(cells={k: _s[k] for k in ('H15', 'H16')}, note='הון עצמי 157,750. יחד עם ההתחייבויות: 250,750.'),
        dict(cells={'F17': _s['F17']}, note='דרישת האיזון: 250,750 מול 250,750, הפרש 0. מאזן שאינו מאוזן מחזיר אותנו ללוח, לשורה שבה הבקרה אינה 0.')],
    pk=[(3, 'r2-re', 'הרווח נצבר בעודפים')], board=_BRD, signMsg='במאזן כל היתרות כאן חיוביות.',
    traps={'H16': [('=H6+H15', 'חסרות ההתחייבויות הלא שוטפות. סכמו את סך ההתחייבויות, H10.')]},
    fmt={**{f'B{r}': 'num0' for r in range(2, 16)}, **{f'{c}{r}': 'num0' for c in 'FH' for r in range(4, 17)}, 'F17': 'acc0'}, sty={**_H('A1', 'B1', 'C1')}, asks={4: ('החשמל של דצמבר ישולם בינואר. איפה הוא במאזן של 31.12?', ['נכס', 'התחייבות שוטפת', 'לא מופיע'], 1), 7: 'חברה ותיקה: עודפים בתחילת השנה 40,000, רווח נקי 57,750, דיבידנד 10,000. כמה עודפים יהיו לה בסוף השנה?'}, xtitle='שאלה 1ג: המאזן',
    hints=['שורות 2 עד 10 בעמודה B הן סך העמודות מהלוח. אין מה לפרק.', 'העודפים: תחילת השנה, ועוד הרווח הנקי, פחות דיבידנד.', 'חשמל שלא שולם מופיע פעמיים: הוצאה בדוח רווח והפסד, וחוב במאזן.'])
LOOK8(merge=[('E1', 'H1'), ('E2', 'F2'), ('G2', 'H2'), ('A11', 'C11'), ('G17', 'H17')], look={'E1': NAVY, 'E2': C_AS, 'G2': C_LI, **{c: T_AS for c in ('E3', 'F3', 'E8', 'F8')}, **{c: T_LI for c in ('G3', 'H3', 'G7', 'H7')}, **{c: T_EQ for c in ('G11', 'H11')}, 'A11': '#dbe3f6'}, tot=['E7', 'E10', 'E16', 'G6', 'G9', 'G10', 'G15', 'G16', 'A15'])

# ---------- the ratios: what each one asks, how it is computed, and what it says about this company
_d = {'A1': 'מהדוחות', 'B1': 'ש״ח', 'C1': 'המקור', 'A2': 'הכנסות ממכירות', 'B2': 240000, 'C2': 'דוח רווח והפסד', 'A3': 'רווח נקי', 'B3': 57750, 'C3': 'דוח רווח והפסד', 'A4': 'מזומן', 'B4': 129750, 'C4': 'מאזן, נכסים שוטפים', 'A5': 'סך נכסים שוטפים', 'B5': 160750, 'C5': 'מאזן',
      'A6': 'סך התחייבויות שוטפות', 'B6': 43000, 'C6': 'מאזן', 'A7': 'סך ההתחייבויות', 'B7': 93000, 'C7': 'מאזן, כולל ההלוואה',
      'E1': 'היחס', 'F1': 'מונה', 'G1': 'מכנה', 'H1': 'תוצאה', 'E2': 'שיעור רווח נקי', 'E3': 'יחס שוטף', 'E4': 'יחס מזומן'}
_s = {'F2': '=B3', 'G2': '=B2', 'H2': '=F2/G2', 'F3': '=B5', 'G3': '=B6', 'H3': '=F3/G3', 'F4': '=B4', 'G4': '=B6', 'H4': '=F4/G4'}
_RC8 = [('H2', 'שיעור רווח נקי', 'כמה נשאר לבעלים מכל 100 ש״ח של מכירות, אחרי כל ההוצאות והמס?', 'רווח נקי', 'הכנסות ממכירות', 'מתוך דוח רווח והפסד', [
            'מכל 100 ש״ח של מכירות נשארו כ-24. כ-27 הלכו לעלות הערכות (64,000 חלקי 240,000), כ-40 להוצאות תפעוליות (97,000 חלקי 240,000), והיתרה לריבית ולמס.', 'אין שנה קודמת להשוות אליה. משווים לעסקים דומים, ובשנה הבאה ל-2026.']),
        ('H3', 'יחס שוטף', 'האם מה שיהפוך לכסף בתוך שנה מכסה את מה שצריך לשלם בתוך שנה?', 'סך נכסים שוטפים', 'סך התחייבויות שוטפות', 'מתוך המאזן', [
            'מול כל שקל של חוב לשנה הקרובה עומדים 3.74 ש״ח. גם אם חלק מהלקוחות יאחר, יש ממה לשלם.', 'גבוה אינו תמיד טוב: 81% מהנכסים השוטפים הם מזומן. שאלה לבעלים: מה עושים בו?']),
        ('H4', 'יחס מזומן', 'ואם שום לקוח לא ישלם ושום ערכה לא תימכר, האם הקופה לבדה מספיקה?', 'מזומן', 'סך התחייבויות שוטפות', 'מתוך המאזן', [
            'בקופה פי 3 מהחוב השוטף. ההפרש מ-3.74 הוא הלקוחות והמלאי, 31,000 ש״ח.', 'המזומן אינו רווח: נכנסו אליו גם כספי הבעלים וההלוואה. 50,000 ממנה עוד ייפרעו אחרי 2027.'])]
BIG('x1r', 1, 'שלושה יחסים: מה שואלים, איך מחשבים, ומה יצא', 'חשבו כל יחס בשלושה תאים: מונה, מכנה ותוצאה. כשהתוצאה נכונה, נפתחת המשמעות שלה.', _d, _s, [196, 100, 176, 14, 176, 130, 130, 130], [1], [
        dict(cells={k: _s[k] for k in ('F2', 'G2', 'H2')}, note='רווח נקי חלקי מכירות. שני המספרים מאותו דוח ומאותה שנה.'),
        dict(cells={k: _s[k] for k in ('F3', 'G3', 'H3')}, note='נכסים שוטפים חלקי התחייבויות שוטפות. ההלוואה אינה במכנה: היא תיפרע אחרי 2027.'),
        dict(cells={k: _s[k] for k in ('F4', 'G4', 'H4')}, note='אותו מכנה, ובמונה רק המזומן. לכן יחס המזומן תמיד קטן מהיחס השוטף, או שווה לו.')],
    signMsg='כל המספרים כאן חיוביים.',
    traps={'G3': [('=B7', 'כאן נכנסה גם ההלוואה, שתיפרע אחרי 2027. במכנה רק התחייבויות שוטפות, B6.')], 'G4': [('=B7', 'כאן נכנסה גם ההלוואה, שתיפרע אחרי 2027. במכנה רק התחייבויות שוטפות, B6.')], 'H2': [('=B2/B3', 'הפוך: הרווח במונה, והמכירות במכנה.')]},
    fmt={**{f'B{r}': 'num0' for r in range(2, 8)}, **{f'{c}{r}': 'num0' for c in 'FG' for r in (2, 3, 4)}, 'H2': 'pct1', 'H3': 'num2', 'H4': 'num2'}, sty={**_H('A1', 'B1', 'C1', 'E1', 'F1', 'G1', 'H1')}, xtitle='שאלה 1ד: שלושה יחסים',
    hints=['שיעור רווח נקי: רווח נקי חלקי מכירות.', 'שוטף: כל הנכסים השוטפים במונה. מזומן: רק המזומן.', 'המכנה של שני יחסי הנזילות זהה: התחייבויות שוטפות.'])
if MODE == 'pdf':
    SL[-1]['body'] += ''.join(f'<p><b>{TX(n)}.</b> {TX(q)}</p><p>{TX(a)} חלקי {TX(b)}, {TX(src)}.</p><p><b>מה יצא:</b> {TX(m[0])}</p><p><b>בהקשר:</b> {TX(m[1])}</p>' for c, n, q, a, b, src, m in _RC8)
else:
    SL[-1]['body'] += ('<div class="rc9">' + ''.join(f'<article data-cell="{c}" data-v="{ {"H2": 57750 / 240000, "H3": 160750 / 43000, "H4": 129750 / 43000}[c]:.10f}"><header>{RPIC[i] if MODE != "pdf" else ""}<div><h4>{TX(n)}</h4><p>{TX(q)}</p></div></header>{PB(PK(*[(4, 'k-ver', 'שיעורי רווח'), (5, 's-cr-def', 'יחס שוטף'), (5, 's-q-def', 'יחס מזומן')][i]), True)}<div class="fr9"><span class="fq9"><b>{TX(a)}</b><i></i><b>{TX(b)}</b></span><em>{TX(src)}</em></div><div class="rm9"><p><b>{"מה יצא:"}</b> {TX(m[0])}</p><p><b>{"בהקשר:"}</b> {TX(m[1])}</p></div><div class="rw9">{TX(f"שערו, חשבו את שורה {i + 2}, והמשמעות תיפתח")}</div></article>'
                                                     for i, (c, n, q, a, b, src, m) in enumerate(_RC8)) + '</div>')

# ================================================================= question 2
opener(3, 'שאלה 2: הערימה המעורבבת', 'תשע עשרה יתרות בסדר אקראי, ומספר אחד חסר', ['לוח המיון: לאיזה דוח, ולאיזו קבוצה', 'חילוץ העודפים מהזהות', 'ניתוח אנכי ומבנה המאזן'], 25, art=('book', 'מיון'))
_I2 = [('מזומן', 58000, 'ca', 'המזומן זמין מיד.', (1, 's-assets')), ('ריבית על ההלוואות', 12400, 'fin', 'ריבית היא הוצאת מימון.', (1, 's-is-build')), ('חוב לספקים', 54000, 'cl', 'חוב לתשלום בתוך שנה: התחייבות שוטפת.', (1, 's-liabs')),
       ('ציוד הקלטה', 150000, 'nca', 'הציוד משרת את האולפן שנים.', (1, 's-assets')), ('הכנסות מפרסומות', 620000, 'rev', 'זה מה שהחברה מכרה השנה.', (1, 's-is-build')), ('הלוואה, לפירעון ב-2029', 90000, 'ncl', 'פירעון בעוד יותר משנה: התחייבות לא שוטפת.', (1, 's-liabs')),
       ('פרסום ברשתות', 44400, 'sell', 'הוצאה כדי למכור.', (1, 's-is-build')), ('לקוחות', 102000, 'ca', 'הלקוחות ישלמו בתוך שנה.', (1, 's-assets')), ('פרמיה על מניות', 50000, 'eq', 'השקעת הבעלים מעל הערך הנקוב.', (2, 's-eqsrc')),
       ('שכר דירה לאולפן', 96000, 'ga', 'הוצאה כללית של העסק.', (1, 's-is-build')), ('הוצאות לשלם', 14000, 'cl', 'שירותים שכבר נצרכו ועוד לא שולמו.', (2, 'x-n12')), ('שכר עורכים ומקליטים', 248000, 'cogs', 'הם מייצרים את מה שנמכר, ולכן זו עלות המכירות.', (2, 'x-n9')),
       ('מלאי ספלים וחולצות', 40000, 'ca', 'יימכר בתוך שנה.', (1, 's-assets')), ('מנויים מראש ל-2027', 8000, 'cl', 'הכסף התקבל, אבל השירות עוד לא ניתן: זה חוב למנויים.', (1, 'm-2')), ('עמלות לסוכני מכירות', 30000, 'sell', 'הוצאה כדי למכור.', (1, 's-is-build')),
       ('הון מניות', 40000, 'eq', 'השקעת הבעלים לפי הערך הנקוב.', (2, 's-eqsrc')), ('תשלומי הלוואה ב-2027', 24000, 'cl', 'החלק של ההלוואה שמשלמים בתוך שנה.', (5, 'm-c2')), ('ביטוח והנהלת חשבונות', 65200, 'ga', 'הוצאה כללית של העסק.', (1, 's-is-build')), ('ריהוט', 30000, 'nca', 'משרת יותר משנה.', (1, 's-assets'))]
assert len(_I2) == 19 and sum(x[1] for x in _I2 if x[2] in ('ca', 'nca')) == 380000 and sum(x[1] for x in _I2 if x[2] == 'cl') == 100000
STO2 = ['״קול הרחוב בע״מ״ מפיקה פודקאסטים ומוכרת פרסומות, והדוח שלה כולל עלות מכירות ורווח גולמי. זו השנה השנייה שלה. מנהלת החשבונות שלחה את היתרות ל-31.12.2026 (בש״ח) בסדר אקראי, ושכחה יתרה אחת: העודפים. גם המס, 23% מהרווח, אינו ברשימה: הוא שולם במלואו. לא חולקו רווחים לבעלים.']
_g = lambda L: DT(['היתרה', 'ש״ח'], [(a, f'{v:,}') for a, v, *_ in L])
QSH(2, 'הערימה המעורבבת', 'שנה שנייה, יתרות בלי סדר', STO2, '<div class="tri8">' + _g(_I2[:7]) + _g(_I2[7:13]) + _g(_I2[13:]) + '</div>',
    [('מיינו כל יתרה לדוח ולקבוצה המתאימים.', 6), ('חשבו את הרווח הנקי, וחלצו את העודפים ליום 31.12.2026. כמה היו בתחילת השנה?', 5), ('חשבו כל שורה בדוח רווח והפסד כאחוז מהמכירות.', 4), ('חשבו את מבנה המאזן, יחס שוטף, יחס מהיר ויחס מזומן.', 5)], 35)
_d = {'A1': 'הערימה', 'B1': 'ש״ח', 'C1': 'רווח והפסד', 'D1': 'הסעיף', 'E1': 'ש״ח', 'F1': 'נכסים, 31.12.2026', 'G1': 'ש״ח', 'H1': 'התחייבויות והון, 31.12.2026', 'I1': 'ש״ח'}
for i, x in enumerate(_I2): _d[f'A{i + 2}'] = x[0]; _d[f'B{i + 2}'] = x[1]
# every group has its heading, its own lines and its subtotal, as in a printed statement: (name, column of the amounts, lines, sign, colour, column of the group names or the row of the heading)
_SEC = {'rev': ('הכנסות', 'E', [2], 1, C_PL, 'C'), 'cogs': ('עלות המכירות', 'E', [3], -1, C_PL, 'C'), 'sell': ('מכירה ושיווק', 'E', [5, 6], -1, C_PL, 'C'), 'ga': ('הנהלה וכלליות', 'E', [8, 9], -1, C_PL, 'C'), 'fin': ('מימון', 'E', [12], -1, C_PL, 'C'),
        'ca': ('נכסים שוטפים', 'G', [3, 4, 5], 1, C_AS, 2), 'nca': ('נכסים לא שוטפים', 'G', [8, 9], 1, C_AS, 7), 'cl': ('התחייבויות שוטפות', 'I', [3, 4, 5, 6], 1, C_LI, 2), 'ncl': ('התחייבויות לא שוטפות', 'I', [9], 1, C_LI, 8), 'eq': ('הון עצמי', 'I', [13, 14], 1, C_EQ, 12)}
_SH = {'rev': 'הכנסות', 'cogs': 'עלות המכירות', 'sell': 'שיווק', 'ga': 'הנהלה', 'fin': 'מימון'}
_T2 = {C_PL: ('#ffe7a6', '#fff8e4'), C_AS: ('#c9efe8', '#effaf8'), C_LI: ('#fbd5c9', '#fef3ef'), C_EQ: ('#d3dcfa', '#f1f4fe')}   # the column colours of the identity table, meetings 2 and 3
_secs, _sty, _mg2 = {}, {}, []
for k, (nm, col, rows, sg, c, lc) in _SEC.items():
    nc = chr(ord(col) - 1); area = []
    if isinstance(lc, int):
        _d[f'{nc}{lc}'] = nm; area.append(f'{nc}{lc}'); _sty[f'{nc}{lc}'] = {'b': True, 'fill': _T2[c][0]}; _mg2.append((f'{nc}{lc}', f'{col}{lc}'))
    for r in rows:
        if not isinstance(lc, int): _d[f'{lc}{r}'] = _SH[k]; area.append(f'{lc}{r}'); _sty[f'{lc}{r}'] = {'b': True, 'fill': _T2[c][0]}
        area += [f'{nc}{r}', f'{col}{r}']; _sty[f'{nc}{r}'] = {'fill': _T2[c][1]}; _sty[f'{col}{r}'] = {'fill': _T2[c][1]}
    _secs[k] = dict(name=nm, slots=[[f'{nc}{r}', f'{col}{r}'] for r in rows], sg=sg, col=c, area=area)
_tot = {'D4': 'רווח גולמי', 'E4': '=E2+E3', 'D7': 'סך מכירה ושיווק', 'E7': '=E5+E6', 'D10': 'סך הנהלה וכלליות', 'E10': '=E8+E9', 'D11': 'רווח תפעולי', 'E11': '=E4+E7+E10', 'D13': 'רווח לפני מסים', 'E13': '=E11+E12', 'D14': 'מסים, 23%', 'E14': '=-0.23*E13', 'D15': 'רווח נקי', 'E15': '=E13+E14',
        'F6': 'סך נכסים שוטפים', 'G6': '=SUM(G3:G5)', 'F10': 'סך נכסים לא שוטפים', 'G10': '=SUM(G8:G9)', 'F17': 'סך הנכסים', 'G17': '=G6+G10',
        'H7': 'סך התחייבויות שוטפות', 'I7': '=SUM(I3:I6)', 'H10': 'סך התחייבויות לא שוטפות', 'I10': '=I9', 'H11': 'סך ההתחייבויות', 'I11': '=I7+I10', 'H15': 'היתרה החסרה', 'I15': '?', 'H16': 'סך הון עצמי', 'I16': '?', 'H17': 'סך התחייבויות והון עצמי', 'I17': '?'}
_d.update(_tot)
_sty.update(_H(*[f'{c}1' for c in 'ABCDEFGHI'])); _sty.update(_TT(*[a for a in _tot])); _sty.update({a: {'b': True, 'fill': '#fff0c2', 'al': 'center' if a[0] == 'I' else 'right'} for a in ('H15', 'I15')})
_sol, _txt, _nx = {}, {}, {k: 0 for k in _SEC}
for i, x in enumerate(_I2):
    s = _secs[x[2]]; n_, a_ = s['slots'][_nx[x[2]]]; _nx[x[2]] += 1; _sol[a_] = ('=-' if s['sg'] < 0 else '=') + f'B{i + 2}'; _txt[n_] = x[0]
assert all(_nx[k] == len(_SEC[k][2]) for k in _SEC)
_NO2 = {'חוב לספקים': {'ca': 'ספקים הם מי שאנחנו חייבים להם. לקוחות חייבים לנו.'}, 'מנויים מראש ל-2027': {'rev': 'השירות יינתן רק ב-2027. בבסיס מצטבר אין עדיין הכנסה.', 'ca': 'המזומן כבר נספר בקופה. כאן רושמים את החוב למנויים.'},
        'שכר עורכים ומקליטים': {k: 'מי מייצר את הפודקאסטים שנמכרים? השכר שלו הוא חלק מעלות המכירות.' for k in ('ga', 'sell')}, 'פרמיה על מניות': {'rev': 'השקעת בעלים אינה הכנסה.'}, 'הוצאות לשלם': {k: 'השם מטעה: ההוצאה כבר נרשמה, וכאן רשום החוב שנשאר.' for k in ('ga', 'sell', 'fin', 'cogs')},
        'תשלומי הלוואה ב-2027': {'ncl': 'מתי משלמים? בתוך שנה.', 'fin': 'זו קרן, לא ריבית. החזר קרן אינו הוצאה.'}, 'הלוואה, לפירעון ב-2029': {'cl': 'הפירעון בעוד יותר משנה.'}, 'ציוד הקלטה': {'ca': 'הציוד לא נועד למכירה, והוא משרת שנים.'}}
_HN = lambda k: ('זו הוצאה של השנה. מה התפקיד שלה: לייצר את מה שנמכר, למכור, לנהל את העסק, או לשלם על הלוואה?' if k in ('cogs', 'sell', 'ga', 'fin')
                 else 'מי נתן את הכסף: הבעלים, או מישהו שצריך להחזיר לו?' if k == 'eq' else 'שאלו: זה קרה במהלך השנה, או קיים בסופה? ואם הוא קיים, בתוך שנה או אחריה?')
BOARD('f2', 2, 'לוח המיון: תשע עשרה יתרות, עשר קבוצות',
      dict(mode='sort', sty=_sty, merge=_mg2, miss='I15', sections=_secs, items=[dict(lab=f'A{i + 2}', src=f'B{i + 2}', to=x[2], why=x[3], pk=PK(*x[4]), no=_NO2.get(x[0]), hint=_HN(x[2])) for i, x in enumerate(_I2)],
           start='בוחרים יתרה מהרשימה, ולוחצים על הקבוצה שלה (או גוררים). הסיכומים נכונים רק כשכל היתרות במקומן.',
           done='רווח נקי 95,480. הנכסים 380,000, ובצד השני רשומים רק 280,000. מה חסר, ואיך קוראים לו? בשקף הבא מחלצים.'),
      dict(data=_d, sol=_sol, text=_txt, widths=[160, 66, 108, 156, 76, 172, 76, 212, 76], head=[1], sty=_sty, merge=_mg2, look={'F2': GRP['as'], 'F7': GRP['as'], 'H2': GRP['li'], 'H8': GRP['li'], 'H12': GRP['eq']}, tot=[a for a in _tot if a[0] in 'DFH'], fmt={**{f'B{r}': 'num0' for r in range(2, 21)}, **{f'E{r}': 'acc0' for r in range(2, 16)}, **{f'{c}{r}': 'num0' for c in 'GI' for r in range(2, 18)}},
           x='שאלה 2א: מיון היתרות', task='מיינו כל יתרה לקבוצה שלה. הוצאות בדוח רווח והפסד: במינוס.', qtext=STO2[0]))

_f2v = xl_eval({k: v for k, v in _d.items()}, _sol)
_nm = {**_d, **_txt}
_d = {'A1': 'דוח רווח והפסד 2026', 'B1': 'ש״ח', 'C1': '% ממכירות', 'D1': 'נכסים, 31.12.2026', 'E1': 'ש״ח', 'F1': '% נכסים', 'G1': 'התחייבויות והון עצמי', 'H1': 'ש״ח', 'I1': '% נכסים', 'J1': 'עודפים ונזילות', 'K1': 'תוצאה'}
for r in range(2, 16): _d[f'A{r}'] = 'מסים על ההכנסה' if r == 14 else _nm[f'D{r}']; _d[f'B{r}'] = abs(round(_f2v[f'E{r}']))
for r in range(2, 18):
    for a, b, x, y in (('F', 'G', 'D', 'E'), ('H', 'I', 'G', 'H')):
        if _nm.get(f'{a}{r}'): _d[f'{x}{r}'] = _nm[f'{a}{r}']
        if isinstance(_f2v.get(f'{b}{r}'), (int, float)): _d[f'{y}{r}'] = round(_f2v[f'{b}{r}'])
_d.update({'G15': 'עודפים, סוף השנה', 'J2': 'עודפים', 'J3': 'עודפים, סוף השנה', 'J4': 'פחות: רווח נקי השנה', 'J5': 'ועוד: דיבידנד שחולק', 'K5': 0, 'J6': 'עודפים, תחילת השנה', 'J8': 'יחסי נזילות', 'J9': 'יחס שוטף', 'J10': 'יחס מהיר', 'J11': 'יחס מזומן'})
_AR, _LR = (3, 4, 5, 6, 8, 9, 10, 17), (3, 4, 5, 6, 7, 9, 10, 11, 13, 14, 15, 16, 17)   # the rows with an amount, on each side
assert _d['B11'] == 136400 and _d['B15'] == 95480 and _d['E17'] == 380000 and _d['H11'] == 190000 and _d['H7'] == 100000, _d
_s = {'H15': '=E17-H11-H13-H14', 'H16': '=SUM(H13:H15)', 'H17': '=H11+H16', 'K3': '=H15', 'K4': '=B15', 'K6': '=K3-K4+K5', **{f'C{r}': f'=B{r}/B$2' for r in range(2, 16)}, **{f'F{r}': f'=E{r}/E$17' for r in _AR}, **{f'I{r}': f'=H{r}/E$17' for r in _LR}, 'K9': '=E6/H7', 'K10': '=(E3+E4)/H7', 'K11': '=E3/H7'}
_pick = lambda *k: {x: _s[x] for x in k}
_cr = lambda c, *R: _pick(*[f'{c}{r}' for r in R])
BIG('x2', 2, 'מהמיון לניתוח: העודפים, האחוזים והיחסים', 'הדוחות עברו מלוח המיון, באותן שורות. ההוצאות רשומות כאן בלי מינוס, כדי לחשב מהן אחוזים.', _d, _s, [150, 62, 76, 146, 62, 68, 176, 62, 68, 146, 60], [1], [
    dict(cells=_cr('H', 15, 16, 17), note='נכסים הם התחייבויות ועוד הון עצמי. 380,000 נכסים, פחות 190,000 התחייבויות, פחות 90,000 הון מניות ופרמיה: עודפים 100,000. עכשיו גם סך ההתחייבויות וההון הוא 380,000.', sel='H15'),
    dict(cells=_cr('K', 3, 4, 6), note='העודפים גדלו השנה ברווח הנקי, ודיבידנד לא חולק. לכן בתחילת השנה היו רק 4,520: השנה הראשונה כמעט לא הרוויחה.', sel='K6'),
    dict(cells=_cr('C', 2, 3, 4), note='כאן שואלים לאן הלך כל שקל של מכירות. לכן מחלקים כל שורה במכירות, B2.'),
    dict(cells=_cr('C', *range(5, 12)), note='גוררים עד סוף הדוח. המכירה והשיווק לוקחים 12 אגורות מכל שקל, וההנהלה 26.'),
    dict(cells=_cr('C', 12, 13, 14, 15), note='מכל 100 ש״ח של פרסומות נשארו כ-15.4 לבעלים.'),
    dict(cells=_cr('F', *_AR), note='במאזן שואלים מה החלק של כל נכס בסך הנכסים. לכן מחלקים ב-E17. יותר ממחצית הנכסים שוטפים.'),
    dict(cells=_cr('I', *_LR), note='אותו בסיס גם בצד המקורות. סך ההתחייבויות 50%, וסך ההון העצמי 50%: מחצית מהנכסים מימנו נושים, ומחצית בעלים.', sel='I11'),
    dict(cells=_cr('K', 9, 10, 11), note='נכסים שוטפים 200,000 חלקי התחייבויות שוטפות 100,000: יחס שוטף 2.00. בלי המלאי 1.60, ורק במזומן 0.58.')],
    pk=[(3, 't-7', 'חילוץ מהזהות'), (4, 'k-ver', 'ניתוח אנכי')], signMsg='הסימן הפוך. עודפים בתחילת השנה: היתרה בסוף השנה פחות הרווח הנקי.',
    traps={'H15': [('=B15', 'זה הרווח של 2026 בלבד. זו השנה השנייה, והעודפים כוללים גם את השנה הראשונה.'), ('=E17-H11', 'זה כל ההון העצמי. מפחיתים גם את הון המניות ואת הפרמיה.')], 'F3': [('=E3/B2', 'חילקתם במכירות. במאזן הבסיס הוא סך הנכסים, E17.')], 'K10': [('=E6/H7', 'ביחס המהיר המלאי אינו נכלל.')]},
    fmt={**{f'{c}{r}': 'num0' for c in 'BEH' for r in range(2, 18)}, **{f'{c}{r}': 'pct1' for c in 'CFI' for r in range(2, 18)}, **{f'K{r}': 'num0' for r in range(3, 7)}, **{f'K{r}': 'num2' for r in (9, 10, 11)}},
    sty={**_H(*[f'{c}1' for c in 'ABCDEFGHIJK']), **_TT(*[f'{c}{r}' for c in 'AB' for r in (4, 7, 10, 11, 13, 15)], *[f'{c}{r}' for c in 'DE' for r in (6, 10, 17)], *[f'{c}{r}' for c in 'GH' for r in (7, 10, 11, 16, 17)], 'J6')}, asks={1: 'הנכסים 380,000. בצד השני רשומים 190,000 התחייבויות ו-90,000 הון מניות ופרמיה. מה חסר, וכמה?', 2: 'העודפים בסוף השנה 100,000, והרווח של 2026 הוא 95,480. למה הם לא שווים?', 6: 'לפני שמחשבים: מה גדול יותר, הנכסים השוטפים או הלא שוטפים? ומה זה אומר על עסק כזה?'}, xtitle='שאלה 2ב: אחוזים, מבנה ויחסים',
    hints=['נכסים = התחייבויות ועוד הון עצמי. מה חסר?', 'עודפים בסוף = עודפים בהתחלה ועוד הרווח הנקי, פחות דיבידנד.', 'קובעים את שורת הבסיס עם $ לפני השורה, וגוררים למטה.'])
LOOK8(merge=[('D2', 'F2'), ('D7', 'F7'), ('G2', 'I2'), ('G8', 'I8'), ('G12', 'I12'), ('J2', 'K2'), ('J8', 'K8')], look={'D2': GRP['as'], 'D7': GRP['as'], 'G2': GRP['li'], 'G8': GRP['li'], 'G12': GRP['eq'], 'J2': GRP['eq'], 'J8': '#e6defd'},
      tot=['A4', 'A7', 'A10', 'A11', 'A13', 'A15', 'D6', 'D10', 'D17', 'G7', 'G10', 'G11', 'G16', 'G17', 'J6'])

# ================================================================= question 3
opener(4, 'שאלה 3: שנה מול שנה', 'המכירות עלו ברבע. למה הקופה כמעט ריקה?', ['ניתוח אופקי ואנכי', 'מבנה המאזן ושלושה יחסים, לשתי שנים', 'שלוש פעולות, והשפעתן על היחסים'], 30, art=('bank', 'השוואה'))
STO3 = ['״אולפני צליל״ מפיקים תסכיתים ומוכרים ציוד הקלטה. הנתונים באלפי ש״ח. במהלך 2027 חולקו לבעלים 168. המנכ״ל כתב להם: ״המכירות עלו ב-25%, שנה מצוינת״.']
_IS = [('מכירות', 1200, 1500), ('עלות המכירות', 480, 690), ('רווח גולמי', 720, 810), ('הוצאות תפעוליות', 420, 480), ('רווח תפעולי', 300, 330), ('הוצאות מימון', 30, 60), ('רווח לפני מסים', 270, 270), ('מסים על ההכנסה', 62, 62), ('רווח נקי', 208, 208)]
_BA = [('נכסים שוטפים',), ('מזומן', 150, 40), ('לקוחות', 250, 480), ('מלאי', 200, 320), ('סך נכסים שוטפים', 600, 840), ('נכסים לא שוטפים',), ('ציוד', 600, 660), ('סך נכסים לא שוטפים', 600, 660), ('סך הנכסים', 1200, 1500)]
_BL = [('התחייבויות שוטפות',), ('ספקים', 180, 300), ('הלוואות לזמן קצר', 120, 260), ('סך התחייבויות שוטפות', 300, 560), ('התחייבויות לא שוטפות',), ('הלוואה לזמן ארוך', 300, 300), ('סך התחייבויות לא שוטפות', 300, 300), ('סך ההתחייבויות', 600, 860),
       ('הון עצמי',), ('הון מניות ופרמיה', 100, 100), ('עודפים', 500, 540), ('סך הון עצמי', 600, 640), ('סך התחייבויות והון עצמי', 1200, 1500)]
for k in (1, 2):
    assert _BA[4][k] == sum(x[k] for x in _BA[1:4]) and _BA[8][k] == _BA[4][k] + _BA[7][k] == _BL[12][k] and _BL[3][k] == _BL[1][k] + _BL[2][k] and _BL[7][k] == _BL[3][k] + _BL[6][k] and _BL[11][k] == _BL[9][k] + _BL[10][k] and _BL[12][k] == _BL[7][k] + _BL[11][k]
assert _BL[10][2] == _BL[10][1] + 208 - 168
def _bs2():
    """The balance sheet of the question: the assets on the right, liabilities and equity on the left, a heading and a subtotal for every group, the two totals on one line."""
    R = _BA[:-1] + [None] * (len(_BL) - len(_BA)) + [_BA[-1]]; o = ''
    def side(x, k):
        if x is None: return '<td colspan="3" class="e9"></td>'
        c = 'eq' if k == 'li' and x[0] == 'הון עצמי' else k
        if len(x) == 1: return f'<td colspan="3" class="h9" style="background:{GRP[c]}">{TX(x[0])}</td>'.replace('h9"', 'h9 b9"' if k == 'li' else 'h9"', 1)
        b = ' t9' if x[0].startswith('סך') else ''
        return f'<td class="l9{b}{" b9" if k == "li" else ""}">{TX(x[0])}</td>' + ''.join(f'<td class="m9{b}">{TX(f"{v:,}")}</td>' for v in x[1:])
    for a, l in zip(R, _BL): o += '<tr>' + side(a, 'as') + side(l, 'li') + '</tr>'
    h = '<th>{}</th><th>2026</th><th>2027</th>'
    return '<table class="tbl dt8 bs2">' + '<tr>' + h.format(TX('נכסים, 31.12')) + h.format(TX('התחייבויות והון, 31.12')) + '</tr>' + o + '</table>'
_tb = lambda h, L: DT([h, '2026', '2027'], [(a, f'{x:,}', f'{y:,}') for a, x, y in L], 'tt')
QSH(3, 'שנה מול שנה', 'שני דוחות, שתי שנים', STO3, '<div class="two8">' + _tb('רווח והפסד', _IS) + _bs2() + '</div>',
    [('ניתוח אופקי ואנכי של דוח רווח והפסד.', 6), ('ניתוח אופקי ומבנה המאזן, לשתי השנים.', 5), ('יחס שוטף, יחס מהיר ויחס מזומן, לשתי השנים.', 5), ('איך משפיעה כל פעולה על יחס שוטף ועל יחס מזומן: תשלום כל הקופה, 40, לספקים; גביית 200 מהלקוחות; גביית 200 ופירעון הלוואות קצרות באותו סכום.', 4)], 35)
TRP3 = {}
def _two(L, base, ttl, b):
    d = {'A1': ttl, 'B1': 'שנת 2026', 'C1': 'שנת 2027', 'D1': 'שינוי', 'E1': 'שינוי ב-%', 'F1': f'{b}, 2026', 'G1': f'{b}, 2027'}
    s = {}
    for i, (a, *v) in enumerate(L):
        r = i + 2; d[f'A{r}'] = a
        if not v: continue   # the heading of a group
        d[f'B{r}'], d[f'C{r}'] = v
        s.update({f'D{r}': f'=C{r}-B{r}', f'E{r}': f'=D{r}/B{r}', f'F{r}': f'=B{r}/B${base}', f'G{r}': f'=C{r}/C${base}'})
    f = {**{f'{c}{r}': 'num0' for c in 'BC' for r in range(2, len(L) + 2)}, **{f'D{r}': 'acc0' for r in range(2, len(L) + 2)}, **{f'{c}{r}': 'pct1' for c in 'EFG' for r in range(2, len(L) + 2)}}
    R = [i + 2 for i, x in enumerate(L) if len(x) > 1]; r0 = R[0]; tr = {}
    for r in R[1:]:
        for c, s_ in (('F', 'B'), ('G', 'C')): tr[f'{c}{r}'] = [(f'={s_}{r}/{s_}{base + r - r0}', f'הבסיס זז בגרירה, משורה {base} לשורה {base + r - r0}. קבעו אותו בסימן $ לפני מספר השורה.')]
    for r in R: tr.setdefault(f'G{r}', []).append((f'=C{r}/B${base}', 'את 2027 מחלקים בבסיס של 2027, עמודה C.'))
    for i, x in enumerate(L):
        if len(x) > 1 and x[1] != x[2]: tr[f'E{i + 2}'] = [(f'=D{i + 2}/C{i + 2}', 'מחלקים בשנה הקודמת, 2026.')]
    TRP3.clear(); TRP3.update(tr)
    return d, s, f
_d, _s, _f = _two(_IS, 2, 'רווח והפסד, אלפי ש״ח', '% מהמכירות')
_rng = lambda c, a, b: {f'{c}{r}': _s[f'{c}{r}'] for r in range(a, b + 1) if f'{c}{r}' in _s}
BIG('x3a', 3, 'דוח רווח והפסד: שינוי, ואחוז מהמכירות', 'בכל שורה: השינוי בש״ח, השינוי באחוזים מול 2026, והאחוז מהמכירות של אותה שנה.', _d, _s, [210, 104, 104, 110, 120, 150, 150], [1], [
    dict(cells={**_rng('D', 2, 2), **_rng('E', 2, 2)}, note='המכירות עלו ב-300, שהם 25% מהמכירות של 2026. מחלקים תמיד בשנה הקודמת.'),
    dict(cells={**_rng('D', 3, 5), **_rng('E', 3, 5)}, note='העלות עלתה ב-43.8%, הרבה יותר מהמכירות. לכן הרווח הגולמי עלה ב-12.5% בלבד.'),
    dict(cells={**_rng('D', 6, 10), **_rng('E', 6, 10)}, note='300 של מכירות נוספות: 210 הלכו לעלות המכירות, 60 להוצאות התפעוליות ו-30 לריבית. לרווח לא נשאר דבר.'),
    dict(cells=_rng('F', 2, 10), note='ב-2026 נשארו 17.3 אגורות מכל שקל של מכירות.'),
    dict(cells=_rng('G', 2, 10), note='ב-2027 נשארו 13.9. עלות המכירות לקחה 6 אגורות יותר מכל שקל, והריבית 1.5 יותר. ההוצאות התפעוליות והמס לקחו יחד כ-4 פחות.')],
    pk=[(4, 'k-hor', 'ניתוח אופקי'), (4, 'k-ver', 'ניתוח אנכי')], signMsg='הסימן הפוך. השינוי הוא 2027 פחות 2026.', traps=dict(TRP3), partial=['D2', 'E2', 'F2', 'G2'],
    fmt=_f, sty={**_H(*[f'{c}1' for c in 'ABCDEFG']), **_TT(*[f'{c}{r}' for c in 'ABC' for r in (4, 6, 8, 10)])}, asks={2: ('המכירות עלו ב-25%, ועלות המכירות עלתה מ-480 ל-690. הרווח הגולמי יעלה ביותר מ-25% או בפחות?', ['ביותר מ-25%', 'בפחות מ-25%'], 1), 3: ('המכירות גדלו ב-300. הרווח הנקי:', ['יעלה', 'יירד', 'לא ישתנה'], 2)}, xtitle='שאלה 3א: רווח והפסד',
    hints=['שינוי באחוזים: השינוי חלקי השנה הקודמת.', 'באחוז מהמכירות כל שנה מחולקת במכירות שלה.'])
_d, _s, _f = _two(_BA, 10, 'נכסים, אלפי ש״ח', '% מהנכסים')
_mT = lambda rows, hs, tot, z='G': dict(merge=[(f'A{r}', f'{z}{r}') for r in hs], look={f'A{r}': GRP[k] for r, k in hs.items()}, tot=[f'A{r}' for r in tot])
BIG('x3b', 3, 'הנכסים: לאן הלך הכסף?', 'בכל שורה: השינוי בש״ח, השינוי באחוזים, והאחוז מסך הנכסים של אותה שנה.', _d, _s, [210, 104, 104, 110, 120, 150, 150], [1], [
    dict(cells={**_rng('D', 3, 6), **_rng('E', 3, 6)}, note='המזומן ירד ב-110. הלקוחות והמלאי גדלו יחד ב-350: מכרנו ועוד לא גבינו, וקנינו סחורה שעוד לא נמכרה.'),
    dict(cells={**_rng('D', 8, 10), **_rng('E', 8, 10)}, note='סך הנכסים גדל ב-300, כמו המכירות: 25%.'),
    dict(cells=_rng('F', 3, 10), note='ב-2026 המזומן היה 12.5% מהנכסים. הבסיס הוא סך הנכסים של אותה שנה, שורה 10.'),
    dict(cells=_rng('G', 3, 10), note='ב-2027 המזומן הוא 2.7% בלבד, והלקוחות לבדם 32%.')],
    pk=[(4, 'k-hor', 'ניתוח אופקי'), (4, 'k-bs', 'מבנה המאזן')], signMsg='הסימן הפוך. השינוי הוא 2027 פחות 2026.', traps=dict(TRP3), partial=['D3', 'E3', 'F3', 'G3'],
    fmt=_f, sty={**_H(*[f'{c}1' for c in 'ABCDEFG']), **_TT(*[f'{c}{r}' for c in 'ABC' for r in (6, 9, 10)])}, asks={1: ('המכירות עלו ב-25%. איזה נכס שוטף גדל הכי הרבה באחוזים?', ['מזומן', 'לקוחות', 'מלאי'], 1)}, xtitle='שאלה 3ב: הנכסים',
    hints=['הבסיס במאזן הוא סך הנכסים: שורה 10.', 'הסימן $ לפני מספר השורה שומר על הבסיס בגרירה.'])
LOOK8(**_mT(10, {2: 'as', 7: 'as'}, (6, 9, 10)))
_d, _s, _f = _two(_BL, 14, 'התחייבויות והון, אלפי ש״ח', '% מהנכסים')
BIG('x3e', 3, 'התחייבויות והון: מי מימן את הגידול?', 'אותם ארבעה חישובים, בצד השני של המאזן. סך ההתחייבויות וההון שווה לסך הנכסים, ולכן הוא הבסיס כאן.', _d, _s, [226, 100, 100, 110, 120, 148, 148], [1], [
    dict(cells={**_rng('D', 3, 5), **_rng('E', 3, 5)}, note='ההתחייבויות השוטפות עלו ב-260, שהם 86.7%: גם הספקים וגם הבנק נתנו יותר, ואת שניהם צריך להחזיר בתוך שנה.', sel='D5'),
    dict(cells={**_rng('D', 7, 9), **_rng('E', 7, 9)}, note='ההלוואה לזמן ארוך לא השתנתה. סך ההתחייבויות עלה מ-600 ל-860.'),
    dict(cells={**_rng('D', 11, 14), **_rng('E', 11, 14)}, note='העודפים: 500 בתחילת השנה, ועוד רווח נקי 208, פחות 168 שחולקו לבעלים: 540. לכן ההון העצמי גדל ב-40 בלבד.', sel='D12'),
    dict(cells=_rng('F', 3, 14), note='ב-2026 סך ההתחייבויות היה 50% מהנכסים, וההון העצמי 50%.', sel='F9'),
    dict(cells=_rng('G', 3, 14), note='ב-2027 סך ההתחייבויות כבר 57.3% מהנכסים: 860 חלקי 1,500. השוטפות לבדן 37.3%.', sel='G9')],
    pk=[(4, 'k-hor', 'ניתוח אופקי'), (4, 'k-bs', 'מבנה המאזן')], signMsg='הסימן הפוך. השינוי הוא 2027 פחות 2026.', traps=dict(TRP3), partial=['D3', 'E3', 'F3', 'G3'],
    fmt=_f, sty={**_H(*[f'{c}1' for c in 'ABCDEFG']), **_TT(*[f'{c}{r}' for c in 'ABC' for r in (5, 8, 9, 13, 14)])}, asks={3: 'הרווח הנקי 208, וההון העצמי גדל ב-40 בלבד. לאן הלכו 168?'}, xtitle='שאלה 3ב: התחייבויות והון',
    hints=['הבסיס הוא סך ההתחייבויות וההון: שורה 14. הוא שווה לסך הנכסים.', 'הסימן $ לפני מספר השורה שומר על הבסיס בגרירה.'])
LOOK8(**_mT(14, {2: 'li', 6: 'li', 10: 'eq'}, (5, 8, 9, 13, 14)))
# the board of the ratios: the whole balance sheet, both sides, and beside it the six calculations
_d = {'A1': 'נכסים, אלפי ש״ח', 'B1': 'שנת 2026', 'C1': 'שנת 2027', 'D1': 'התחייבויות והון', 'E1': 'שנת 2026', 'F1': 'שנת 2027'}
_mg3, _lk3, _tt3, _sr3 = [], {}, [], []
for L, c0, k in ((_BA, 'A', 'as'), (_BL, 'D', 'li')):
    c1, c2 = chr(ord(c0) + 1), chr(ord(c0) + 2)
    for i, (a, *v) in enumerate(L):
        r = 14 if a == 'סך הנכסים' else i + 2; _d[f'{c0}{r}'] = a
        if not v: _mg3.append((f'{c0}{r}', f'{c2}{r}')); _lk3[f'{c0}{r}'] = GRP['eq' if a == 'הון עצמי' else k]; continue
        _d[f'{c1}{r}'], _d[f'{c2}{r}'] = v; _sr3 += [f'{c1}{r}', f'{c2}{r}']
        if a.startswith('סך'): _tt3 += [f'{c0}{r}', f'{c1}{r}', f'{c2}{r}']
_d.update({'H1': 'היחס', 'I1': 'מונה', 'J1': 'מכנה', 'K1': 'תוצאה'})
_R3 = [(2, 'יחס שוטף 2026', ['B6'], ['E5']), (3, 'יחס שוטף 2027', ['C6'], ['F5']), (4, 'יחס מהיר 2026', ['B3', 'B4'], ['E5']), (5, 'יחס מהיר 2027', ['C3', 'C4'], ['F5']), (6, 'יחס מזומן 2026', ['B3'], ['E5']), (7, 'יחס מזומן 2027', ['C3'], ['F5'])]
_W3 = {2: 'כל הנכסים השוטפים, משורת הסיכום.', 3: 'אותו חישוב, בעמודה של 2027.', 4: 'מזומן ולקוחות, בלי המלאי.', 5: 'גם ב-2027 בלי המלאי.', 6: 'רק המזומן.', 7: 'רק 40 בקופה.'}
_st, _sol = [], {}
for r, nm, nu, de in _R3:
    _d[f'H{r}'] = nm; pk = PK(5, 's-cr-def') if r < 4 else PK(5, 's-q-def'); ya, yl = ('B', 'E') if nm.endswith('2026') else ('C', 'F'); yr = nm[-4:]; prev = {3: '2.00', 5: '1.33', 7: '0.50'}.get(r)
    base = {a: f'זו עמודה של השנה השנייה. כאן מחשבים את {yr}.' for a in _sr3 if a[0] not in (ya, yl)}
    no = {**base, **{a: 'זה צד המקורות: מי נתן את הכסף. במונה עומדים נכסים.' for a in _sr3 if a[0] == yl}}
    if 'שוטף' in nm: no.update({f'{ya}{k}': 'זה רק חלק מהנכסים השוטפים. יש שורה שמסכמת את כולם.' for k in (3, 4, 5)})
    else: no[f'{ya}5'] = 'המלאי צריך קודם להימכר. ביחס הזה הוא לא נכנס.'; no[f'{ya}6'] = 'הסכום הזה כולל את המלאי.'
    if 'מזומן' in nm: no[f'{ya}4'] = 'הלקוחות עוד לא שילמו. כאן נספר רק מה שבקופה.'
    no.update({f'{ya}8': 'הציוד לא נועד למכירה. הוא לא ישלם חובות השנה.', f'{ya}9': 'נכסים לא שוטפים לא ישלמו חובות השנה.', f'{ya}14': 'הסכום הזה כולל גם את הציוד, והוא לא ישלם חובות השנה.'})
    guess = {3: 'גבוה או נמוך מ-2.00? שערו, ואז: ', 5: 'מעל 1 או מתחת? שערו, ואז: ', 7: 'כמה אגורות בקופה מול כל שקל של חוב? שערו, ואז: '}.get(r, '')
    _st.append(dict(cell=f'I{r}', srcs=nu, ask=f'<b>{nm}</b>. ' + guess + ('אילו נכסים במונה? (שני סכומים, אחד אחרי השני)' if len(nu) > 1 else 'מה במונה? (סכום אחד)'), why=_W3[r], hint='מי מהנכסים אמור לשלם את חובות השנה, לפי היחס הזה?', pk=pk, no=no))
    nd = {**base, **{a: 'זה נכס. במכנה עומד מה שצריך לשלם בתוך שנה.' for a in _sr3 if a[0] == ya}}
    nd.update({f'{yl}3': 'הספקים הם רק חלק מהחובות השוטפים.', f'{yl}4': 'ההלוואות הן רק חלק מהחובות השוטפים.', f'{yl}7': 'ההלוואה לזמן ארוך לא נפרעת השנה.', f'{yl}8': 'התחייבויות לא שוטפות לא נפרעות השנה.', f'{yl}9': 'הסכום הזה כולל גם הלוואה שלא נפרעת השנה.', f'{yl}14': 'הסכום הזה כולל גם את ההון העצמי, והוא לא חוב.',
               **{f'{yl}{k}': 'הון עצמי שייך לבעלים. הוא לא חוב שמשלמים השנה.' for k in (11, 12, 13)}})
    _st.append(dict(cell=f'J{r}', srcs=de, ask=f'<b>{nm}</b>. מה במכנה?', why='המכנה זהה בשלושת היחסים: סך ההתחייבויות השוטפות.', hint='מה צריך לשלם בתוך שנה?', pk=pk, no=nd, then={f'K{r}': f'=I{r}/J{r}'}, res=f'K{r}', **{'from': [f'I{r}', f'J{r}']}))
    _sol.update({f'I{r}': '=' + '+'.join(nu), f'J{r}': '=' + '+'.join(de), f'K{r}': f'=I{r}/J{r}'})
_ftb = {**{a: 'num0' for a in _sr3}, **{f'{c}{r}': 'num0' for c in 'IJ' for r in range(2, 8)}, **{f'K{r}': 'num2' for r in range(2, 8)}}
_sb = {**_H(*[f'{c}1' for c in 'ABCDEFHIJK']), **_TT(*_tt3), **{a: {'b': True, 'fill': c} for a, c in _lk3.items()}, **{f'H{r}': {'b': True, 'fill': '#eaf6f4' if r % 2 == 0 else '#fff3e6'} for r in range(2, 8)}}
BOARD('f3', 3, 'לוח היחסים: מהמאזן אל המונה והמכנה',
      dict(mode='ratio', steps=_st, sty=_sb, src=_sr3, merge=_mg3, start='לוחצים על הסכום במאזן, והוא עובר למונה או למכנה. כששניהם מלאים, היחס מחושב.',
           done='שוטף: 2.00 ואז 1.50. מהיר: 1.33 ואז 0.93. מזומן: 0.50 ואז 0.07. שלושתם ירדו, והמזומן הכי הרבה.'),
      dict(data=_d, sol=_sol, widths=[172, 74, 74, 204, 74, 74, 14, 136, 102, 102, 84], head=[1], fmt=_ftb, merge=_mg3, look=_lk3, tot=[a for a in _tt3 if a[0] in 'AD'], x='שאלה 3ג: שלושת היחסים', task='לכל יחס: מונה, מכנה ותוצאה, לשתי השנים.', qtext=STO3[0]))
_d = {'A1': '31.12.2027, אלפי ש״ח', 'B1': 'היום', 'C1': 'א. תשלום לספקים', 'D1': 'ב. גבייה מלקוחות', 'E1': 'ג. גבייה, ופירעון', 'A2': 'מזומן', 'B2': 40, 'A3': 'לקוחות', 'B3': 480, 'A4': 'מלאי', 'B4': 320, 'A5': 'ספקים', 'B5': 300, 'A6': 'הלוואות לזמן קצר', 'B6': 260,
      'A7': 'נכסים שוטפים', 'A8': 'התחייבויות שוטפות', 'A9': 'יחס שוטף', 'A10': 'יחס מזומן', 'A12': 'סכום התשלום לספקים', 'B12': 40, 'A13': 'סכום הגבייה מלקוחות', 'B13': 200}
_s = {'C2': '=B2-B12', 'C3': '=B3', 'C4': '=B4', 'C5': '=B5-B12', 'C6': '=B6', 'D2': '=B2+B13', 'D3': '=B3-B13', 'D4': '=B4', 'D5': '=B5', 'D6': '=B6', 'E2': '=D2-B13', 'E3': '=D3', 'E4': '=D4', 'E5': '=D5', 'E6': '=D6-B13',
      **{f'{c}7': f'=SUM({c}2:{c}4)' for c in 'BCDE'}, **{f'{c}8': f'={c}5+{c}6' for c in 'BCDE'}, **{f'{c}9': f'={c}7/{c}8' for c in 'BCDE'}, **{f'{c}10': f'={c}2/{c}8' for c in 'BCDE'}}
_col = lambda c, a, b: {f'{c}{r}': _s[f'{c}{r}'] for r in range(a, b + 1)}
BIG('x3c', 3, 'שלוש פעולות: איזו באמת משפרת?', 'השלימו כל עמודה אחרי הפעולה: א. משלמים לספקים את כל הקופה. ב. גובים 200 מהלקוחות. ג. גובים 200, ופורעים בהם הלוואות.', _d, _s, [220, 130, 190, 160, 190], [1], [
    dict(cells=_col('B', 7, 10), note='נקודת המוצא: 1.50, ורק 7 אגורות במזומן על כל שקל של חוב.'),
    dict(cells=_col('C', 2, 6), note='המזומן והספקים יורדים באותו סכום.'),
    dict(cells=_col('C', 7, 10), note='40 הם פחות מ-5% מהנכסים השוטפים (840), אבל יותר מ-7% מהחוב (560). החוב קטן בשיעור גדול יותר, ולכן היחס עלה ל-1.54. הקופה ריקה: זה קישוט חלונות.'),
    dict(cells=_col('D', 2, 6), note='לקוחות הופכים למזומן. סך הנכסים השוטפים לא משתנה.'),
    dict(cells=_col('D', 7, 10), note='היחס השוטף נשאר 1.50, אבל יחס המזומן קפץ ל-0.43. היחס השוטף לא רואה את השיפור.'),
    dict(cells=_col('E', 2, 6), note='הכסף שנגבה פורע הלוואות: המזומן חוזר ל-40.'),
    dict(cells=_col('E', 7, 10), note='היחס עלה ל-1.78 בגלל הפירעון, כמו בפעולה א. ההבדל: הכסף בא מהלקוחות ולא מהקופה, והחוב לבנק והריבית קטנו.')],
    fmt={**{f'{c}{r}': 'num0' for c in 'BCDE' for r in range(2, 9)}, **{f'{c}{r}': 'num2' for c in 'BCDE' for r in (9, 10)}, 'B12': 'num0', 'B13': 'num0'}, sty={**_H(*[f'{c}1' for c in 'ABCDE']), **_TT('A7', 'A8', 'A9', 'A10'), 'B12': {'fill': '#ffe9b8', 'b': True}, 'B13': {'fill': '#ffe9b8', 'b': True}}, asks={3: ('משלמים לספקים את כל הקופה, 40. היחס השוטף, שהוא 1.50:', ['יעלה', 'יירד', 'לא ישתנה'], 0), 5: ('גובים 200 מהלקוחות. איזה יחס ישתנה?', ['רק השוטף', 'רק המזומן', 'שניהם'], 1), 6: 'גובים 200 ופורעים בהם הלוואות. במה זה שונה מפעולה א?'}, xtitle='שאלה 3ד: שלוש פעולות',
    hints=['כל פעולה משנה שני מקומות באותו סכום.', 'תשלום חוב מהקופה מקטין את המונה ואת המכנה באותו סכום.'],
    pk=[(5, 's-dress', 'קישוט חלונות'), (5, 's-cr-def', 'יחס שוטף')], signMsg='הסימן הפוך. בודקים מה גדל ומה קטן בפעולה הזו.',
    done='עכשיו שנו את B12 או את B13 וקראו את שורות 9 ו-10. ״בדיקה״ מתאימה רק לסכומים המקוריים, 40 ו-200: החזירו אותם לפני הלחיצה. ״איפוס״ מוחק גם את הפתרון.',
    traps={'D3': [('=B3', 'הלקוחות שילמו 200, ולכן היתרה שלהם קטנה.')], 'E2': [('=D2', 'הכסף שנגבה פרע הלוואות, ולכן הוא יצא מהקופה.')]})

# ================================================================= question 4
opener(5, 'שאלה 4: כמה באמת ייגבה', 'היחס השוטף 1.30. האם יהיה ממה לשלם?', ['לוח הגיול: כל חשבונית לפי גיל החוב', 'אחוזי גבייה ויחס שוטף מציאותי', 'ימי לקוחות, ומה מותר לפי החוק'], 25, art=('bank', 'גבייה'))
_I4 = [('משרד ממשלתי, צפון', 'ממשלה', 20, 60, 'b1'), ('רשת אופנה', 'פרטי', 40, 45, 'b2'), ('עיריית נוף', 'רשות מקומית', 55, 80, 'b2'), ('חברת ביטוח', 'פרטי', 75, 50, 'b3'), ('סטארט-אפ ״זום אין״', 'פרטי', 130, 30, 'b4'), ('משרד ממשלתי, דרום', 'ממשלה', 50, 40, 'b2'), ('רשת מזון', 'פרטי', 15, 70, 'b1'), ('מועצה אזורית', 'רשות מקומית', 100, 25, 'b4'), ('חברת תיירות', 'פרטי', 28, 20, 'b1')]
assert sum(x[3] for x in _I4) == 420
STO4 = ['״מדיה ישרה״ היא משרד פרסום. ב-31.12.2027 הלקוחות חייבים לה 420 אלפי ש״ח, בתשע חשבוניות. הימים נספרים מסוף חודש החשבונית. עם הלקוחות הפרטיים לא סוכם מועד אחר. אחוזי הגבייה והמימוש הם לחודשיים הקרובים.']
QSH(4, 'כמה באמת ייגבה', 'גיל החוב, אחוזי גבייה והחוק', STO4,
    '<div class="two8">' + DT(['הלקוח', 'סוג', 'ימים', 'אלפי ש״ח'], [(a, b, str(c), str(v)) for a, b, c, v, _ in _I4]) + '<div>' + DT(['גיל החוב', 'אחוז גבייה'], [('עד 30 יום', '96%'), ('31 עד 60', '90%'), ('61 עד 90', '70%'), ('מעל 90', '30%')])
    + DT(['נתון', 'אלפי ש״ח'], [('מזומן', '36'), ('מלאי ערכות מיתוג (אחוז מימוש 25%)', '90'), ('ספקים', '230'), ('הוצאות לשלם', '50'), ('הלוואות לזמן קצר', '140'), ('מכירות 2027', '1,752')]) + '</div></div>',
    [('מיינו את החשבוניות לפי גיל החוב, וסכמו כל קבוצה.', 4), ('חשבו כמה צפוי להיגבות, ואת אחוז הגבייה הממוצע.', 4), ('חשבו יחס שוטף, מהיר, מזומן ויחס שוטף מציאותי. כמה כסף חסר כדי לשלם את ההתחייבויות השוטפות?', 7), ('חשבו ימי לקוחות, ואיזה חלק מהחוב עבר את המועד שבחוק.', 5)], 30)
_B4 = {'b1': ('עד 30 יום', 'G', 2, '#17713c'), 'b2': ('31 עד 60 יום', 'I', 2, '#7d5a00'), 'b3': ('61 עד 90 יום', 'G', 8, '#b3470a'), 'b4': ('מעל 90 יום', 'I', 8, '#9c1c1c')}
_d = {'A1': 'הלקוח', 'B1': 'סוג', 'C1': 'ימים', 'D1': 'אלפי ש״ח', 'A11': 'סך הלקוחות', 'D11': '=SUM(D2:D10)', 'F12': 'סך הכול בקבוצות', 'G12': '=G5+I5+G11+I11'}
for i, x in enumerate(_I4): _d[f'A{i + 2}'] = x[0]; _d[f'B{i + 2}'] = x[1]; _d[f'C{i + 2}'] = x[2]; _d[f'D{i + 2}'] = x[3]
_secs, _sty = {}, {**_H('A1', 'B1', 'C1', 'D1'), **_TT('A11', 'D11', 'F12', 'G12')}
for k, (nm, col, r0, c) in _B4.items():
    nc = chr(ord(col) - 1); hr = r0 - 1; tr = r0 + 3
    _d[f'{nc}{hr}'] = nm; _d[f'{col}{hr}'] = 'אלפי ש״ח'; _d[f'{nc}{tr}'] = 'סך הקבוצה'; _d[f'{col}{tr}'] = f'=SUM({col}{r0}:{col}{r0 + 2})'
    area = [f'{x}{r}' for x in (nc, col) for r in range(hr, tr)]
    _secs[k] = dict(name=nm, slots=[[f'{nc}{r}', f'{col}{r}'] for r in range(r0, r0 + 3)], sg=1, col=c, area=area)
    for a in area: _sty[a] = {'fill': c + '12'}
    for x in (nc, col): _sty[f'{x}{hr}'] = {'b': True, 'fill': c}; _sty[f'{x}{tr}'] = {'b': True, 'fill': c + '26'}
_d['F6'] = ''; del _d['F6']
_sol, _txt, _nx = {}, {}, {k: 0 for k in _B4}
for i, x in enumerate(_I4):
    n_, a_ = _secs[x[4]]['slots'][_nx[x[4]]]; _nx[x[4]] += 1; _sol[a_] = f'=D{i + 2}'; _txt[n_] = x[0]
BOARD('f4', 4, 'לוח הגיול: כל חשבונית לפי גיל החוב',
      dict(mode='sort', sty=_sty, sections=_secs, items=[dict(lab=f'A{i + 2}', src=f'D{i + 2}', more=[f'B{i + 2}', f'C{i + 2}'], to=x[4], why=f'{x[2]} ימים: {_B4[x[4]][0]}.', pk=PK(6, 't-4'), hint=f'עברו {x[2]} ימים. בין אילו גבולות זה נמצא?') for i, x in enumerate(_I4)],
           start='בוחרים חשבונית, ולוחצים על הקבוצה לפי מספר הימים (או גוררים).', done='150, 165, 50 ו-55, יחד 420. בשלב הבא לכל קבוצה אחוז גבייה משלה.'),
      dict(data=_d, sol=_sol, text=_txt, widths=[176, 110, 62, 88, 30, 180, 96, 180, 96], head=[], fmt={**{f'D{r}': 'num0' for r in range(2, 12)}, **{f'{c}{r}': 'num0' for c in 'GI' for r in range(2, 13)}}, x='שאלה 4א: גיל החוב', task='מיינו את החשבוניות לפי מספר הימים, וסכמו כל קבוצה.', qtext=STO4[0]))
_d = {'A1': 'גיל החוב', 'B1': 'במאזן', 'C1': 'אחוז', 'D1': 'יגיע לקופה', 'A2': 'עד 30 יום', 'B2': 150, 'C2': '96%', 'A3': '31 עד 60', 'B3': 165, 'C3': '90%', 'A4': '61 עד 90', 'B4': 50, 'C4': '70%', 'A5': 'מעל 90', 'B5': 55, 'C5': '30%', 'A6': 'סך הלקוחות',
      'A8': 'נכסים שוטפים', 'B8': 'במאזן', 'C8': 'אחוז', 'D8': 'יגיע לקופה', 'A9': 'מזומן', 'B9': 36, 'C9': '100%', 'A10': 'לקוחות', 'A11': 'מלאי', 'B11': 90, 'C11': '25%', 'A12': 'סך הכול',
      'E1': 'נתונים', 'F1': 'אלפי ש״ח', 'E2': 'ספקים', 'F2': 230, 'E3': 'הוצאות לשלם', 'F3': 50, 'E4': 'הלוואות לזמן קצר', 'F4': 140, 'E5': 'התחייבויות שוטפות', 'E6': 'מכירות 2027', 'F6': 1752,
      'E8': 'תוצאות', 'F8': '', 'E9': 'יחס שוטף', 'E10': 'יחס מהיר', 'E11': 'יחס מזומן', 'E12': 'יחס שוטף מציאותי', 'E13': 'חסר לתשלום', 'E14': 'ימי לקוחות',
      'G1': 'חשבונית', 'H1': 'סוג', 'I1': 'ימים', 'J1': 'אלפי ש״ח', 'G11': 'עבר את המועד שבחוק', 'G12': 'חלק מהחוב'}
del _d['F8']
for i, x in enumerate(_I4): _d[f'G{i + 2}'] = x[0]; _d[f'H{i + 2}'] = x[1]; _d[f'I{i + 2}'] = x[2]; _d[f'J{i + 2}'] = x[3]
_d.update({'G14': 'בחוק, בימים: ממשלה 30, רשות מקומית 45, פרטי שלא סיכם אחרת 45'})
_s = {**{f'D{r}': f'=B{r}*C{r}' for r in range(2, 6)}, 'B6': '=SUM(B2:B5)', 'D6': '=SUM(D2:D5)', 'C6': '=D6/B6', 'D9': '=B9*C9', 'B10': '=B6', 'C10': '=C6', 'D10': '=B10*C10', 'D11': '=B11*C11', 'B12': '=SUM(B9:B11)', 'D12': '=SUM(D9:D11)',
      'F5': '=SUM(F2:F4)', 'F9': '=B12/F5', 'F10': '=(B9+B10)/F5', 'F11': '=B9/F5', 'F12': '=D12/F5', 'F13': '=F5-D12', 'F14': '=B10/(F6/365)', 'J11': '=J4+J5+J6+J7+J9', 'J12': '=J11/SUM(J2:J10)'}
BIG('x4', 4, 'כמה ייכנס לקופה, וכמה חסר', 'לפי הסדר: כמה צפוי להיגבות (עמודה D), היחסים וימי הלקוחות (עמודה F), והחוב שעבר את המועד שבחוק (עמודה J).', _d, _s, [132, 78, 70, 100, 158, 88, 158, 104, 56, 78], [1], [
    dict(cells=_pick('D2', 'D3', 'D4', 'D5'), note='גבייה דיפרנציאלית: לכל גיל אחוז משלו. חוב ישן נגבה פחות.'),
    dict(cells=_pick('B6', 'D6', 'C6'), note='מתוך 420 צפויים להיגבות 344. האחוז הממוצע: 344 חלקי 420, כלומר 81.9%, ולא ממוצע פשוט של ארבעת האחוזים.'),
    dict(cells=_pick('D9', 'B10', 'C10', 'D10', 'D11'), note='המזומן נספר במלואו, הלקוחות לפי הגיול, והמלאי לפי אחוז המימוש.'),
    dict(cells=_pick('B12', 'D12', 'F5'), note='במאזן 546, ובקופה צפויים 402.5. מולם 420 לתשלום.'),
    dict(cells=_pick('F9', 'F10', 'F11'), note='היחסים מהמאזן: 1.30, 1.09 ו-0.09.'),
    dict(cells=_pick('F12', 'F13'), note='היחס המציאותי 0.96, מתחת ל-1. חסרים 17.5 אלפי ש״ח.', sel='F13'),
    dict(cells=_pick('F14'), note='מכירות של 4.8 ביום, וחוב של 420: 87.5 ימי לקוחות. זה אומדן לפי מכירות השנה כולה, ולא ממוצע הימים שברשימה.', sel='F14'),
    dict(cells=_pick('J11', 'J12'), note='חמש חשבוניות עברו את המועד: עיריית נוף, חברת הביטוח, הסטארט-אפ, המשרד הממשלתי בדרום (50 יום מול 30) והמועצה. יחד 225, שהם 53.6% מהחוב.')],
    fmt={**{f'B{r}': 'num0' for r in (2, 3, 4, 5, 6, 9, 10, 11, 12)}, **{f'C{r}': 'pct0' for r in (2, 3, 4, 5, 9, 11)}, 'C6': 'pct1', 'C10': 'pct1', **{f'D{r}': 'num1' for r in (2, 3, 4, 5, 6, 9, 10, 11, 12)}, **{f'F{r}': 'num0' for r in range(2, 7)}, **{f'F{r}': 'num2' for r in range(9, 13)}, 'F13': 'num1', 'F14': 'num1', **{f'J{r}': 'num0' for r in range(2, 12)}, 'J12': 'pct1'},
    sty={**_H(*[f'{c}{r}' for c, r in (('A', 1), ('B', 1), ('C', 1), ('D', 1), ('E', 1), ('F', 1), ('G', 1), ('H', 1), ('I', 1), ('J', 1), ('A', 8), ('B', 8), ('C', 8), ('D', 8), ('E', 8), ('F', 8))]), **_TT('A6', 'A12', 'E5', 'G11', 'G12'), 'G14': {'b': True, 'fill': '#fff4d6'}}, asks={2: ('הממוצע הפשוט של ארבעת האחוזים הוא 71.5%. אחוז הגבייה האמיתי:', ['גבוה ממנו', 'נמוך ממנו'], 0), 8: 'איזה חשבוניות כבר עברו את המועד שבחוק? עברו על עמודה I, ורשמו את השורות לפני שמסכמים.'}, xtitle='שאלה 4ב: גבייה, יחסים וחוק',
    hints=['במציאותי: כל נכס כפול האחוז שלו, חלקי ההתחייבויות השוטפות.', 'המועד המרבי, מסוף חודש החשבונית: משרד ממשלתי 30 יום, רשות מקומית 45, עסק פרטי שלא סיכם אחרת 45. משווים לעמודה I.', 'מכירות ביום: המכירות חלקי 365.'],
    pk=[(6, 's-col4', 'יחס מציאותי'), (7, 's-law', 'המועד שבחוק')], signMsg='הסימן הפוך. החסר הוא ההתחייבויות השוטפות פחות הסכום שיגיע לקופה.',
    traps={'C6': [('=AVERAGE(C2:C5)', 'הקבוצות אינן שוות בגודלן. מחלקים את מה שייגבה, D6, בסך הלקוחות, B6.')], 'J11': [('=J5+J6+J9', 'בדקתם רק חובות מעל 60 יום. המועד המרבי: ממשלה 30, רשות מקומית ועסק פרטי 45.'), ('=J4+J5+J6+J9', 'חסר המשרד הממשלתי בדרום: עברו 50 יום, והמועד המרבי שלו 30.')]})
LOOK8(merge=[('G14', 'J14')])

# ================================================================= question 5
opener(6, 'שאלה 5: פגישה בבנק', 'החברה מבקשת 150 אלפי ש״ח. האם היא באמת צריכה אותם?', ['לוח החילוץ: מהיחסים אל הנתונים החסרים', 'שנה מול שנה, ומחזור המזומנים', 'מאיפה בא הכסף, ולאן הלך', 'מעבדת ההחלטה'], 35, art=('bank', 'החלטה'))
STO5 = ['הוצאת הספרים ״עמוד ראשון״ מבקשת מהבנק הלוואה נוספת של 150 אלפי ש״ח. בדוחות ל-2027 שהגיעו לבנק נמחקו שתי יתרות. הנתונים באלפי ש״ח. ההתחייבויות השוטפות: ספקים והלוואות לזמן קצר. לא חולקו רווחים.']
_Q5 = [('מכירות', '1,460', '1,825'), ('עלות המכירות', '730', '1,095'), ('רווח נקי', '231', '154'), ('מזומן', '100', '?'), ('לקוחות', '240', '?'), ('מלאי ספרים', '160', '270'), ('נכסים לא שוטפים', '400', '504')]
_Q5b = [('ספקים', '100', '180'), ('הלוואות לזמן קצר', '150', '320'), ('הלוואה לזמן ארוך', '200', '200'), ('הון מניות ופרמיה', '100', '100'), ('עודפים', '350', '504'), ('יחס שוטף', '', '1.60'), ('ימי לקוחות', '', '80')]
QSH(5, 'פגישה בבנק', 'חילוץ, ימים, מקורות והחלטה', STO5, '<div class="two8">' + DT(['הנתון', '2026', '2027'], _Q5) + DT(['הנתון', '2026', '2027'], _Q5b) + '</div><p class="fn8">' + TX('כסף תקוע במחזור: ימי המחזור כפול עלות המכירות ביום.') + '</p>',
    [('חלצו את יתרות הלקוחות והמזומן ל-31.12.2027.', 4), ('לשתי השנים: השינוי באחוזים, שיעורי הרווח, שלושת יחסי הנזילות, הימים, מחזור המזומנים והכסף התקוע בו.', 6), ('סווגו את השינויים במאזן: נכס שגדל הוא שימוש בכסף, והתחייבות או הון שגדלו הם מקור. האם הסכומים שווים?', 4), ('בדקו שלוש פעולות: גבייה תוך 60 יום, מלאי של 70 יום, ספקים תוך 70 יום. כמה כסף משתחרר, לפי השינוי ביתרות?', 6)], 45)
_d = {'A1': 'אלפי ש״ח', 'B1': 'שנת 2026', 'C1': 'שנת 2027', 'A2': 'מכירות', 'B2': 1460, 'C2': 1825, 'A3': 'עלות המכירות', 'B3': 730, 'C3': 1095, 'A4': 'לקוחות', 'B4': 240, 'A5': 'מלאי ספרים', 'B5': 160, 'C5': 270, 'A6': 'מזומן', 'B6': 100, 'A7': 'ספקים', 'B7': 100, 'C7': 180, 'A8': 'התחייבויות שוטפות', 'B8': 250, 'C8': 500,
      'A9': 'ימי לקוחות', 'C9': 80, 'A10': 'יחס שוטף', 'C10': '1.6', 'E1': 'החישוב', 'F1': 'גורם 1', 'G1': 'גורם 2', 'H1': 'תוצאה', 'I1': 'הדרך'}
_d['C10'] = 1.6
_R5 = [(2, 'לקוחות 2027', ['C9'], ['C2'], 'F{r}*G{r}/365', 'ימים × מכירות ÷ 365', 'C4', ('כמה ימים', 'ימי לקוחות הם הלקוחות חלקי המכירות ביום. לכן לקוחות הם ימים כפול המכירות ביום.'), ('כמה מכירות בשנה', 'מכירות, לא עלות: הלקוח חייב לפי מחיר המכירה.'), (7, 's-dso-def')),
       (3, 'נכסים שוטפים 2027', ['C10'], ['C8'], 'F{r}*G{r}', 'יחס × התחייבויות', None, ('היחס הידוע', 'יחס שוטף הוא נכסים שוטפים חלקי התחייבויות שוטפות. לכן נכסים שוטפים הם היחס כפול ההתחייבויות.'), ('במה מכפילים', '500 הם ספקים 180 ועוד הלוואות קצרות 320. כפול 1.6: נכסים שוטפים של 800.'), (5, 's-cr-def')),
       (4, 'מזומן 2027', ['H3'], ['C4', 'C5'], 'F{r}-G{r}', 'שוטפים פחות השאר', 'C6', ('סך הנכסים השוטפים', 'מתחילים מ-800.'), ('מה מפחיתים (שני סכומים)', '800 פחות לקוחות 400 ומלאי 270: מזומן 130.'), (5, 's-cr-def')),
       (5, 'ימי לקוחות 2026', ['B4'], ['B2'], 'F{r}/G{r}*365', 'לקוחות ÷ מכירות × 365', None, ('היתרה', '240 אצל הלקוחות.'), ('השנתי', 'לקוחות מול מכירות.'), (7, 's-dso-def')),
       (6, 'ימי מלאי 2026', ['B5'], ['B3'], 'F{r}/G{r}*365', 'מלאי ÷ עלות × 365', None, ('היתרה', '160 במחסן.'), ('השנתי', 'המלאי רשום בעלות, ולכן מחלקים בעלות המכירות.'), (7, 'o-dio')),
       (7, 'ימי מלאי 2027', ['C5'], ['C3'], 'F{r}/G{r}*365', 'מלאי ÷ עלות × 365', None, ('היתרה', '270 במחסן.'), ('השנתי', 'עלות המכירות של 2027.'), (7, 'o-dio')),
       (8, 'ימי ספקים 2026', ['B7'], ['B3'], 'F{r}/G{r}*365', 'ספקים ÷ עלות × 365', None, ('היתרה', '100 לספקים.'), ('השנתי', 'חוב לספקים נוצר מקניות, ולכן מול העלות.'), (7, 'o-dpo')),
       (9, 'ימי ספקים 2027', ['C7'], ['C3'], 'F{r}/G{r}*365', 'ספקים ÷ עלות × 365', None, ('היתרה', '180 לספקים.'), ('השנתי', 'עלות המכירות של 2027.'), (7, 'o-dpo'))]
_st, _sol, _way5 = [], {}, {}
for r, nm, a, b, fm, how, back, (qa, wa), (qb, wb), pk in _R5:
    _d[f'E{r}'] = nm; p = PK(*pk); y = nm[-4:]; oth = 'C' if y == '2026' else 'B'
    no = {f'{oth}{k}': 'זו השנה השנייה. בודקים את הכותרת של העמודה.' for k in range(2, 11)}
    yr = 'B' if y == '2026' else 'C'
    if 'לקוחות' in nm: no[f'{yr}3'] = 'לקוחות מודדים מול המכירות. העלות מתאימה למלאי ולספקים.'
    if 'מלאי' in nm or 'ספקים' in nm: no[f'{yr}2'] = 'מלאי וספקים רשומים לפי עלות, לא לפי מחיר המכירה.'
    if 'מזומן' in nm: no['H2'] = 'הסכום הזה כבר חזר לטבלה. לחצו עליו בשורת הלקוחות.'
    H_ = '=' + fm.format(r=r)
    _st.append(dict(cell=f'F{r}', srcs=a, ask=f'<b>{nm}</b>. {qa}?', why=wa, hint=f'הדרך: {how}.', pk=p, no=no))
    t_ = {f'H{r}': H_, f'I{r}': how}
    if back: t_[back] = f'=H{r}'
    _st.append(dict(cell=f'G{r}', srcs=b, ask=f'<b>{nm}</b>. {qb}?', why=wb, hint=f'הדרך: {how}.', pk=p, no=no, then=t_, res=f'H{r}', back=back, **{'from': [f'F{r}', f'G{r}']}))
    _sol.update({f'F{r}': '=' + '+'.join(a), f'G{r}': '=' + '+'.join(b), **{k: v for k, v in t_.items() if k[0] != 'I'}}); _way5[f'I{r}'] = how
_ftb = {**{f'{c}{r}': 'num0' for c in 'BC' for r in range(2, 10)}, 'C10': 'num2', **{f'{c}{r}': 'num0' for c in 'FGH' for r in range(2, 10)}, 'F3': 'num2'}
_sb = {**_H(*[f'{c}1' for c in 'ABCEFGHI']), **{f'E{r}': {'b': True, 'fill': '#eaf6f4' if r < 5 else '#eef2ff'} for r in range(2, 10)}, 'C4': {'b': True, 'fill': '#ffe9b8'}, 'C6': {'b': True, 'fill': '#ffe9b8'}}
BOARD('f5', 5, 'לוח החילוץ: מהיחסים אל שתי היתרות שנמחקו, ומהן אל הימים',
      dict(mode='ratio', steps=_st, sty=_sb, src=[f'{c}{r}' for c in 'BC' for r in range(2, 11)] + ['H2', 'H3'], start='הופכים את הנוסחה: ימי לקוחות הם לקוחות ÷ מכירות × 365, ולכן לקוחות הם ימים × מכירות ÷ 365. לוחצים על הנתון, והוא עובר למקומו.',
           done='לקוחות 400, מזומן 130. ימי הלקוחות עלו מ-60 ל-80, ימי המלאי מ-80 ל-90, וימי הספקים מ-50 ל-60.'),
      dict(data=_d, sol=_sol, text=_way5, widths=[170, 78, 78, 30, 180, 100, 100, 100, 200], head=[1], fmt=_ftb, x='שאלה 5א: חילוץ וימים', task='חלצו את לקוחות ומזומן 2027, וחשבו את הימים לשתי השנים.', qtext=STO5[0] + ' ' + ' '.join(f'{a}: {b or "-"}, {c}.' for a, b, c in _Q5 + _Q5b)))
_d = {'A1': 'אלפי ש״ח', 'B1': 'שנת 2026', 'C1': 'שנת 2027', 'D1': 'שינוי ב-%', 'A2': 'מכירות', 'B2': 1460, 'C2': 1825, 'A3': 'עלות המכירות', 'B3': 730, 'C3': 1095, 'A4': 'רווח נקי', 'B4': 231, 'C4': 154, 'A5': 'מזומן (2027: חולץ)', 'B5': 100, 'C5': 130, 'A6': 'לקוחות (2027: חולץ)', 'B6': 240, 'C6': 400, 'A7': 'מלאי ספרים', 'B7': 160, 'C7': 270, 'A8': 'התחייבויות שוטפות', 'B8': 250, 'C8': 500,
      'A9': 'ימי לקוחות', 'B9': 60, 'C9': 80, 'A10': 'ימי מלאי', 'B10': 80, 'C10': 90, 'A11': 'ימי ספקים', 'B11': 50, 'C11': 60,
      'E1': 'הניתוח', 'F1': 'שנת 2026', 'G1': 'שנת 2027', 'E2': 'שיעור רווח גולמי', 'E3': 'שיעור רווח נקי', 'E4': 'יחס שוטף', 'E5': 'יחס מהיר', 'E6': 'יחס מזומן', 'E7': 'מחזור המזומנים, ימים', 'E8': 'עלות המכירות ביום', 'E9': 'כסף תקוע במחזור', 'E10': 'תוספת לעומת 2026'}
_s = {**{f'D{r}': f'=C{r}/B{r}-1' for r in range(2, 9)}}
for a, b in (('B', 'F'), ('C', 'G')):
    _s.update({f'{b}2': f'=({a}2-{a}3)/{a}2', f'{b}3': f'={a}4/{a}2', f'{b}4': f'=({a}5+{a}6+{a}7)/{a}8', f'{b}5': f'=({a}5+{a}6)/{a}8', f'{b}6': f'={a}5/{a}8', f'{b}7': f'={a}9+{a}10-{a}11', f'{b}8': f'={a}3/365', f'{b}9': f'={b}7*{b}8'})
_s['G10'] = '=G9-F9'
BIG('x5a', 5, 'שנה מול שנה: הרווח, היחסים ומחזור המזומנים', 'שתי היתרות בצהוב חולצו בלוח הקודם. חשבו את השינוי באחוזים, ואת כל שורות הניתוח לשתי השנים.', _d, _s, [180, 92, 92, 110, 220, 110, 110], [1], [
    dict(cells=_pick(*[f'D{r}' for r in range(2, 5)]), note='המכירות עלו ב-25%, העלות ב-50%, והרווח ירד בשליש.'),
    dict(cells=_pick(*[f'D{r}' for r in range(5, 9)]), note='הלקוחות והמלאי עלו מהר מהמכירות. ההתחייבויות השוטפות הוכפלו.'),
    dict(cells=_pick('F2', 'G2', 'F3', 'G3'), note='הרווח הגולמי ירד מ-50 ל-40 אגורות לשקל, והנקי מ-15.8% ל-8.4%.'),
    dict(cells=_pick('F4', 'G4', 'F5', 'G5', 'F6', 'G6'), note='שלושת היחסים ירדו. 1.60 עדיין נראה סביר, אבל המזומן מכסה רק 26% מהחוב השוטף.'),
    dict(cells=_pick('F7', 'G7'), note='לקוחות ועוד מלאי, פחות ספקים: מ-90 ימים ל-110.'),
    dict(cells=_pick('F8', 'G8', 'F9', 'G9'), note='עלות המכירות ביום, באלפי ש״ח: 2 ב-2026 ו-3 ב-2027. כפול המחזור: 90 כפול 2 הם 180, ו-110 כפול 3 הם 330.'),
    dict(cells=_pick('G10'), note='התוספת היא 150, הסכום שמבקשים מהבנק. זה אומדן לפי העלות. במאזן הלקוחות רשומים לפי מחיר המכירה, ולכן שם הסכומים גבוהים יותר.')],
    pk=[(7, 's-ccc', 'מחזור המזומנים'), (5, 's-q-def', 'מהיר ומזומן')], signMsg='הסימן הפוך. השינוי הוא 2027 פחות 2026.',
    traps={'F7': [('=B9+B10+B11', 'את ימי הספקים מפחיתים: בזמן הזה הספקים מממנים.')], 'F9': [('=B6+B7-100', 'חיברתם יתרות מהמאזן. כאן מחשבים לפי ימים: המחזור כפול עלות המכירות ביום.')], 'G9': [('=C6+C7-180', 'חיברתם יתרות מהמאזן. כאן מחשבים לפי ימים: המחזור כפול עלות המכירות ביום.')]},
    fmt={**{f'{c}{r}': 'num0' for c in 'BC' for r in range(2, 12)}, **{f'D{r}': 'pct1' for r in range(2, 9)}, **{f'{c}{r}': 'pct1' for c in 'FG' for r in (2, 3)}, **{f'{c}{r}': 'num2' for c in 'FG' for r in (4, 5, 6)}, **{f'{c}{r}': 'num0' for c in 'FG' for r in (7, 8, 9, 10)}},
    sty={**_H(*[f'{c}1' for c in 'ABCDEFG']), **_TT('E7', 'E9', 'E10'), 'C5': {'b': True, 'fill': '#ffe9b8'}, 'C6': {'b': True, 'fill': '#ffe9b8'}}, asks={5: ('הלקוחות משלמים 20 יום מאוחר יותר, המלאי מחכה עוד 10, והספקים מחכים עוד 10. בכמה ימים יתארך המחזור?', ['20', '30', '40'], 0)}, xtitle='שאלה 5ב: שנה מול שנה', hints=['מחזור המזומנים: ימי לקוחות ועוד ימי מלאי פחות ימי ספקים.', 'כסף תקוע במחזור: המחזור כפול עלות המכירות ביום.'])
_I5 = [('גידול במזומן', 100, 130, 'use', 'גם הקופה היא שימוש: הכסף שנשאר בה.'), ('גידול בלקוחות', 240, 400, 'use', 'מכרנו ועוד לא גבינו: 160 נוספים אצל הלקוחות. כך צמיחה במכירות יכולה לרוקן את הקופה.'), ('גידול במלאי', 160, 270, 'use', 'הכסף עומד על המדפים.'), ('גידול בנכסים לא שוטפים', 400, 504, 'use', 'נקנה ציוד חדש.'),
       ('גידול בספקים', 100, 180, 'src', 'הספקים מחכים יותר, וכך מממנים.'), ('גידול בהלוואות קצרות', 150, 320, 'src', 'הבנק הוסיף מימון.'), ('גידול בעודפים', 350, 504, 'src', 'הרווח הנקי נשאר בחברה.')]
_ord = [5, 1, 6, 3, 4, 0, 2]; _I5 = [_I5[i] for i in _ord]
_d = {'A1': 'השינוי במאזן', 'B1': 'שנת 2026', 'C1': 'שנת 2027', 'D1': 'השינוי', 'F1': 'מקורות: מאיפה בא הכסף', 'G1': 'אלפי ש״ח', 'H1': 'שימושים: לאן הלך', 'I1': 'אלפי ש״ח', 'F6': 'סך המקורות', 'G6': '=SUM(G2:G5)', 'H6': 'סך השימושים', 'I6': '=SUM(I2:I5)', 'F8': 'הפרש', 'G8': '=G6-I6'}
for i, x in enumerate(_I5): _d[f'A{i + 2}'] = x[0]; _d[f'B{i + 2}'] = x[1]; _d[f'C{i + 2}'] = x[2]; _d[f'D{i + 2}'] = f'=C{i + 2}-B{i + 2}'
_secs = {'src': dict(name='מקורות', slots=[[f'F{r}', f'G{r}'] for r in range(2, 5)], sg=1, col=C_LI, area=[f'{c}{r}' for c in 'FG' for r in range(1, 6)]), 'use': dict(name='שימושים', slots=[[f'H{r}', f'I{r}'] for r in range(2, 6)], sg=1, col=C_AS, area=[f'{c}{r}' for c in 'HI' for r in range(1, 6)])}
_sty = {**_H('A1', 'B1', 'C1', 'D1'), **{f'{c}{r}': {'fill': '#fef3ef'} for c in 'FG' for r in range(2, 6)}, **{f'{c}{r}': {'fill': '#effaf8'} for c in 'HI' for r in range(2, 6)}, **{a: {'b': True, 'fill': C_LI} for a in ('F1', 'G1')}, **{a: {'b': True, 'fill': '#fbd5c9'} for a in ('F6', 'G6')}, **{a: {'b': True, 'fill': C_AS} for a in ('H1', 'I1')}, **{a: {'b': True, 'fill': '#c9efe8'} for a in ('H6', 'I6')}, **_TT('F8', 'G8')}
_sol, _txt, _nx = {}, {}, {'src': 0, 'use': 0}
for i, x in enumerate(_I5):
    n_, a_ = _secs[x[3]]['slots'][_nx[x[3]]]; _nx[x[3]] += 1; _sol[a_] = f'=D{i + 2}'; _txt[n_] = x[0]
_NO5 = {'גידול במזומן': 'הקופה היא נכס. 30 מהכסף שנכנס לא הוצאו ונשארו בה, ולכן גם היא מקום שאליו הכסף הלך.', 'גידול בלקוחות': 'הלקוחות עוד לא שילמו. הכסף על המכירה נמצא אצלם ולא בקופה: שימוש.', 'גידול במלאי': 'קנינו ספרים שעוד לא נמכרו. הכסף יצא, והוא על המדפים: שימוש.',
        'גידול בספקים': 'החוב לספקים גדל: עוד לא שילמנו, והכסף נשאר אצלנו. מקור.', 'גידול בעודפים': 'הרווח לא חולק ונשאר בחברה. הוא מממן נכסים: מקור.'}
BOARD('f5b', 5, 'מאיפה בא הכסף, ולאן הלך',
      dict(mode='sort', sty=_sty, sections=_secs, items=[dict(lab=f'A{i + 2}', src=f'D{i + 2}', more=[f'B{i + 2}', f'C{i + 2}'], to=x[3], why=x[4], no={('src' if x[3] == 'use' else 'use'): _NO5[x[0]]} if x[0] in _NO5 else None, pk=PK(2, 's-uses'), hint='נכס שגדל: שימוש, הוא לקח כסף. התחייבות או הון שגדלו: מקור, הם נתנו כסף.') for i, x in enumerate(_I5)],
           start='בוחרים שינוי, ולוחצים על הצד שלו. היתרות שלא השתנו אינן ברשימה.', done='404 מקורות ו-404 שימושים. 30 נשארו בקופה. 270 הלכו ללקוחות ולמלאי, יותר מכל הרווח, 154.'),
      dict(data=_d, sol=_sol, text=_txt, widths=[210, 84, 84, 92, 34, 230, 100, 200, 100], head=[], fmt={**{f'{c}{r}': 'num0' for c in 'BCDGI' for r in range(2, 9)}, 'G8': 'acc0'}, x='שאלה 5ג: מקורות ושימושים', task='סווגו כל שינוי: מקור או שימוש. שני הצדדים צריכים להיות שווים.', qtext=STO5[0]))
_d = {'A1': 'אלפי ש״ח', 'B1': 'שנת 2027', 'C1': 'גבייה מהירה', 'D1': 'פחות מלאי', 'E1': 'ספקים מאוחר', 'F1': 'גבייה ומלאי יחד', 'A2': 'ימי לקוחות', 'B2': 80, 'C2': 60, 'D2': 80, 'E2': 80, 'F2': 60, 'A3': 'ימי מלאי', 'B3': 90, 'C3': 90, 'D3': 70, 'E3': 90, 'F3': 70, 'A4': 'ימי ספקים', 'B4': 60, 'C4': 60, 'D4': 60, 'E4': 70, 'F4': 60,
      'A5': 'לקוחות', 'A6': 'מלאי', 'A7': 'ספקים', 'A8': 'מחזור המזומנים, ימים', 'A9': 'כסף שמשתחרר', 'A10': 'חסר מתוך 150', 'A12': 'מכירות 2027', 'B12': 1825, 'A13': 'עלות המכירות 2027', 'B13': 1095, 'A14': 'ההלוואה המבוקשת', 'B14': 150}
_s = {}
for c in 'BCDEF':
    _s.update({f'{c}5': f'={c}2*$B12/365', f'{c}6': f'={c}3*$B13/365', f'{c}7': f'={c}4*$B13/365', f'{c}8': f'={c}2+{c}3-{c}4'})
    if c != 'B': _s.update({f'{c}9': f'=($B5-{c}5)+($B6-{c}6)+({c}7-$B7)', f'{c}10': f'=$B14-{c}9'})
_c5 = lambda c, a=5, b=10: {f'{c}{r}': _s[f'{c}{r}'] for r in range(a, b + 1) if f'{c}{r}' in _s}
BIG('x5c', 5, 'מעבדת ההחלטה: האם צריך הלוואה?', 'חשבו לכל עמודה: היתרות לפי הימים, המחזור, הכסף שמשתחרר לעומת עמודה B (ירידה בלקוחות ובמלאי, עלייה בספקים), והחסר מתוך 150.', _d, _s, [210, 130, 150, 150, 150, 160], [1], [
    dict(cells=_c5('B'), note='מימים לכסף: ימים כפול הסכום השנתי, חלקי 365. 80 כפול 1,825 חלקי 365 הם 400 אצל הלקוחות. כך גם 270 במלאי ו-180 לספקים.'),
    dict(cells=_c5('C', 5, 8), note='גבייה תוך 60 יום: הלקוחות יורדים מ-400 ל-300, והמחזור מתקצר מ-110 ימים ל-90.'),
    dict(cells=_c5('C', 9, 10), note='20 ימי גבייה פחות, כפול 5 אלפי ש״ח של מכירות ביום: 100 נכנסים לקופה. במחזור המזומנים מדדנו לפי העלות, 20 כפול 3 הם 60: זה מה שכבר שילמנו. כאן שואלים כמה ייכנס, והלקוח משלם את מחיר המכירה.'),
    dict(cells=_c5('D', 5, 8), note='מהדורות קטנות יותר: המלאי יורד מ-270 ל-210.'),
    dict(cells=_c5('D', 9, 10), note='20 ימי מלאי פחות, כפול 3 אלפי ש״ח של עלות ביום: 60 משתחררים.'),
    dict(cells=_c5('E', 5, 8), note='תשלום לספקים אחרי 70 יום: החוב להם עולה מ-180 ל-210.'),
    dict(cells=_c5('E', 9, 10), note='10 ימים נוספים, כפול 3: 30 בלבד. ״שוטף + 45״, ברירת המחדל בחוק, הוא 45 עד 75 יום מהחשבונית. 70 קרוב לקצה, ומעבר לו נדרשת הסכמה מפורשת בחוזה.'),
    dict(cells=_c5('F', 5, 8), note='גבייה מהירה ופחות מלאי, יחד: המחזור מתקצר ל-70 ימים.'),
    dict(cells=_c5('F', 9, 10), note='100 ועוד 60 הם 160. (10) בסוגריים: לא חסר, ונשארים 10 מעל ה-150, בלי ריבית.')],
    pk=[(7, 'x-ccc', 'כמה כסף משתחרר'), (7, 's-law', 'המועד שבחוק')], signMsg='הסימן הפוך. כסף משתחרר כשהלקוחות והמלאי קטנים, וכשהחוב לספקים גדל. החסר הוא 150 פחות הכסף שמשתחרר.',
    done='עכשיו שנו ימים בשורות 2 עד 4 וקראו את שורות 9 ו-10. ״בדיקה״ מתאימה רק לימים המקוריים: החזירו אותם לפני הלחיצה. ״איפוס״ מוחק גם את הפתרון.',
    traps={'C5': [('=C2*B13/365', 'לקוחות מחשבים לפי המכירות, B12.')], 'C9': [('=B8-C8', 'זה הפרש בימים. כאן מחפשים כסף: כמה קטנו הלקוחות והמלאי, וכמה גדל החוב לספקים.')]},
    fmt={**{f'{c}{r}': 'num0' for c in 'BCDEF' for r in range(2, 10)}, **{f'{c}10': 'acc0' for c in 'CDEF'}, 'B12': 'num0', 'B13': 'num0', 'B14': 'num0'}, sty={**_H(*[f'{c}1' for c in 'ABCDEF']), **{f'{c}{r}': {'fill': '#ffe9b8', 'b': True} for c in 'CDEF' for r in (2, 3, 4)}, **_TT('A9', 'A10')}, asks={2: '20 ימי גבייה פחות, 20 ימי מלאי פחות, 10 ימי ספקים יותר. דרגו: איזו פעולה תשחרר הכי הרבה כסף, ואיזו הכי מעט?'}, xtitle='שאלה 5ד: מעבדת ההחלטה',
    hints=['לקוחות: ימים כפול המכירות, חלקי 365. מלאי וספקים: ימים כפול העלות, חלקי 365.', 'כסף משתחרר כשלקוחות ומלאי קטנים, וכשספקים גדלים.', 'לפני גרירה לעמודה הבאה שמים $ לפני האות B בכל תא שנלקח מעמודה B, כדי שהעמודה לא תזוז.'])

# ================================================================= part 7: the explanations
opener(7, 'מהמספרים להסבר', 'אותן חמש שאלות, ועכשיו במילים', ['תשובה כתובה לכל שאלה, ומחוון לבדיקה עצמית', 'הנושאים התאורטיים: פיננסית מול ניהולית, בסיס מצטבר, מגבלות היחסים', 'מה לחזור עליו עד המבחן'], 25, art=('book', 'הנמקה'))
_FT = 'תשובה אחרת, אם היא מנומקת במספרים, תתקבל. ניתוח הוא בסיס להתרשמות, לא אמת מוחלטת.'
OW('w1', 1, 'שאלה 1 במילים: הרווח 57,750, ובקופה 129,750', 'הבעלים של ״ערכה״ שואלת למה שני המספרים שונים.',
   ['הסבירו למה הרווח הנקי שונה מהמזומן. תנו שתי דוגמאות מהעסקאות.', 'כמה היו ההכנסות על בסיס מזומן, וכמה על בסיס מצטבר? ולמה החשמל נרשם ב-2026, והחוזה לא?', 'כתבו במשפט אחד מה מספר כל אחד מארבעת הדוחות.', 'הבנק מבקש דוחות, והיא רוצה דוח על רווחיות כל ערכה. איזה סוג חשבונאות מתאים לכל אחד?'],
   [(3, 'מזומן אינו רווח', '57,750 רווח, ועוד 150,000 מהבעלים ומהבנק, פחות 60,000 לציוד, פחות 15,000 שהלקוחות חייבים, פחות 16,000 מלאי שלא נמכר, ועוד 13,000 שעוד לא שילמנו (10,000 ערכות, 3,000 חשמל): 129,750.', PK(3, 't-3')),
    (3, 'בסיס מזומן ובסיס מצטבר', 'מזומן: 190,000 ועוד 35,000, יחד 225,000. מצטבר: 240,000. החשמל נצרך ב-2026, גם אם ישולם אחר כך. בחוזה עוד לא נמסר דבר.', PK(1, 's-accrual')),
    (2, 'מה מספר כל דוח', 'רווח והפסד: הסרט של השנה. מאזן: צילום ליום אחד. השינויים בהון: השקעה, רווח וחלוקה. תזרימי המזומנים: מאיפה בא המזומן ולאן הלך.', PK(1, 's-stmts')),
    (2, 'פיננסית מול ניהולית', 'לבנק: חשבונאות פיננסית, לפי כללים מחייבים. רווח לכל ערכה: חשבונאות ניהולית, לשימוש פנימי.', PK(1, 's-two-acc'))])
OW('w2', 2, 'שאלה 2 במילים: 190,000 של הון עצמי, ורק 58,000 בקופה', 'שותף חדש ב״קול הרחוב״ ראה הון עצמי של 190,000 ש״ח, והציע לקנות בו אולפן שני.',
   ['הסבירו לו למה אי אפשר ״להשתמש בהון העצמי״.', 'מנויים שילמו מראש 8,000. למה זו התחייבות, ולא הכנסה?', 'למה מפרידים בין שוטף ללא שוטף? ואיזה נכס שוטף, מלבד המלאי, אינו נספר ביחס המהיר?', 'העודפים בתחילת 2026 היו 4,520. מה זה מלמד את השותף?'],
   [(3, 'הון עצמי אינו קופה', 'ההון הוא מקור: השקעת הבעלים והרווחים שנצברו. הוא כבר מושקע בציוד, בלקוחות ובמלאי. בקופה יש 58,000.', PK(1, 'm-eq')),
    (3, 'הכסף התקבל, השירות עוד לא ניתן', 'החברה חייבת למנויים שירות ב-2027. כשהוא יינתן, חודש אחר חודש, הסכום יהפוך להכנסה.', PK(1, 'm-2')),
    (2, 'שעון של שנה', 'משווים את מה שיגיע לקופה בתוך שנה למה שצריך לשלם בה: יחס שוטף 2.00. הוצאות מראש אינן נספרות ביחס המהיר, כי לא יהפכו לכסף.', PK(5, 's-ladder')),
    (2, 'עודפים קטנים בפתיחה', 'כמעט כל העודפים, 95,480 מתוך 100,000, נוצרו בשנה אחת. שנה טובה אחת אינה מלמדת עדיין על יציבות.', PK(3, 'r2-re'))])
OW('w3', 3, 'שאלה 3 במילים: ״המכירות עלו ב-25%, שנה מצוינת״', 'כתבו לבעלים של ״אולפני צליל״ תשובה למנכ״ל, בחמישה עד שמונה משפטים.',
   ['מה קרה לרווחיות? בססו על הניתוח האופקי והאנכי.', 'מה קרה לנזילות, ומה מימן את הצמיחה? האם יחס שוטף שיורד הוא תמיד בעיה?', 'המנכ״ל מציע לשלם לספקים ביום האחרון של השנה כדי לשפר את היחס. מה דעתכם?'],
   [(3, 'צמיחה בלי רווח', 'המכירות עלו ב-300 אלפי ש״ח, והרווח הנקי נשאר 208. עלות המכירות עלתה מ-40% ל-46% מהמכירות, והוצאות המימון הוכפלו.', PK(4, 's-an-sum')),
    (3, 'המזומן שילם על הצמיחה', 'הלקוחות והמלאי עלו ב-350. מימנו אותם הקופה, הספקים והבנק, ובאותה שנה חולקו לבעלים 168. יחס המזומן ירד מ-0.50 ל-0.07.', PK(5, 't-2')),
    (2, 'קישוט חלונות', 'התשלום מעלה את היחס מ-1.50 ל-1.54 ומרוקן את הקופה. שום דבר בעסק לא השתפר.', PK(5, 's-dress')),
    (2, 'יחס נמוך אינו תמיד רע', 'עסק שגובה מיד ומשלם מאוחר, במחזור מזומנים שלילי, יכול לפעול עם יחס נמוך. ״צליל״ גובה לאט, ולכן אצלה הירידה מדאיגה.', PK(5, 's-cr-why'))], _FT,
   nums='מהניתוח, 2026 מול 2027: רווח נקי 208 ו-208. עלות המכירות 40% ו-46% מהמכירות. לקוחות ומלאי 450 ו-800. יחס שוטף 2.00 ו-1.50. יחס מזומן 0.50 ו-0.07.')
OW('w4', 4, 'שאלה 4 במילים: 1.30 על הנייר, 0.96 בקופה', 'מנהלת ״מדיה ישרה״ מופתעת: ״היחס השוטף שלנו 1.30, איך חסר כסף?״',
   ['הסבירו את ההבדל בין היחס השוטף ליחס השוטף המציאותי.', 'מאיפה מגיעים אחוזי הגבייה, ומתי כדאי לשנות אותם?', 'מה קובע החוק לכל סוג לקוח, ואילו שני צעדים תציעו מול המאחרים?'],
   [(3, 'לא כל שקל במאזן מגיע בזמן', 'היחס השוטף סופר את כל 546. בפועל צפויים 402.5: חוב ישן נגבה פחות, והמלאי נמכר לאט.', PK(6, 's-col4')),
    (3, 'האחוזים באים מהניסיון', 'מגבייה בעבר, מגיל החוב, מסוג הלקוח ומהענף. כשהכלכלה נחלשת או לקוח גדול נקלע לקושי, מורידים אותם.', PK(6, 's-col8')),
    (2, 'מה אומר החוק', 'משרד ממשלתי עד שוטף + 30, ורשות מקומית עד שוטף + 45, בלי אפשרות לסכם אחרת. עסק פרטי עד שוטף + 45, אלא אם סוכם אחרת במפורש בחוזה. איחור מזכה בהצמדה וריבית.', PK(7, 's-law')),
    (2, 'צעדים מעשיים', 'פנייה בכתב למשרד הממשלתי בדרום, לעירייה ולמועצה, עם דרישה להפרשי הצמדה וריבית לפי החוק. לפרטיים: מקדמה ומועד כתוב בחוזה.', PK(7, 'm-d3'))], _FT)
OW('w5', 5, 'שאלה 5 במילים: המלצה לוועדת האשראי', 'כתבו לבנק המלצה על הבקשה של ״עמוד ראשון״ להלוואה של 150 אלפי ש״ח, בעשרה משפטים לכל היותר.',
   ['המלצה ברורה: לאשר, לאשר בתנאים או לדחות.', 'שלושה נימוקים, כל אחד עם מספר מהניתוח.', 'סיכון אחד בהמלצה שלכם, ונתון נוסף שהייתם מבקשים.'],
   [(3, 'ההמלצה והסיבה לבקשה', 'לדחות בשלב הזה. החברה מבקשת 150, וזו בדיוק התוספת לכסף שתקוע במחזור: 330 לעומת 180.', PK(7, 'x-ccc')),
    (3, 'נימוקים במספרים', 'הרווח הנקי ירד בשליש. ההלוואות הקצרות כבר גדלו ב-170. גבייה תוך 60 יום ומלאי של 70 יום משחררים 160.', PK(7, 's-ccc')),
    (2, 'סיכון ומחיר', 'גבייה קשוחה עלולה להרחיק רשתות ספרים. מהדורה קטנה מייקרת כל עותק, ועלולה להשאיר חנויות בלי ספרים.', PK(7, 's-dso-def')),
    (2, 'מה עוד צריך לדעת', 'גיל החוב של הלקוחות, ספרים שלא נמכרים, והסיבה לירידת הרווח הגולמי מ-50% ל-40%.', PK(6, 's-col8'))],
   'תשובה אחרת, אם היא מנומקת במספרים, תתקבל. גם חישוב לפי העלות ביום, 120 לשתי הפעולות יחד, מתקבל כשמסבירים אותו.',
   nums='מהניתוח, 2026 מול 2027: רווח נקי 231 ו-154. הלוואות קצרות 150 ו-320. כסף תקוע במחזור 180 ו-330. כסף שמשתחרר: גבייה 100, מלאי 60, ספקים 30.',
   begin=' פתיחה אפשרית: ההמלצה היא לאשר, לאשר בתנאים או לדחות, כי')

def _chk():
    if MODE == 'pdf': return '<p>' + TX('עברו על טבלת הנושאים בחלק 1, וסמנו נושאים לחזרה. ליד כל נושא מופיע מספר השקף שבו נלמד.') + '</p>'
    o = '<p class="ck8">' + TX('לחיצה אחת: אצלי. שתי לחיצות: לחזרה. המספר הקטן הוא מספר המפגש. לא תורגל היום:') + PB(PK(6, 's-stop', 'השוואת יחס מהיר בין חברות')) + '</p><div class="act chk8"><div class="tg8">'; _l = 0
    for t, l, i, q in TOPICS:
        if l != _l: o += ('</div></div>' if _l else '') + f'<div class="tr8"><b>מפגש <span class="n">{l}</span></b><div>'; _l = l
        p = PK(l, i); b = PB([p[0], p[1], p[2], t]); o += f'<button class="tk8" data-id="{l}-{i}" data-p="{_h8.escape(b, quote=True)}"><small class="n">{l}</small>{TX(t)}</button>'
    return o + '</div></div></div><div class="ko8"></div></div>'
S('s-check', 'מה לחזור עליו עד המבחן', 'מה כבר אצלי, ומה לחזור עליו עד המבחן', _chk(), kick='חלק 7 · לפני שמתפזרים')
SL.append(dict(id='s-end', title='סיום', kind='end', part=None, h='', body='', cls='', kick=None))

# ================================================================= design layer (23.12.2026): pictures, colours and layout classes only. No wording, no numbers.
if MODE == 'deck':
    # one drawn scene per company, in the shared 120 x 120 frame. The same scene appears on the cover, on the opener and on the question sheet.
    _nv, _n2, _go, _gd, _cr, _tl, _tn = '#1b2d55', '#27447f', '#ffd37a', '#e8960c', '#ff6a4d', '#0f9d90', '#7fe3d6'
    def _bars(x, y, w, n, step, col, sw=2.4, last=.6):
        return ''.join(f'<path d="M{x} {y + i * step}h{w * (last if i == n - 1 else 1):.1f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>' for i in range(n))
    TOONS.update({
        # the envelope: five numbered questions rise out of it
        'e8env': '<rect width="120" height="120" fill="#eaf0fd"/><rect y="98" width="120" height="22" fill="#d3def8"/>'
                 '<path d="M14 58L60 28l46 30v46H14z" fill="#16264a"/>'
                 + ''.join(f'<g transform="rotate({a} 60 104)"><rect x="{x}" y="{y}" width="25" height="46" rx="3.5" fill="#fff" stroke="{QCOL[k]}" stroke-width="2.2"/><rect x="{x}" y="{y}" width="25" height="15" rx="3" fill="{QCOL[k]}"/><text x="{x + 12.5}" y="{y + 11.8}" text-anchor="middle" font-size="12.5" font-weight="800" fill="#fff">{k}</text>{_bars(x + 5, y + 22, 15, 3, 5.5, "#b9c4dd", 2)}</g>'
                           for k, x, y, a in ((5, 47.5, 27, -30), (1, 47.5, 27, 30), (4, 47.5, 19, -15), (2, 47.5, 19, 15), (3, 47.5, 13, 0)))
                 + '<path d="M14 58l46 28 46-28v46a4 4 0 0 1-4 4H18a4 4 0 0 1-4-4z" fill="#27447f"/><path d="M15 107l37-27M105 107L68 80" stroke="#16264a" stroke-width="2.4" stroke-linecap="round"/><path d="M14 58l46 28 46-28" fill="none" stroke="#5f7cc0" stroke-width="2.4"/>',
        # q1: camera kits for content makers: a ring light, an open case with a camera and a lens
        'e8kit': '<rect width="120" height="120" fill="#dcf3ef"/><rect y="94" width="120" height="26" fill="#a9ded5"/>'
                 '<path d="M27 52v44M27 74l-13 24M27 74l13 24" stroke="#1b2d55" stroke-width="3" stroke-linecap="round"/><circle cx="27" cy="34" r="17" fill="none" stroke="#1b2d55" stroke-width="9"/><circle cx="27" cy="34" r="17" fill="none" stroke="#fff6da" stroke-width="5.5"/><rect x="21.5" y="24" width="11" height="20" rx="2" fill="#1b2d55"/><rect x="23" y="26" width="8" height="15" rx="1" fill="#7fe3d6"/>'
                 '<rect x="48" y="28" width="64" height="38" rx="5" fill="#1b2d55"/><rect x="52" y="32" width="56" height="34" rx="3" fill="#3d5a9b"/><path d="M58 40h14M58 46h10" stroke="#8ea6dc" stroke-width="2.4" stroke-linecap="round"/>'
                 '<rect x="57" y="51" width="32" height="24" rx="3.5" fill="#0f1b33"/><rect x="64" y="46" width="12" height="7" rx="2" fill="#0f1b33"/><circle cx="73" cy="62" r="9" fill="#dfe7fb"/><circle cx="73" cy="62" r="6.4" fill="#27447f"/><circle cx="71" cy="60" r="2.2" fill="#bcd0ff"/><circle cx="84.5" cy="55.5" r="1.7" fill="#ff6a4d"/>'
                 '<rect x="93" y="50" width="13" height="25" rx="2.5" fill="#0f1b33"/><path d="M93 56h13M93 61h13" stroke="#5f7cc0" stroke-width="2"/>'
                 '<rect x="44" y="70" width="72" height="34" rx="5" fill="#27447f"/><rect x="44" y="70" width="72" height="7" rx="3" fill="#1b2d55"/><rect x="70" y="82" width="20" height="8" rx="3" fill="none" stroke="#ffd37a" stroke-width="3"/><rect x="50" y="75" width="7" height="8" rx="1.5" fill="#ffd37a"/><rect x="103" y="75" width="7" height="8" rx="1.5" fill="#ffd37a"/>',
        # q2: a podcast microphone in front of a street
        'e8mic': '<rect width="120" height="120" fill="#e6e0fd"/><g fill="#c3b7f5"><rect x="2" y="44" width="20" height="54"/><rect x="24" y="30" width="17" height="68"/><rect x="80" y="36" width="18" height="62"/><rect x="100" y="50" width="18" height="48"/></g>'
                 '<g fill="#fff6da">' + ''.join(f'<rect x="{x}" y="{y}" width="4" height="5"/>' for x, y in ((6, 50), (14, 50), (6, 60), (14, 70), (28, 36), (34, 36), (28, 47), (34, 58), (84, 42), (91, 42), (91, 53), (84, 64), (104, 56), (111, 56), (111, 67))) + '</g>'
                 '<rect y="94" width="120" height="26" fill="#8f7be8"/><path d="M4 109h12M28 109h12M52 109h12M76 109h12M100 109h12" stroke="#d9d0fb" stroke-width="2.6"/>'
                 '<path d="M30 40a34 34 0 0 0 0 34M20 33a48 48 0 0 0 0 48M90 40a34 34 0 0 1 0 34M100 33a48 48 0 0 1 0 48" fill="none" stroke="#ff6a4d" stroke-width="3.4" stroke-linecap="round"/>'
                 '<path d="M40 52v8a20 20 0 0 0 40 0v-8" fill="none" stroke="#1b2d55" stroke-width="4.5" stroke-linecap="round"/><path d="M60 80v18" stroke="#1b2d55" stroke-width="5"/><rect x="42" y="96" width="36" height="8" rx="4" fill="#1b2d55"/>'
                 '<rect x="46" y="14" width="28" height="56" rx="14" fill="#1b2d55"/><rect x="49" y="17" width="22" height="30" rx="11" fill="#dfe7fb"/><path d="M50 27h20M49 33h22M49 39h22M56 18v28M64 18v28" stroke="#8ea6dc" stroke-width="1.6"/><rect x="46" y="48" width="28" height="5" fill="#ffd37a"/><circle cx="60" cy="61" r="2.6" fill="#ff6a4d"/>',
        # q3: a recording studio: monitors, a mixing desk, levels of two years
        'e8std': '<rect width="120" height="120" fill="#fbe3da"/><g fill="#f3c6b7"><path d="M4 6h14v14zM20 6h14v14zM36 6h14v14zM4 22h14v14zM20 22h14v14zM100 6h14v14zM84 6h14v14zM68 6h14v14zM100 22h14v14zM84 22h14v14z"/></g>'
                 '<rect x="36" y="20" width="48" height="38" rx="4" fill="#1b2d55"/><rect x="40" y="24" width="40" height="30" rx="2" fill="#eef2ff"/>'
                 '<g><rect x="45" y="37" width="6" height="14" fill="#8ea6dc"/><rect x="52" y="32" width="6" height="19" fill="#c4421f"/><rect x="63" y="29" width="6" height="22" fill="#8ea6dc"/><rect x="70" y="44" width="6" height="7" fill="#c4421f"/></g><path d="M42 51.5h36" stroke="#1b2d55" stroke-width="1.8"/>'
                 '<g><rect x="6" y="34" width="24" height="38" rx="3" fill="#27447f"/><circle cx="18" cy="43" r="4" fill="#dfe7fb"/><circle cx="18" cy="58.5" r="8.5" fill="#dfe7fb"/><circle cx="18" cy="58.5" r="4" fill="#1b2d55"/><rect x="90" y="34" width="24" height="38" rx="3" fill="#27447f"/><circle cx="102" cy="43" r="4" fill="#dfe7fb"/><circle cx="102" cy="58.5" r="8.5" fill="#dfe7fb"/><circle cx="102" cy="58.5" r="4" fill="#1b2d55"/></g>'
                 '<path d="M10 72h100l8 32H2z" fill="#1b2d55"/><path d="M13 75h94l6.5 26H6.5z" fill="#2f4f92"/>'
                 + ''.join(f'<path d="M{x} 80v17" stroke="#0f1b33" stroke-width="2.6" stroke-linecap="round"/><rect x="{x - 3.5}" y="{y}" width="7" height="4.6" rx="1.4" fill="{c}"/>' for x, y, c in ((20, 90, _go), (31, 84, _go), (42, 88, _go), (53, 81, _cr), (67, 86, _go), (78, 91, _go), (89, 83, _go), (100, 88, _go)))
                 + '<rect y="104" width="120" height="16" fill="#e9ab96"/>',
        # q4: an advertising office: a billboard with a megaphone, invoices and a clock
        'e8bil': '<rect width="120" height="120" fill="#fbeccb"/><circle cx="101" cy="17" r="9" fill="#ffd37a"/><g fill="#efd59b"><rect x="0" y="56" width="16" height="42"/><rect x="104" y="48" width="16" height="50"/></g><rect y="96" width="120" height="24" fill="#d9ab5a"/>'
                 '<path d="M34 64v34M78 64v34" stroke="#1b2d55" stroke-width="5"/><rect x="12" y="14" width="80" height="50" rx="4" fill="#1b2d55"/><rect x="16" y="18" width="72" height="42" rx="2" fill="#fff"/>'
                 '<path d="M34 34l24-9v28l-24-9z" fill="#ff6a4d"/><rect x="26" y="33" width="9" height="12" rx="2.5" fill="#1b2d55"/><path d="M34 45l3 10h6l-3-8" fill="#1b2d55"/><ellipse cx="58" cy="39" rx="3.4" ry="14" fill="#c4421f"/><path d="M67 31l9-5M69 39h11M67 47l9 5" stroke="#e8960c" stroke-width="3.2" stroke-linecap="round"/>'
                 '<g transform="rotate(-5 62 92)"><rect x="44" y="74" width="26" height="34" rx="2.5" fill="#dfe7fb" stroke="#1b2d55" stroke-width="2"/></g><rect x="50" y="76" width="26" height="34" rx="2.5" fill="#fff" stroke="#1b2d55" stroke-width="2"/>' + _bars(55, 84, 16, 3, 5.5, '#8ea6dc') + '<rect x="55" y="100" width="16" height="5" rx="1.5" fill="#965b00"/>'
                 '<circle cx="96" cy="91" r="17" fill="#fff" stroke="#1b2d55" stroke-width="4"/><path d="M96 80v11l8 5" fill="none" stroke="#c4421f" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="96" cy="91" r="2" fill="#1b2d55"/>',
        # q5: a book publisher at the bank
        'e8bnk': '<rect width="120" height="120" fill="#dbe8f9"/><rect y="98" width="120" height="22" fill="#a9c6ec"/>'
                 '<path d="M52 40l31-22 31 22z" fill="#1b2d55"/><rect x="54" y="40" width="58" height="7" fill="#27447f"/><circle cx="83" cy="32.5" r="6.2" fill="#ffd37a"/><text x="83" y="36.2" text-anchor="middle" font-size="9.5" font-weight="800" fill="#6b4700">₪</text>'
                 '<g fill="#fff" stroke="#1b2d55" stroke-width="2"><rect x="58" y="48" width="8" height="42"/><rect x="72" y="48" width="8" height="42"/><rect x="86" y="48" width="8" height="42"/><rect x="100" y="48" width="8" height="42"/></g><rect x="52" y="90" width="62" height="5" fill="#27447f"/><rect x="48" y="95" width="70" height="6" fill="#1b2d55"/>'
                 '<g stroke="#1b2d55" stroke-width="1.8"><rect x="6" y="92" width="44" height="12" rx="2.5" fill="#c4421f"/><rect x="10" y="80" width="38" height="12" rx="2.5" fill="#ffd37a"/><rect x="5" y="68" width="42" height="12" rx="2.5" fill="#0f9d90"/><rect x="11" y="56" width="34" height="12" rx="2.5" fill="#6d4df2"/></g><path d="M13 92v12M17 80v12M12 68v12M18 56v12" stroke="#fff" stroke-width="2.4"/>'
                 '<path d="M28 50q-9-8-20-5V26q11-3 20 5q9-8 20-5v19q-11-3-20 5z" fill="#fff" stroke="#1b2d55" stroke-width="2.2" stroke-linejoin="round"/><path d="M28 31v19" stroke="#1b2d55" stroke-width="2"/><path d="M13 32q6-1 11 3M13 38q6-1 11 3M43 32q-6-1-11 3M43 38q-6-1-11 3" fill="none" stroke="#8ea6dc" stroke-width="2" stroke-linecap="round"/>',
        # part 7: the same sheet, and a page of writing next to it
        'e8wri': '<rect width="120" height="120" fill="#eaf0fd"/><rect y="98" width="120" height="22" fill="#d3def8"/>'
                 '<rect x="60" y="16" width="52" height="60" rx="4" fill="#fff" stroke="#1b2d55" stroke-width="2.6"/><rect x="60" y="16" width="52" height="12" rx="3" fill="#217346"/><path d="M60 40h52M60 52h52M60 64h52M77 28v48M95 28v48" stroke="#b9c4dd" stroke-width="1.8"/><rect x="78" y="41" width="16" height="10" fill="#ffe08a"/><rect x="96" y="53" width="15" height="10" fill="#cdeed8"/>'
                 '<rect x="10" y="36" width="58" height="72" rx="4" fill="#fffdf6" stroke="#1b2d55" stroke-width="2.6"/><path d="M58 37v70" stroke="#ff9d86" stroke-width="1.8"/>' + ''.join(f'<path d="M{x} {y}H53" stroke="#27447f" stroke-width="3" stroke-linecap="round"/>' for x, y in ((18, 50), (22, 60), (17, 70), (30, 80))) + '<path d="M17 90h36M17 100h36" stroke="#d3dcf0" stroke-width="2"/>'
                 '<g transform="rotate(42 30 82)"><rect x="25.5" y="44" width="9" height="30" rx="2" fill="#ff6a4d" stroke="#1b2d55" stroke-width="2"/><path d="M25.5 74h9l-4.500 9z" fill="#ffd37a" stroke="#1b2d55" stroke-width="2" stroke-linejoin="round"/></g>',
        # the next meeting: money and time
        'e8tvm': '<rect width="120" height="120" fill="#eaf0fd"/><rect y="98" width="120" height="22" fill="#d3def8"/><circle cx="60" cy="38" r="26" fill="#fff" stroke="#1b2d55" stroke-width="5"/><path d="M60 21v17l12 8" fill="none" stroke="#ff6a4d" stroke-width="4.400" stroke-linecap="round" stroke-linejoin="round"/><circle cx="60" cy="38" r="3" fill="#1b2d55"/><path d="M60 16v3M60 57v3M38 38h3M79 38h3" stroke="#1b2d55" stroke-width="2.6"/>'
                 + ''.join(f'<ellipse cx="{x}" cy="{98 - i * 6}" rx="14" ry="5" fill="{"#ffd37a" if i % 2 == 0 else "#ffe1a1"}" stroke="#965b00" stroke-width="1.8"/>' for x, n in ((100, 2), (60, 4), (20, 7)) for i in range(n)) + '<path d="M6 110h108" stroke="#1b2d55" stroke-width="3" stroke-linecap="round"/>',
    })
    exec(open(os.path.join(H, 'toons8.py'), encoding='utf8').read())   # the cartoon cast (24.12.2026) redraws the scenes
    _SC = {1: 'e8kit', 2: 'e8mic', 3: 'e8std', 4: 'e8bil', 5: 'e8bnk'}
    _JK = {0: 'ועדת האשראי יצאה מהמעטפה. הראש של הבנקאי עדיין לא', 1: 'שתי אצבעות: מספר הלקוחות ששילמו בזמן', 2: 'פודקאסט ההון העצמי: המון אהבה, אפס מזומן',
           3: 'הבקבוק הוורוד: הנכס הכי נזיל באולפן', 4: 'הבנקאי שוב נחתך מהתמונה. כמו מסגרת האשראי', 5: 'ביטחונות להלוואה: ארבעה ספרים וקבנוס אחד', 6: 'כותבים בעיפרון. הקבנוס הוא לא כלי כתיבה'}
    for _s in SL:
        # openers: the scene of the company, and the question number on its own line in the colour of the question
        if _s['kind'] == 'opener' and _s.get('art'):
            _q = _s['part'] - 1
            _s['art'] = (_SC.get(_q) or {0: 'e8env', 6: 'e8wri'}[_q], _JK[_q])
            _s['h'] = re.sub(r'^(שאלה )(\d)(:) ', r'<span class="pq">\1<b>\2</b><i>\3</i></span>', _s['h'])
        # every slide of a question carries its class (the colour), and its stage bar moves from the body to the top line of the slide
        _m = re.match(r'[qfxw](\d)', _s['id'])
        if _m and _s['kind'] == 'slide':
            _s['cls'] = f'{_s["cls"]} qk{_m.group(1)}'
            _b = re.match(r'<div class="strip8".*?</div>', _s['body'], re.S)
            if _b: _s['kick'] = _b.group(0); _s['body'] = _s['body'][_b.end():]
    # the cover: the title breaks where the sentence breaks, and the five companies stand under it
    LMETA['h1'] = (LMETA['h1'][0], LMETA['h1'][1].replace('ב-Excel', '<bdi class="nw8">ב-Excel</bdi>'))
    LMETA['sub'] += '<span class="cv8">' + ''.join(f'<span class="cvc" style="--qc:{QCOL[_q]}">{_svg(TOONS[_SC[_q].replace('e8', 'c8')])}<b><i>{_q}</i>{QN[_q]}</b></span>' for _q in QN) + '</span>'
    for _s in SL:
        if _s['id'] == 's-how':
            _n8 = iter(range(5)); _s['body'] = re.sub(r'<svg\b[^>]*>.*?</svg>', lambda m: _how(next(_n8)).replace('<svg ', '<svg class="hwp" ', 1), _s['body'], flags=re.S)
        if re.fullmatch(r'w[1-5]', _s['id']): _s['body'] = re.sub(r'(<textarea\b.*?</textarea>)', lambda m: '<div class="tw8">' + m.group(1) + _peek8(int(_s['id'][1])) + '</div>', _s['body'], flags=re.S)
        if _s['id'] in ('f1', 'f2', 'f3', 'f4', 'f5b'): _s['body'] += _pause8(_s['id'])
        if _s['id'] == 'x1b': _s['body'] += _stripe8()
        if _s['id'] == 'x3c': _s['body'] += _window8()
        if _s['id'] == 'f1b': _s['body'] = _s['body'].replace('<div class="lt9"></div>', '<div class="lc9">' + _lens8() + '</div><div class="lt9"></div>', 1)
        if _s['id'] == 's-check': _s['body'] = _s['body'].replace('<div class="ko8"></div>', '<div class="ko8"></div><div class="wv8">' + _wave() + '</div>')
    LMETA['next_t'] += '<span class="en8">' + _svg(TOONS['e8tvm']) + '</span>'
    # the same five questions as a questionnaire, next to a direct solution (24.12.2026)
    LMETA['next_t'] += ('<span class="ex8"><b>לא התחברתם לפתרון ההדרגתי במצגת?</b> אותן חמש שאלות מחכות כשאלון רציף, ולידו פתרון ישיר: רואים את השאלה, ורואים איך עונים.<span>'
                        + ''.join(f'<a href="../../materials/{f}.pdf" target="_blank" rel="noopener">{t}</a>' for f, t in (('exam-style-questions', 'השאלון'), ('exam-style-solutions-short', 'פתרון קצר: מה כותבים בתשובה'), ('exam-style-solutions-full', 'פתרון מלא, צעד אחר צעד'))) + '</span></span>')
