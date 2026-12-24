# The five questions of meeting 8 as an exam-style form, with two solution files (full and short).
# Run: python3 build_exam.py [git ref of content_e8.py, default HEAD; WORK = the file as it is now]  ->  ../materials/exam-style-*.pdf
# Texts, data, points, formulas and results are read from content_e8.py. Only the short guidance lines (FULL, KEY) are written here.
import os, re, shutil, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
REF = sys.argv[1] if len(sys.argv) > 1 else 'HEAD'
OUTD = os.path.abspath(os.path.join(H, '..', 'materials'))
FONTS = os.path.join(H, '..', '..', 'iit-build', 'fonts')  # David is not committed
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
HOOK = '''
REC = dict(q={}, board={}, big={}, ow={})
def _wr(f, k, key):
    def g(*a, **kw):
        REC[k][a[key]] = (a, kw); return f(*a, **kw)
    return g
QSH = _wr(QSH, 'q', 0); BOARD = _wr(BOARD, 'board', 0); BIG = _wr(BIG, 'big', 0); OW = _wr(OW, 'ow', 0)
'''


def R(f):
    if f == 'content_e8.py':
        t = open(os.path.join(H, f), encoding='utf8').read() if REF == 'WORK' else subprocess.run(['git', '-C', H, 'show', f'{REF}:_build/content_e8.py'], capture_output=True, text=True, check=True).stdout
        assert t.count('\n_HF = NAVY\n') == 1
        return t.replace('\n_HF = NAVY\n', '\n' + HOOK + '\n_HF = NAVY\n')
    return open(os.path.join(H, f), encoding='utf8').read()


MODE = 'pdf'; LESSON = 8
exec(R('content_a.py'))
SP = {s['sid']: s for s in XSPECS}
LET = 'אבגדהו'
from openpyxl.utils import get_column_letter as CL, column_index_from_string as CI

# ---------------------------------------------------------------- helpers
def FV(sid, c, neg=True):
    v = SP[sid]['vals'].get(c)
    if v is None: return ''
    if isinstance(v, (int, float)) and not neg: v = abs(v)
    s = v if isinstance(v, str) else _fmtx(v, SP[sid]['fmt'].get(c, ''))
    return f'({s[1:]})' if s.startswith('−') else s


def T(s):
    """Text markup: {x1!D11} is a cell of the deck's solution, {|x1!D3|} its absolute value, `=B2` a formula."""
    s = re.sub(r'\{\|(\w+)!([A-Z]+\d+)\|\}', lambda m: FV(m[1], m[2], False), s)
    s = re.sub(r'\{(\w+)!([A-Z]+\d+)\}', lambda m: FV(m[1], m[2]), s)
    s = re.sub(r'(?<=[א-ת])-(?=[A-Z]\d)', '-\u2060', s)  # keep the prefix and the cell name on one line
    out = []
    for i, p in enumerate(s.replace('$', '¤').split('`')):
        out.append(XL(p) if i % 2 else TX(p))
    return ''.join(out)


def cells(block):
    a, b = block.split(':'); (c1, r1), (c2, r2) = (re.match(r'([A-Z]+)(\d+)', x).groups() for x in (a, b))
    return CI(c1), int(r1), CI(c2), int(r2)


def BLK(sid, block, mark=None):
    """A piece of the sheet with its column letters and row numbers. 'A1:B2,A5:B9' joins rows of the same columns."""
    sp = SP[sid]; val = sp['vals']; num = {re.match('[A-Z]+', c)[0] for c in sp['fmt']}
    parts = [cells(x) for x in block.split(',')]; c1, _, c2, _ = parts[0]
    rows = [r for p in parts for r in range(p[1], p[3] + 1)]
    cols = [CL(c) for c in range(c1, c2 + 1)]; look = sp.get('look') or {}; span = {}  # merged titles and group headings of a formal statement
    for x, y in sp.get('merge') or []:
        (a1, r1), (a2, _) = (re.match(r'([A-Z]+)(\d+)', q).groups() for q in (x, y)); span[x] = CI(a2) - CI(a1) + 1
        for q in range(CI(a1) + 1, CI(a2) + 1): span[f'{CL(q)}{r1}'] = 0
    dark = lambda x: sum(int(x.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)) < 380
    h = '<table class="xs"><tr><th class="cn"></th>' + ''.join(f'<th class="cn">{c}</th>' for c in cols) + '</tr>'
    for r in rows:
        hd, bold = set(), set(); lab = ''
        for i, c in enumerate(cols):
            v = val.get(f'{c}{r}')
            if isinstance(v, str) and v and v != '?' and (r in sp['head'] or r == 1 or (sid == 'f1' and r == 2) or (c in num and f'{c}{r}' not in look)):
                hd.add(c)
                if i and isinstance(val.get(f'{cols[i-1]}{r}'), str): hd.add(cols[i - 1])
            if isinstance(v, str): lab = v
            if re.match(r'(סך|רווח)', lab or ''): bold.add(c)
        hd |= {c for c in cols if (sid, f'{c}{r}') in {('x4', 'E8'), ('x4', 'F8')} or (f'{c}{r}' in look and dark(look[f'{c}{r}']))}
        h += f'<tr><td class="rn">{r}</td>'
        for c in cols:
            a = f'{c}{r}'; v = val.get(a); k = []
            if span.get(a) == 0: continue
            if c in hd: k.append('hd')
            elif a in look: k.append('gh')
            elif c in bold and v not in (None, ''): k.append('b')
            if a in sp['sol'] and v is not None and c not in hd and not isinstance(v, str): k.append('sv' if mark is None or a in mark else 'sv0')
            if isinstance(v, (int, float)) or v == '?': k.append('num')
            t = '' if v is None else TX(v) if isinstance(v, str) else f'<span class="n">{FV(sid, a)}</span>'
            h += f'<td class="{" ".join(k)}"' + (f' colspan="{span[a]}"' if a in span else '') + (f' style="{"text-align:center;" if a in span else ""}{"background:#" + look[a].lstrip("#") if a in look else ""}"' if a in span or a in look else '') + f'>{t}</td>'
        h += '</tr>'
    return h + '</table>'


def SHEETS(bl, mark=None):
    """bl: list of (sid, block); a list inside the list stacks blocks one under the other."""
    f = lambda x: ('<div class="stk">' + ''.join(BLK(s, b, mark) for s, b in x) + '</div>') if isinstance(x, list) else BLK(*x, mark)
    wide = any(isinstance(x, tuple) and SP[x[0]]['cols'] > 10 and x[1].count('M') for x in bl)
    return f'<div class="sh{" wide" if wide else ""}">' + ''.join(f(x) for x in bl) + '</div>'


def rel(f, cell):
    c0, r0 = re.match(r'([A-Z]+)(\d+)', cell).groups()
    return re.sub(r'(\$?)([A-Z]{1,2})(\$?)(\d+)', lambda m: ('C' + (m[2] if m[1] else str(CI(m[2]) - CI(c0)))) + ('R' + (m[4] if m[3] else str(int(m[4]) - int(r0)))), f)


def groups(sid, cl):
    """Dragged formulas become one line: first cell, last cell, and the formula of each."""
    sol = SP[sid]['sol']; out = []
    for c in cl:
        col, r = re.match(r'([A-Z]+)(\d+)', c).groups(); k = rel(str(sol[c]), c)
        if out and out[-1]['k'] == k and out[-1]['col'] == col and int(r) == out[-1]['r'] + 1:
            out[-1]['c'].append(c); out[-1]['r'] = int(r)
        else: out.append(dict(k=k, col=col, r=int(r), c=[c]))
    return [g['c'] for g in out]


CELLN = lambda sid, c: c[0] if isinstance(c, tuple) else c


def STEPS(sid, idx):
    """The solution steps of a big sheet: cell, formula, result and reason."""
    a, kw = REC['big'][sid]; sol = SP[sid]['sol']
    h = '<table class="st"><thead><tr><th>צעד</th><th>תא</th><th>נוסחה</th><th>תוצאה</th><th>למה</th></tr></thead>'
    for n, i in enumerate(idx, 1):
        s = a[8][i - 1]; cl = [CELLN(sid, c) for c in s['cells']]; gs = groups(sid, cl)
        rows = []
        for g in gs:
            if len(g) > 2:
                rows.append((f'<span class="n">{g[0]}</span> עד <span class="n">{g[-1]}</span>', f'{XL(sol[g[0]])}<em>וגוררים עד {XL(sol[g[-1]])}</em>',
                             '<span class="mu">' + ', '.join(f'<span class="n">{FV(sid, c)}</span>' for c in g) + '</span>' if len(g) < 5 else
                             f'<span class="n">{FV(sid, g[0])}</span><em>והשאר בעמודה <span class="n">{re.match("[A-Z]+", g[0])[0]}</span></em>'))
            else:
                rows += [(f'<span class="n">{c}</span>', XL(sol[c]), f'<span class="n">{FV(sid, c)}</span>') for c in g]
        h += '<tbody>'
        for j, (c, f, v) in enumerate(rows):
            h += '<tr>' + (f'<td class="k" rowspan="{len(rows)}">{n}</td>' if not j else '') + f'<td class="c">{c}</td><td class="f">{f}</td><td class="v">{v}</td>' + (f'<td class="w" rowspan="{len(rows)}">{T(s["note"])}</td>' if not j else '') + '</tr>'
        h += '</tbody>'
    return h + '</table>'


def LINK(p): return f'מפגש {p[0]}, שקף {p[1]}: {p[3]}'


def LINKS(ls):
    seen, out = set(), []
    for p in ls:
        if tuple(p[:2]) not in seen: seen.add(tuple(p[:2])); out.append(T(LINK(p)))
    return f'<p class="ln"><b>איפה נלמד</b> {" · ".join(out)}</p>'


def TXTABLE():
    a, kw = REC['board']['f1']; hd = SP['f1']['vals']
    h = '<table class="st tx"><thead><tr><th>עסקה</th><th>מה רושמים</th><th>למה</th><th>נלמד</th></tr></thead>'
    for t in a[3]['tx']:
        w = ''.join(f'<div><b>{hd[x["col"] + "2"]}</b> <span class="n">{_fmtx(x["v"], "acc0")}</span></div>' for x in t.get('fx', [])) or '<div><b>לא רושמים</b></div>'
        y = ' '.join(T(x['why']) for x in t.get('fx', [])) or T(t['why'])
        h += f'<tbody><tr><td>{T(t["lab"])}<em>שורה <span class="n">{t["row"]}</span></em></td><td class="mv">{w}</td><td>{y}</td><td class="lk">מפגש <span class="n">{t["pk"][0]}</span>, שקף <span class="n">{t["pk"][1]}</span></td></tr></tbody>'
    return h + '</table>'


def SORT(sid, heads, where=None):
    a, kw = REC['board'][sid]; v = SP[sid]['vals']; cfg = a[3]; col = {'f2': 'B', 'f4': 'D', 'f5b': 'D'}[sid]
    h = f'<table class="st so"><thead><tr>' + ''.join(f'<th>{x}</th>' for x in heads) + '</tr></thead>'
    for it in cfg['items']:
        r = it['lab'][1:]  # the label is a cell of column A
        to = where[it['to']] if where else cfg['sections'][it['to']]['name']
        h += f'<tbody><tr><td>{T(v["A" + r])}</td><td class="v"><span class="n">{FV(sid, col + r)}</span></td><td><b>{T(to)}</b></td><td>{T(it["why"])}</td><td class="lk">מפגש <span class="n">{it["pk"][0]}</span>, שקף <span class="n">{it["pk"][1]}</span></td></tr></tbody>'
    return h + '</table>'


def RATIO(sid, rows):
    a, kw = REC['board'][sid]; sp = SP[sid]; sol = sp['sol']; why = {}
    for s in a[3]['steps']: why.setdefault(int(s['cell'][1:]), []).append(s['why'])
    c1 = a[3]['steps'][0]['cell'][0]; c0, c2, c3 = (chr(ord(c1) + k) for k in (-1, 1, 2)); n1, n2 = sp['vals'][c1 + '1'], sp['vals'][c2 + '1']
    h = f'<table class="st"><thead><tr><th>שורה</th><th>מה מחשבים</th><th>{TX(n1)}</th><th>{TX(n2)}</th><th>תוצאה</th><th>למה</th></tr></thead>'
    for r in rows:
        f = lambda c: f'{XL(sol[c + str(r)])}<em><span class="n">{FV(sid, c + str(r))}</span></em>'
        w = [x for x in dict.fromkeys(why[r]) if not (x.startswith('המכנה זהה') and r > rows[0])]
        h += f'<tbody><tr><td class="k">{r}</td><td><b>{TX(sp["vals"][c0 + str(r)])}</b></td><td class="f">{f(c1)}</td><td class="f">{f(c2)}</td><td class="f">{f(c3)}</td><td class="w">{" ".join(T(x) for x in w)}</td></tr></tbody>'
    return h + '</table>'


def FT(sid, rows):
    """Formulas that the sheet itself holds (totals): cell, formula, result and reason."""
    sp = SP[sid]; f = lambda c: sp['sol'].get(c) or sp['data'][c]
    return ('<table class="st"><thead><tr><th>שורה בדוח</th><th>תא</th><th>נוסחה</th><th>תוצאה</th><th>למה</th></tr></thead>' + ''.join(
        f'<tbody><tr><td><b>{TX(sp["vals"]["D" + c[1:]])}</b></td><td class="c"><span class="n">{c}</span></td><td class="f">{XL(f(c))}</td><td class="v"><span class="n">{FV(sid, c)}</span></td><td class="w">{T(w)}</td></tr></tbody>' for c, w in rows) + '</table>')


def TRAPS(sid, cl):
    a, kw = REC['big'][sid]; out = []
    for c in cl:
        for f, m in kw['traps'][c]: out.append(f'בתא <span class="n">{c}</span> נרשם {XL(f)}. {T(m)}')
    return out


def BIGPK(sid): return [PK(p[0], p[1]) for p in REC['big'][sid][1]['pk']]


# ---------------------------------------------------------------- guidance per requirement (full version)
B1, B2 = REC['board']['f2'][0][3], None
f2n = {k: v['name'] for k, v in REC['board']['f2'][0][3]['sections'].items()}
for k in ('rev', 'cogs', 'sell', 'ga', 'fin'): f2n[k] = 'רווח והפסד: ' + f2n[k]
for k in ('ca', 'nca', 'cl', 'ncl', 'eq'): f2n[k] = 'מאזן: ' + f2n[k]
f5n = {'src': 'מקור', 'use': 'שימוש'}
X1A, X4D = 'A1:B17', 'A1:D6'
FULL = {
 (1, 0): dict(
    ask='לרשום ליד כל עסקה איזה חשבון השתנה, בכמה ובאיזה כיוון. סכום כל עמודה הוא היתרה ל-31.12.2026, ובהכנסות ובהוצאות הוא הסכום של כל השנה.',
    how='לכל עסקה שלוש שאלות: איזה נכס השתנה? איזו התחייבות השתנתה? האם הבעלים התעשרו או נעשו עניים יותר? פלוס כשהחשבון גדל, מינוס (בסוגריים) כשהוא קטן.',
    sh=[('f1', 'A1:M18')], body=lambda: TXTABLE(),
    chk='עמודה M היא נכסים פחות התחייבויות והון, למשל בשורה 3: `=SUM(B3:E3)-SUM(F3:L3)`. היא חייבת להיות 0 בכל שורה. שורה 17 מסכמת כל עמודה, למשל המזומן: `=SUM(B3:B16)`, {f1!B17}. שורה 18 מסכמת כל קבוצה: נכסים {f1!B18}, מול התחייבויות {f1!F18} והון עצמי {f1!I18}.',
    trap=['קניית מלאי נרשמת כהוצאה. המלאי הוא נכס, ורק מה שנמכר, 64,000, הוא הוצאה.', 'החוזה עם המכללה (עסקה 14) נרשם כהכנסה. עוד לא נמסר דבר ולא שולם דבר, ולכן השורה ריקה.'],
    pk=lambda: [PK(3, 'r2-ask')]),
 (1, 1): dict(
    ask='לסדר את ההכנסות ואת ההוצאות מהטבלה לפי מבנה הדוח, מהמכירות ועד הרווח הנקי.',
    how='סך עמודת ההוצאות בטבלה הוא מספר אחד, והדוח מציג כל סוג של הוצאה בשורה נפרדת. לכן לוקחים מהעמודה כל שורה בנפרד, לפי העסקאות. ההוצאות במינוס, ולכן כל שורת רווח היא חיבור של מה שמעליה.',
    sh=[('x1', 'A1:C14'), ('x1', 'E1:F14')], body=lambda: STEPS('x1', range(1, 8)),
    chk='הדרך הקצרה, ישר מהטבלה של סעיף א: סך ההכנסות {f1!K17} וסך ההוצאות {f1!L17}. יחד {x1!B13}, אותו רווח נקי כמו בדוח.',
    trap=lambda: TRAPS('x1', ['F4', 'F8', 'F13']), pk=lambda: BIGPK('x1')),
 (1, 2): dict(
    ask='לרשום מה יש לחברה ומי מימן אותו, ביום אחד: 31.12.2026. נכסים מימין, התחייבויות והון עצמי משמאל.',
    how='היתרות הן שורת הסיכום של הטבלה: סך של עמודה שלמה. בכל יתרה שואלים: האם היא תהפוך למזומן, או תשולם, בתוך שנה? אם כן, היא שוטפת. לכל קבוצה כותרת וסיכום ביניים. עודפים לסוף השנה: עודפים לתחילת השנה, ועוד הרווח הנקי, פחות דיבידנד.',
    sh=[('x1b', 'A1:C15'), ('x1b', 'E1:H17')], body=lambda: STEPS('x1b', range(1, 10)),
    chk='דרישת האיזון, תא F17: סך הנכסים {x1b!F16} פחות סך ההתחייבויות וההון {x1b!H16}. ההפרש 0.',
    trap=['שוכחים את העודפים, והמאזן לא מאוזן בדיוק ברווח הנקי, {x1!F14}. העודפים שווים לרווח של השנה רק כי החברה הוקמה השנה. בחברה ותיקה מתחילים מהעודפים של תחילת השנה.'],
    pk=lambda: BIGPK('x1b')),
 (1, 3): dict(
    ask='שלושה יחסים: אחד מדוח רווח והפסד, ושניים מהמאזן.',
    how='שיעור רווח נקי: רווח נקי חלקי מכירות. יחס שוטף: נכסים שוטפים חלקי התחייבויות שוטפות. יחס מזומן: מזומן חלקי התחייבויות שוטפות.',
    sh=[('x1r', 'A1:C7'), ('x1r', 'E1:H4')], body=lambda: STEPS('x1r', [1, 2, 3]),
    chk='יחס המזומן, {x1r!H4}, קטן מהיחס השוטף, {x1r!H3}. כך חייב להיות: הוא סופר רק חלק מהנכסים השוטפים.',
    trap=['מוסיפים את ההלוואה, {x1b!H8}, למכנה. היא תיפרע אחרי 2027, ולכן אינה התחייבות שוטפת.'],
    pk=lambda: [PK(4, 'k-ver'), PK(5, 's-cr-def'), PK(5, 's-q-def')]),
 (2, 0): dict(
    ask='לשייך כל יתרה לדוח הנכון ולשורה הנכונה בו.',
    how='שאלה ראשונה: האם הסכום נצבר לאורך השנה (רווח והפסד) או נמדד ביום אחד (מאזן)? שאלה שנייה, רק במאזן: האם הוא יהפוך למזומן, או ישולם, בתוך שנה?',
    sh=[], body=lambda: SORT('f2', ['היתרה', 'ש״ח', 'לאן', 'למה', 'נלמד'], f2n),
    chk='ברשימה 19 יתרות. כל אחת מופיעה פעם אחת בלבד, בדוח אחד.',
    trap=['המנויים ששולמו מראש נרשמים כהכנסה. הכסף התקבל, אבל השירות יינתן ב-2027, ולכן זו התחייבות שוטפת.', 'שכר העורכים והמקליטים נרשם בהנהלה וכלליות. הם מייצרים את מה שנמכר, ולכן זו עלות המכירות.'],
    pk=lambda: []),
 (2, 1): dict(
    ask='להשלים את דוח רווח והפסד עד הרווח הנקי, ואז למצוא את היתרה ששכחו: העודפים.',
    how='הרווח הנקי: הכנסות פחות כל ההוצאות, ופחות מס של 23%. העודפים: סך הנכסים ידוע, וכל המקורות האחרים ידועים. מה שחסר הוא העודפים.',
    sh=[('f2', 'PL'), ('x2', 'D1:H17'), ('x2', 'J1:K6')],
    body=lambda: '<h4>הרווח הנקי: ההוצאות במינוס, ולכן מחברים</h4>' + FT('f2', [('E4', 'הכנסות פחות עלות המכירות.'), ('E7', 'פרסום ועמלות.'), ('E10', 'שכר דירה, ביטוח והנהלת חשבונות.'), ('E11', 'אחרי מכירה ושיווק, הנהלה וכלליות.'), ('E13', 'אחרי הריבית על ההלוואות.'),
                   ('E14', 'המס הוא 23% מהרווח לפני מסים.'), ('E15', 'מה שנשאר לבעלים.')]) + '<h4>העודפים: היתרה שחסרה כדי שהמאזן יתאזן</h4>' + STEPS('x2', [1, 2]),
    chk='תא H17, סך ההתחייבויות וההון העצמי, שווה לתא E17, סך הנכסים: {x2!H17}.',
    trap=lambda: TRAPS('x2', ['H15']), pk=lambda: BIGPK('x2')[:1]),
 (2, 2): dict(
    ask='לחשב לאן הלך כל שקל של מכירות: ניתוח אנכי של דוח רווח והפסד.',
    how='מחלקים כל שורה במכירות. הבסיס קבוע, ולכן שמים $ לפני מספר השורה, B$2, וגוררים למטה.',
    sh=[('x2', 'A1:C15')], body=lambda: STEPS('x2', [3, 4, 5]),
    chk='עלות המכירות, {x2!C3}, ועוד הרווח הגולמי, {x2!C4}, הם 100% מהמכירות.',
    trap=['גוררים בלי $. הבסיס זז לשורה הבאה, וכל האחוזים שמתחת לשורה הראשונה שגויים.'], pk=lambda: BIGPK('x2')[1:]),
 (2, 3): dict(
    ask='מבנה המאזן: כל שורה כאחוז מסך הנכסים. אחריו שלושת יחסי הנזילות.',
    how='במאזן הבסיס הוא סך הנכסים, ולא המכירות. בשלושת היחסים המכנה זהה, התחייבויות שוטפות, ורק המונה מצטמצם: כל השוטפים, בלי המלאי, רק המזומן.',
    sh=[('x2', 'D1:I17'), ('x2', 'J8:K11')], body=lambda: STEPS('x2', [6, 7, 8]),
    chk='סך ההתחייבויות, {x2!I11}, וסך ההון העצמי, {x2!I16}, הם יחד 100%. היחסים יורדים לפי הסדר: {x2!K9}, {x2!K10}, {x2!K11}.',
    trap=lambda: TRAPS('x2', ['F3', 'K10']), pk=lambda: [PK(4, 'k-bs'), PK(5, 's-cr-def'), PK(5, 's-q-def')]),
 (3, 0): dict(
    ask='שני ניתוחים לאותו דוח. אופקי: כמה כל שורה השתנתה מול 2026. אנכי: איזה חלק מהמכירות היא תופסת בכל שנה.',
    how='אופקי: השינוי חלקי השנה הקודמת. אנכי: כל שורה חלקי המכירות של אותה שנה, עם $ לפני מספר השורה.',
    sh=[('x3a', 'A1:G10')], body=lambda: STEPS('x3a', [1, 2, 3, 4, 5]),
    chk='השינויים מתחברים כמו הדוח עצמו: {x3a!D2} במכירות פחות {x3a!D3} בעלות הם {x3a!D4} ברווח הגולמי.',
    trap=lambda: TRAPS('x3a', ['E2']), pk=lambda: BIGPK('x3a')),
 (3, 1): dict(
    ask='אותם שני ניתוחים, על שני צדי המאזן: הנכסים, ואחריהם ההתחייבויות וההון העצמי.',
    how='השינוי מחושב כמו בדוח רווח והפסד. באחוזים מהמבנה הבסיס הוא סך הנכסים של אותה שנה. בצד השני הבסיס הוא סך ההתחייבויות וההון, אותו סכום.',
    sh=[('x3b', 'A1:G10'), ('x3e', 'A1:G14')], body=lambda: '<h4>הנכסים: לאן הלך הכסף</h4>' + STEPS('x3b', [1, 2, 3, 4]) + '<h4>התחייבויות והון: מי מימן</h4>' + STEPS('x3e', [1, 2, 3, 4, 5]),
    chk='סך הנכסים גדל ב-{x3b!D10}, וגם סך ההתחייבויות וההון גדל ב-{x3e!D14}.',
    trap=lambda: TRAPS('x3b', ['E3']), pk=lambda: BIGPK('x3b')),
 (3, 2): dict(
    ask='שלושה יחסי נזילות, לשתי השנים: שישה חישובים.',
    how='לכל יחס רושמים מונה, מכנה ותוצאה. המכנה תמיד זהה: סך ההתחייבויות השוטפות. רק המונה מצטמצם.',
    sh=[('f3', 'A1:F14'), ('f3', 'H1:K7')], body=lambda: RATIO('f3', range(2, 8)),
    chk='בכל שנה השוטף גדול מהמהיר, והמהיר גדול מהמזומן. שלושתם ירדו.',
    trap=['משאירים את המלאי במונה של היחס המהיר. המלאי צריך קודם להימכר, ולכן הוא לא נכלל.'],
    pk=lambda: [PK(5, 's-cr-def'), PK(5, 's-q-def')]),
 (3, 3): dict(
    ask='לבדוק איך כל פעולה משנה את שני היחסים. כל פעולה בעמודה משלה, ליד המצב היום.',
    how='כל פעולה משנה שני מקומות באותו סכום. קודם מעדכנים את היתרות, אחר כך מחשבים מחדש את הסכומים ואת היחסים.',
    sh=[('x3c', 'A1:E13')], body=lambda: STEPS('x3c', [1, 2, 3, 4, 5, 6, 7]),
    chk='בפעולה ב סך הנכסים השוטפים נשאר {x3c!D7}: הלקוחות הפכו למזומן.',
    trap=lambda: TRAPS('x3c', ['D3', 'E2']), pk=lambda: BIGPK('x3c')),
 (4, 0): dict(
    ask='לחלק את תשע החשבוניות לארבע קבוצות לפי מספר הימים, ולסכם כל קבוצה.',
    how='מסתכלים רק על עמודת הימים. סוג הלקוח יהיה חשוב בסעיף ד, לא כאן.',
    sh=[('f4', 'A1:D11'), ('f4', 'F1:I12')], body=lambda: SORT('f4', ['החשבונית', 'אלפי ש״ח', 'לאן', 'למה', 'נלמד']),
    chk='ארבע הקבוצות יחד, {f4!G12}, שוות לסך הלקוחות, {f4!D11}.',
    trap=['ממיינים לפי סוג הלקוח ולא לפי הימים. המשרד הממשלתי בדרום, 50 ימים, שייך לקבוצה 31 עד 60.'], pk=lambda: []),
 (4, 1): dict(
    ask='כמה מתוך {x4!B6} אלפי ש״ח צפוי באמת להגיע לקופה, ואיזה אחוז זה מסך הלקוחות.',
    how='מכפילים כל קבוצה באחוז הגבייה שלה, מסכמים, ורק אז מחלקים בסך הלקוחות.',
    sh=[('x4', 'A1:D6')], body=lambda: STEPS('x4', [1, 2]),
    chk='האחוז הממוצע, {x4!C6}, נמצא בין האחוז הנמוך, {x4!C5}, לגבוה, {x4!C2}.',
    trap=lambda: TRAPS('x4', ['C6']), pk=lambda: BIGPK('x4')[:1]),
 (4, 2): dict(
    ask='שלושת היחסים לפי המאזן, ואחריהם היחס המציאותי: מה באמת יגיע לקופה, חלקי ההתחייבויות השוטפות.',
    how='בונים שתי עמודות לנכסים השוטפים: במאזן, ומה יגיע לקופה. שלושת היחסים הרגילים מהעמודה הראשונה, המציאותי מהשנייה. החסר: התחייבויות פחות מה שיגיע.',
    sh=[[('x4', 'A8:D12'), ('x4', 'A6:D6')], ('x4', 'E1:F5'), ('x4', 'E8:F13')], body=lambda: STEPS('x4', [3, 4, 5, 6]),
    chk='יחס מציאותי מתחת ל-1, {x4!F12}, אומר שחסר כסף. ואכן חסרים {x4!F13}.',
    trap=['מכפילים גם את ההתחייבויות באחוזי הגבייה. האחוזים חלים על הנכסים. את החובות משלמים במלואם.'],
    pk=lambda: BIGPK('x4')[:1] + [PK(5, 's-cr-def'), PK(5, 's-q-def')]),
 (4, 3): dict(
    ask='שני חישובים: כמה ימי מכירות נמצאים אצל הלקוחות, ואיזה חלק מהחוב כבר עבר את המועד שבחוק.',
    how='ימי לקוחות: הלקוחות חלקי המכירות ביום. לחוק: לכל חשבונית משווים את הימים למועד המרבי של סוג הלקוח. ממשלה 30, רשות מקומית 45, עסק פרטי שלא סיכם אחרת 45.',
    sh=[('x4', 'G1:J12'), [('x4', 'A10:B10'), ('x4', 'E6:F6,E14:F14')]], body=lambda: STEPS('x4', [7, 8]),
    chk='החשבוניות שבזמן, 195, ועוד אלה שעברו את המועד, {x4!J11}, הן יחד {x4!B6}.',
    trap=lambda: TRAPS('x4', ['J11']), pk=lambda: [PK(7, 's-dso-def')] + BIGPK('x4')[1:]),
 (5, 0): dict(
    ask='למצוא שתי יתרות שנמחקו, בעזרת שני יחסים שנשארו: ימי לקוחות 80 ויחס שוטף 1.60.',
    how='הולכים מהיחס אל היתרה. ימי לקוחות נותנים את הלקוחות. היחס השוטף נותן את סך הנכסים השוטפים. מה שנשאר אחרי הלקוחות והמלאי הוא המזומן.',
    sh=[('f5', 'A1:C10'), ('f5', 'E1:I4')], body=lambda: RATIO('f5', [2, 3, 4]),
    chk='מזומן {f5!C6}, לקוחות {f5!C4} ומלאי {f5!C5} הם יחד {f5!H3}. חלקי התחייבויות שוטפות {f5!C8}: {f5!C10}, כמו בנתונים.',
    trap=['מחשבים את הלקוחות לפי עלות המכירות. לקוחות מודדים מול המכירות. העלות מתאימה למלאי ולספקים.'],
    pk=lambda: [PK(7, 's-dso-def'), PK(5, 's-cr-def')]),
 (5, 1): dict(
    ask='להשוות את שתי השנים: צמיחה, רווחיות, נזילות, ימים, מחזור המזומנים והכסף שתקוע בו.',
    how='קודם הימים לשתי השנים: לקוחות מול מכירות, מלאי וספקים מול עלות המכירות. אחר כך טבלה אחת, עמודה לכל שנה, ואותן נוסחאות בשתי העמודות.',
    sh=[('f5', 'E1:I1,E5:I9'), ('x5a', 'A1:D11'), ('x5a', 'E1:G10')], body=lambda: '<h4>הימים</h4>' + RATIO('f5', range(5, 10)) + '<h4>הניתוח</h4>' + STEPS('x5a', range(1, 8)),
    chk='מחזור 2027: {x5a!C9} ועוד {x5a!C10} פחות {x5a!C11} הם {x5a!G7} ימים. כפול {x5a!G8} ליום: {x5a!G9}.',
    trap=lambda: TRAPS('x5a', ['F7', 'F9']), pk=lambda: [PK(7, 's-dso-def'), PK(7, 'o-dio'), PK(7, 'o-dpo')] + BIGPK('x5a')),
 (5, 2): dict(
    ask='להסביר מאיפה בא הכסף במשך 2027 ולאן הוא הלך, לפי השינוי בכל יתרה במאזן.',
    how='מחשבים את השינוי בכל יתרה. נכס שגדל הוא שימוש בכסף. התחייבות או הון שגדלו הם מקור.',
    sh=[('f5b', 'A1:D8'), ('f5b', 'F1:I8')], body=lambda: SORT('f5b', ['השינוי', 'אלפי ש״ח', 'סוג', 'למה', 'נלמד'], f5n),
    chk='סך המקורות {f5b!G6} וסך השימושים {f5b!I6}. ההפרש 0, כי המאזן מאוזן בשתי השנים.',
    trap=['מסווגים את הגידול במזומן כמקור. המזומן הוא נכס, וגידול בו הוא שימוש: הכסף שנשאר בקופה.'], pk=lambda: []),
 (5, 3): dict(
    ask='לבדוק אם החברה יכולה להשיג את 150 אלפי ש״ח בעצמה, בלי הלוואה. לכל פעולה עמודה.',
    how='משנים את הימים, ומחשבים מהם את היתרות החדשות. כסף משתחרר כשהלקוחות או המלאי קטנים, וכשהחוב לספקים גדל.',
    sh=[('x5c', 'A1:F14')], body=lambda: STEPS('x5c', range(1, 10)),
    chk='שתי הפעולות הראשונות יחד: {x5c!C9} ועוד {x5c!D9} הם {x5c!F9}, כמו בעמודה F.',
    trap=lambda: TRAPS('x5c', ['C5', 'C9']), pk=lambda: BIGPK('x5c')),
}
# net profit block of the sorted sheet: found by its labels, so a moved row is not missed
_v = SP['f2']['vals']; _r = [int(k[1:]) for k, x in _v.items() if k[0] == 'D' and isinstance(x, str) and x]
PLB = f'D{min(_r)}:E{max(_r)}'
for d in FULL.values(): d['sh'] = [('f2', PLB) if x == ('f2', 'PL') else x for x in d['sh']]

# ---------------------------------------------------------------- short version: sheet, key formulas, one closing line
KEY = {
 (1, 0): ([('f1', 'A1:M18')], [('f1', 'B17'), ('f1', 'M3'), ('f1', 'B18')], 'סך הנכסים {f1!B18}. עסקה 14 אינה נרשמת: נחתם חוזה, ועוד לא נמסר דבר.'),
 (1, 1): ([('x1', 'E1:F14')], [('x1', 'F5'), ('x1', 'F8'), ('x1', 'F9'), ('x1', 'F10'), ('x1', 'F12'), ('x1', 'F14')], ''),
 (1, 2): ([('x1b', 'E1:H17')], [('x1b', 'F7'), ('x1b', 'F16'), ('x1b', 'H6'), ('x1b', 'H10'), ('x1b', 'H14'), ('x1b', 'H16'), ('x1b', 'F17')], 'העודפים: 0 בתחילת השנה, ועוד הרווח הנקי של השנה, {x1!F14}.'),
 (1, 3): ([('x1r', 'E1:H4')], [('x1r', 'H2'), ('x1r', 'H3'), ('x1r', 'H4')], ''),
 (2, 0): ([('f2', PLB), 'BS'], [], ''),  # filled below
 (2, 1): ([('f2', 'D1:E1,D11:E15'), ('x2', 'G1:H1,G11:H17'), ('x2', 'J1:K6')], [('f2', 'E14'), ('f2', 'E15'), ('x2', 'H15'), ('x2', 'K6')], 'רווח נקי {x2!B15}. עודפים בסוף השנה {x2!H15}, ובתחילתה {x2!K6}.'),
 (2, 2): ([('x2', 'A1:C15')], [('x2', 'C2'), ('x2', 'C15')], ''),
 (2, 3): ([('x2', 'D1:I17'), ('x2', 'J8:K11')], [('x2', 'F3'), ('x2', 'I11'), ('x2', 'K9'), ('x2', 'K10'), ('x2', 'K11')], ''),
 (3, 0): ([('x3a', 'A1:G10')], [('x3a', 'D2'), ('x3a', 'E2'), ('x3a', 'F2'), ('x3a', 'G2')], 'המכירות עלו ב-{x3a!E2}, והרווח הנקי לא השתנה.'),
 (3, 1): ([('x3b', 'A1:G10'), ('x3e', 'A1:G14')], [('x3b', 'D3'), ('x3b', 'E3'), ('x3b', 'F3'), ('x3b', 'G3'), ('x3e', 'G9')], 'המזומן ירד מ-{x3b!F3} ל-{x3b!G3} מסך הנכסים, וסך ההתחייבויות עלה מ-{x3e!F9} ל-{x3e!G9}.'),
 (3, 2): ([('f3', 'H1:K7')], [('f3', 'I2'), ('f3', 'J2'), ('f3', 'I4'), ('f3', 'I6'), ('f3', 'K2')], 'שלושת היחסים ירדו, והמזומן הכי הרבה.'),
 (3, 3): ([('x3c', 'A1:E13')], [('x3c', 'C2'), ('x3c', 'C5'), ('x3c', 'D3'), ('x3c', 'E6'), ('x3c', 'C9'), ('x3c', 'C10')], 'א: היחס השוטף עולה ל-{x3c!C9}, והקופה מתרוקנת. ב: היחס השוטף נשאר {x3c!D9}, ויחס המזומן עולה ל-{x3c!D10}. ג: שני היחסים עולים, ל-{x3c!E9} ול-{x3c!E10}.'),
 (4, 0): ([('f4', 'F1:I12')], [('f4', 'G5'), ('f4', 'G12')], ''),
 (4, 1): ([('x4', 'A1:D6')], [('x4', 'D2'), ('x4', 'D6'), ('x4', 'C6')], 'צפויים להיגבות {x4!D6} אלפי ש״ח, {x4!C6} מהחוב.'),
 (4, 2): ([('x4', 'A8:D12'), ('x4', 'E8:F13')], [('x4', 'D10'), ('x4', 'F9'), ('x4', 'F10'), ('x4', 'F11'), ('x4', 'F12'), ('x4', 'F13')], 'חסרים {x4!F13} אלפי ש״ח.'),
 (4, 3): ([('x4', 'G1:J12,G14:J14'), ('x4', 'E14:F14')], [('x4', 'F14'), ('x4', 'J11'), ('x4', 'J12')], 'חמש חשבוניות עברו את המועד: עיריית נוף, חברת ביטוח, סטארט-אפ ״זום אין״, משרד ממשלתי בדרום ומועצה אזורית.'),
 (5, 0): ([('f5', 'E1:I4')], [('f5', 'H2'), ('f5', 'H3'), ('f5', 'H4')], 'לקוחות {f5!H2}, מזומן {f5!H4}.'),
 (5, 1): ([('x5a', 'A1:D11'), ('x5a', 'E1:G10')], [('f5', 'H5'), ('f5', 'H6'), ('f5', 'H8'), ('x5a', 'D2'), ('x5a', 'F2'), ('x5a', 'F4'), ('x5a', 'F7'), ('x5a', 'F9'), ('x5a', 'G10')], 'המחזור התארך מ-{x5a!F7} ימים ל-{x5a!G7}, והכסף התקוע גדל ב-{x5a!G10}.'),
 (5, 2): ([('f5b', 'F1:I8')], [('f5b', 'G6'), ('f5b', 'I6'), ('f5b', 'G8')], 'כן, הסכומים שווים: {f5b!G6} מקורות ו-{f5b!I6} שימושים.'),
 (5, 3): ([('x5c', 'A1:F14')], [('x5c', 'C5'), ('x5c', 'C6'), ('x5c', 'C7'), ('x5c', 'C8'), ('x5c', 'C9'), ('x5c', 'C10')], 'גבייה מהירה משחררת {x5c!C9}, פחות מלאי {x5c!D9}, ספקים מאוחר יותר {x5c!E9}. גבייה ומלאי יחד: {x5c!F9}, יותר מההלוואה המבוקשת.'),
}
# the balance sheet part of the sorted sheet: assets on the right, liabilities and equity on the left
_c = sorted({re.match('[A-Z]+', k)[0] for k in SP['f2']['fmt']})
def _last(col): return max(int(re.sub('[A-Z]', '', k)) for k, x in _v.items() if re.match('[A-Z]+', k)[0] == col and x not in (None, ''))
BSB = [('f2', f'F1:G{_last("F")}'), ('f2', f'H1:I{_last("H")}')]
KEY[(2, 0)][0][1:] = BSB
FULL[(2, 0)]['sh'] = [('f2', PLB)] + BSB
WMAP = {1: [1, 2, 3, 4], 2: [1, 2, 3, 4], 3: [1, 2, 3, 2], 4: [1, 2, 3, 3], 5: [1, 2, 3, 3]}  # which task each criterion answers

# numbers written in the guidance lines, checked against the sheets
assert len(REC['board']['f2'][0][3]['items']) == 19
assert abs(SP['x4']['vals']['B6'] - SP['x4']['vals']['J11'] - 195) < 1e-9 and SP['f1']['vals']['L9'] == -64000
assert SP['f5']['vals']['C9'] == 80 and SP['f5']['vals']['C10'] == 1.6 and SP['x5c']['vals']['B14'] == 150

# ---------------------------------------------------------------- the three documents
CSS = '''
@font-face{font-family:"David";src:url("david.ttf");font-weight:400}
@font-face{font-family:"David";src:url("davidbd.ttf");font-weight:700}
@page{size:A4;margin:13mm 14mm 14mm;@bottom-center{content:counter(page) " / " counter(pages);font-family:"David";font-size:10pt;color:#5d6a86}}
:root{--ink:#16213a;--navy:#1b2d55;--coral:#ff6a4d;--mut:#5d6a86;--line:#d9d2c3;--inc:#25a65f;--qc:#1b2d55}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
html{direction:rtl}body{font-family:"David";font-size:11.6pt;line-height:1.28;color:var(--ink);margin:0}
.n{direction:ltr;unicode-bidi:isolate;white-space:nowrap}
code.xl{direction:ltr;unicode-bidi:isolate;display:inline-block;font-family:"Courier New",monospace;font-size:9.4pt;background:#eef2ff;border-radius:1mm;padding:0 1mm;font-weight:700;white-space:nowrap}
p{margin:0 0 1mm}
.hd{border:.5mm solid var(--navy);border-radius:1.5mm;margin-bottom:3mm}
.hd .top{display:flex;justify-content:space-between;background:var(--navy);color:#fff;padding:1.6mm 4mm;font-size:11.4pt}
.hd h1{margin:2.4mm 4mm 0;font-size:18pt;line-height:1.15;color:var(--navy)}
.hd .sub{margin:.6mm 4mm 1.6mm;font-size:12.6pt;color:#c4421f;font-weight:700}
.hd ul{margin:0 4mm 2mm;padding-right:5mm;font-size:11pt;line-height:1.24}
.note{background:#eef2ff;border-right:1.2mm solid var(--navy);border-radius:1.2mm;padding:1.2mm 2.6mm;margin:0 4mm 2.4mm;font-size:11pt}
.q{margin:0 0 5mm}.q.one{break-inside:avoid}
.qh{display:flex;align-items:center;gap:3mm;border-bottom:.7mm solid var(--qc);padding-bottom:.8mm;margin-bottom:1.6mm;break-after:avoid}
.qh .no{background:var(--qc);color:#fff;border-radius:1.2mm;padding:.4mm 3mm;font-weight:700;font-size:13pt;white-space:nowrap}
.qh b{font-size:14pt;color:var(--qc)}.qh em{font-style:normal;color:var(--mut);margin-right:auto;font-size:11pt;white-space:nowrap}
ol.ev8{margin:.6mm 0 1.6mm;padding-right:7mm;line-height:1.26}
table.bs2{border-collapse:collapse;width:100%;font-size:9.6pt;line-height:1.16}table.bs2 th{background:var(--navy);color:#fff;font-weight:700;padding:.5mm 1.4mm;text-align:right;white-space:nowrap}table.bs2 th:not(:nth-child(3n+1)){text-align:left}
table.bs2 td{border:.2mm solid #cfd6e6;padding:.42mm 1.4mm;white-space:nowrap}table.bs2 .h9{font-weight:700}table.bs2 .m9{text-align:left;direction:ltr}table.bs2 .t9{font-weight:700;background:#f1f4fb}table.bs2 .b9,table.bs2 th:nth-child(4){border-right:.6mm solid #46536f}
.two8:has(.bs2){grid-template-columns:52mm 1fr!important}.two8:has(.bs2)>table:first-child{font-size:9.6pt;line-height:1.16}.two8:has(.bs2)>table:first-child td,.two8:has(.bs2)>table:first-child th{padding:.42mm 1.4mm}
.two8,.tri8{display:grid;grid-template-columns:1fr 1fr;gap:4mm;align-items:start;margin:1mm 0}.tri8{grid-template-columns:1fr 1fr 1fr}
table.tbl2{width:100%;border-collapse:collapse;font-size:10.6pt}
.tbl2 th{background:var(--navy);color:#fff;text-align:right;padding:.5mm 2mm}.tbl2 td{padding:.4mm 2mm;border:.2mm solid var(--line)}
.fn8{font-size:10.6pt;color:#2a3858}
.rq{width:100%;border-collapse:collapse;margin:1mm 0}
.rq td{padding:.7mm 1.6mm;vertical-align:top;border-bottom:.2mm solid #e8e3d7}.rq .l{width:9mm;font-weight:700;color:var(--qc)}
.rq .p{width:19mm;text-align:center;border-right:.3mm solid var(--navy);font-weight:700;color:var(--mut);white-space:nowrap;font-size:10.8pt}
.sec{font-weight:700;color:var(--navy);margin:1.6mm 0 .4mm;break-after:avoid}
.r{margin:0 0 3.4mm}
.rh{display:flex;gap:2.4mm;align-items:baseline;background:#f1ece0;border-right:1.4mm solid var(--qc);border-radius:1mm;padding:.9mm 2.6mm;margin:0 0 1.2mm;break-after:avoid;break-inside:avoid}
.rh b{color:var(--qc);white-space:nowrap}.rh .p{margin-right:auto;font-weight:700;color:var(--mut);white-space:nowrap}
.lb{font-weight:700;color:var(--navy)}
.sh{display:flex;flex-wrap:wrap;gap:3mm;align-items:flex-start;margin:1.2mm 0 1.6mm;break-inside:avoid}.stk{display:flex;flex-direction:column;gap:2mm}
table.xs{border-collapse:collapse;font-size:9.6pt;line-height:1.16;break-inside:avoid;background:#fff}
.xs td,.xs th{border:.2mm solid #c9cfdb;padding:.45mm 1.5mm}.xs th.cn,.xs td.rn{background:#e9ecf2;color:#5d6a86;font-weight:400;font-size:8pt;text-align:center;padding:.2mm 1mm}
.xs .hd{background:var(--navy);color:#fff;font-weight:700}.xs td.hd{border:.2mm solid #c9cfdb;border-radius:0}.xs .b{font-weight:700}.xs td.gh{font-weight:700}.xs .sv{background:#dcf5e6}.xs .sv0{background:#f4f6fa}.xs .num{text-align:left}
.wide table.xs{font-size:8pt;width:100%}.wide .xs td{padding:.45mm .7mm}.wide .xs td:nth-child(2){white-space:nowrap}
table.st{width:100%;border-collapse:collapse;font-size:10.6pt;line-height:1.2;margin:1mm 0 1.4mm}
.st th{background:var(--navy);color:#fff;text-align:right;padding:.5mm 1.6mm}.st td{border:.2mm solid var(--line);padding:.55mm 1.6mm;vertical-align:middle}
.st tbody{break-inside:avoid}.st thead+tbody{break-before:avoid}.mu{display:inline-block;max-width:34mm;white-space:normal}.top1{break-inside:avoid}.top1+table,.top1+h4{break-before:auto}.st .k{text-align:center;font-weight:700;color:var(--qc);width:9mm}.st .c{white-space:nowrap}.st .v{text-align:center;white-space:nowrap}
.st .f{white-space:nowrap}.st .w{min-width:58mm}.st em{display:block;font-style:normal;color:var(--mut);font-size:9.4pt}.st .mv{white-space:nowrap}.st .lk{white-space:nowrap;font-size:9.6pt;color:var(--mut)}
.ck,.tr{border-radius:1.2mm;padding:.8mm 2.4mm;margin:.9mm 0;break-inside:avoid}.ck{background:#dcf5e6;border-right:1.2mm solid var(--inc)}.tr{background:#fde8e6;border-right:1.2mm solid #e0454f}
.ck b,.tr b{margin-left:1mm}.ln{font-size:10.2pt;color:var(--mut);margin:.6mm 0 0}.ln b{color:var(--navy)}
.kf{margin:0 0 1mm;line-height:1.5}.kf>span{white-space:nowrap;margin-left:3.4mm}.kf .n{font-weight:700;color:#c4421f}
.wr td{vertical-align:top!important}.wr .p{text-align:center;font-weight:700;width:15mm;white-space:nowrap}
ol.an{margin:.4mm 0 1mm;padding-right:6mm}ol.an li{margin-bottom:.8mm;break-inside:avoid}ol.an .p{color:var(--mut);font-weight:700;white-space:nowrap}
h4{margin:1.4mm 0 .4mm;color:var(--navy);font-size:11.6pt;break-after:avoid}
'''
QCOL = {1: '#0b7a70', 2: '#6d4df2', 3: '#c4421f', 4: '#965b00', 5: '#1a5fb4'}
TITLE = 'שאלות לדוגמא בסגנון בחינה למחצית הראשונה של הקורס'
NOTE = 'מי שמעדיף לא לעבור על הפתרון ההדרגתי במצגת, ורוצה לראות ישר איך עונים על שאלון, יכול להיעזר בשלושת הקבצים זה לצד זה: השאלון, הפתרון המלא צעד אחר צעד, והפתרון הקצר, שהוא מה שמצופה לכתוב בבחינה.'
P = lambda n: f'{TX(str(n))} נקודות'
qs = lambda n: sum(r[1] for r in REC['q'][n][0][5]); ws = lambda n: sum(c[0] for c in REC['ow'][f'w{n}'][0][5])
assert {qs(n) for n in range(1, 6)} == {20} and {ws(n) for n in range(1, 6)} == {10}


def HEAD(sub, items):
    return (f'<div class="hd"><div class="top"><span>{TX(INST)}</span><span>{TX(SEM)}</span></div><h1>{TITLE}</h1><p class="sub">{sub}</p>'
            f'<ul><li>הקורס: {COURSE}. המרצה: ד״ר שי צבאן.</li>' + ''.join(f'<li>{T(x)}</li>' for x in items) + f'</ul><div class="note">{T(NOTE)}</div></div>')


def QHEAD(n, full=True):
    a = REC['q'][n][0]
    h = f'<div class="qh"><span class="no">שאלה {n}</span><b>{T(a[1])}</b><em>{P(qs(n) + ws(n))}' + (f' · זמן מומלץ לחלק הכמותי: {TX(str(a[6]))} דקות' if full else '') + '</em></div>'
    return h


def QDATA(n):
    a = REC['q'][n][0]
    return ''.join(f'<p>{T(x)}</p>' for x in a[3]) + a[4]


def QREQ(n):
    a = REC['q'][n][0]
    return f'<p class="sec">חלק כמותי, באקסל</p><table class="rq">' + ''.join(f'<tr><td class="l">{LET[i]}.</td><td>{T(t)}</td><td class="p">{P(p)}</td></tr>' for i, (t, p) in enumerate(a[5])) + '</table>'


def QWR(n):
    o = REC['ow'][f'w{n}'][0]; L = LET[len(REC['q'][n][0][5])]
    return (f'<p class="sec">חלק מילולי</p><table class="rq"><tr><td class="l">{L}.</td><td>{T(o[3])}<ol class="an" style="margin-bottom:0">' + ''.join(f'<li>{T(x)}</li>' for x in o[4]) + f'</ol></td><td class="p">{P(ws(n))}</td></tr></table>')


def RH(n, i, t, p): return f'<div class="rh"><b>סעיף {LET[i]}</b><span>{T(t)}</span><span class="p">{P(p)}</span></div>'


WT = lambda s: re.sub(r'^שאלה \d במילים: ', '', s)


def LST(x): return [T(t) for t in x] if isinstance(x, list) else x()


def doc_q():
    h = HEAD('השאלון', ['חמש שאלות פתוחות, מהמפגשים 1 עד 7. אלה השאלות של מצגת מפגש 8, ברצף אחד.',
        'את החלק הכמותי פותרים בגיליון אקסל, עם נוסחאות. את החלק המילולי כותבים במשפטים קצרים, עם מספרים מהניתוח.',
        f'בכל שאלה {qs(1) + ws(1)} נקודות: {qs(1)} לחלק הכמותי ו-{ws(1)} לחלק המילולי. הניקוד מראה את משקל הסעיפים בתוך השאלה.',
        'הסכומים בש״ח או באלפי ש״ח, לפי הכתוב בשאלה. סכום שלילי נרשם בסוגריים. כל החברות בדויות.'])
    for n in range(1, 6):
        h += f'<section class="q one" style="--qc:{QCOL[n]}">{QHEAD(n)}{QDATA(n)}{QREQ(n)}{QWR(n)}</section>'
    return h


def doc_full():
    h = HEAD('פתרון מלא, צעד אחר צעד', ['לכל סעיף: מה מבקשים, איך ניגשים, הגיליון הפתור, הנוסחה של כל תא, בדיקה, טעות נפוצה, והמקום שבו החומר נלמד.',
        'תא ירוק הוא תא שממלאים בפתרון. קו קצר בתא פירושו 0. האותיות והמספרים האפורים הם שמות העמודות והשורות באקסל.', 'הנתונים של כל שאלה מופיעים שוב לפני הפתרון שלה.'])
    for n in range(1, 6):
        a = REC['q'][n][0]; o = REC['ow'][f'w{n}'][0]; kw = REC['ow'][f'w{n}'][1]
        h += f'<section class="q" style="--qc:{QCOL[n]}">{QHEAD(n, False)}{QDATA(n)}'
        for i, (t, p) in enumerate(a[5]):
            d = FULL[(n, i)]
            h += f'<div class="r"><div class="top1">{RH(n, i, t, p)}<p><span class="lb">מה מבקשים.</span> {T(d["ask"])}</p><p><span class="lb">איך ניגשים.</span> {T(d["how"])}</p>'
            h += (SHEETS(d['sh']) if d['sh'] else '') + '</div>'
            h += d['body']() + f'<div class="ck"><b>בדיקה.</b> {T(d["chk"])}</div>'
            h += ''.join(f'<div class="tr"><b>טעות נפוצה.</b> {x}</div>' for x in LST(d['trap']))
            pk = d['pk']()
            h += (LINKS(pk) if pk else '') + '</div>'
        i = len(a[5]); h += f'<div class="r"><div class="top1">{RH(n, i, WT(o[2]), ws(n))}<p>{T(o[3])}</p><ol class="an">' + ''.join(f'<li>{T(x)}</li>' for x in o[4]) + '</ol>'
        if kw.get('nums'): h += f'<p><span class="lb">המספרים שנשענים עליהם.</span> {T(kw["nums"])}</p>'
        h += '</div><table class="st wr"><thead><tr><th>משימה</th><th>נקודות</th><th>מה בודקים</th><th>תשובה לדוגמא</th><th>נלמד</th></tr></thead>'
        for (c, m) in sorted(zip(o[5], WMAP[n]), key=lambda z: z[1]):
            h += f'<tbody><tr><td class="k">{m}</td><td class="p">{c[0]}</td><td><b>{T(c[1])}</b></td><td>{T(c[2])}</td><td class="lk">מפגש <span class="n">{c[3][0]}</span>, שקף <span class="n">{c[3][1]}</span></td></tr></tbody>'
        h += '</table>' + ''.join(f'<p>{T(x)}</p>' for x in o[6:]) + '</div></section>'
    return h


def doc_short():
    h = HEAD('פתרון קצר: מה שמצופה לראות בתשובה לבחינה', ['לכל סעיף: הגיליון הגמור ונוסחאות המפתח, בלי הסברים נוספים. קו קצר בתא פירושו 0.', 'בחלק המילולי: כמה משפטים קצרים, כל אחד עם מספר או עם נימוק.',
        'הנוסחאות מפנות לתאים בגיליונות התרגול של מפגש 8. בבחינה בונים גיליון משלכם, והתוצאה היא הקובעת.'])
    for n in range(1, 6):
        a = REC['q'][n][0]; o = REC['ow'][f'w{n}'][0]
        h += f'<section class="q" style="--qc:{QCOL[n]}">{QHEAD(n, False)}'
        for i, (t, p) in enumerate(a[5]):
            sh, ks, end = KEY[(n, i)]
            h += f'<div class="r one">{RH(n, i, t, p)}{SHEETS(sh)}'
            f = lambda s, c: (SP[s]['sol'].get(c) or SP[s]['data'].get(c))
            if ks: h += '<p class="kf"><b>נוסחאות מפתח:</b> ' + ' '.join(f'<span>{"" if len({x[0] for x in ks}) == 1 or s != "f5" else ""}<span class="n">{c}</span> {XL(f(s, c))}</span>' for s, c in ks) + '</p>'
            if end: h += f'<p>{T(end)}</p>'
            h += '</div>'
        i = len(a[5]); h += f'<div class="r one">{RH(n, i, WT(o[2]), ws(n))}<ol class="an">'
        for m, x in enumerate(o[4], 1):
            cs = [c for c, w in zip(o[5], WMAP[n]) if w == m]
            h += f'<li>{" ".join(f"<b>{T(c[1])}.</b> {T(c[2])}" for c in cs)} <span class="p">({TX(str(sum(c[0] for c in cs)))} נקודות)</span></li>'
        h += '</ol></div></section>'
    return h


def make(name, title, body):
    body = body.replace('¤', '$')
    bad = re.findall(r'[\u2014\u2013\u05be\u2026\u2190-\u21ff\u27a1]', re.sub(r'<[^>]+>', '', body))
    assert not bad, (name, set(bad))
    d = tempfile.mkdtemp()
    for f in ('david.ttf', 'davidbd.ttf'): shutil.copy(os.path.join(FONTS, f), d)
    open(os.path.join(d, 'x.html'), 'w', encoding='utf8').write(f'<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>')
    out = os.path.join(OUTD, name)
    for go in range(3):  # Chrome sometimes fails to start while another one is printing
        r = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-sandbox', f'--user-data-dir={d}/p{go}', '--no-pdf-header-footer', '--virtual-time-budget=4000', f'--print-to-pdf={out}', f'file://{d}/x.html'], capture_output=True, text=True)
        if r.returncode == 0: break
    assert r.returncode == 0, r.stderr[-600:]
    shutil.rmtree(d, ignore_errors=True)
    import fitz
    print(name, fitz.open(out).page_count, 'pages', flush=True)


if __name__ == '__main__':
    make('exam-style-questions.pdf', TITLE, doc_q())
    make('exam-style-solutions-full.pdf', TITLE + ': פתרון מלא', doc_full())
    make('exam-style-solutions-short.pdf', TITLE + ': פתרון קצר', doc_short())
