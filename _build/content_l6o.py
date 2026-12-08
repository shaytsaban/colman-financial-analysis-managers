# Meeting 6 (10.12.2026), built 8.12.2026 from the part of meeting 5 that the class did not reach. Shay's note on the recording of
# 3.12.2026 (on slide 28, x-adj): "הגענו עד פה במפגש 3.12. הסיבה היא שמכאן ואילך יש נתונים על גבייה יחסית ודיפרנציאלית, נושא מורכב
# שצריך להסביר מאפס ומאד מאד לאט לפני הצלילה לדיון הכמותי". So part 2 builds relative and differential collection from zero, one asset
# and one percentage at a time, before the sheet. Parts: 1 recap (this file), 2 collection (content_l6c), 3 customer and supplier days
# and 4 the cash cycle (content_l6d, moved from meeting 5), 5 Gal at the bank (content_l6g, moved), 6 self practice (content_l6t).
# Story companies (invented): הוצאת דפים, מרכול השכונה, סטייל אופנה, גל הפקות, קפה נועה. Real companies: from their reports, with links.

# ---------------------------------------------------------------- helpers of meeting 6 (styles in deck_l6.css, loaded for LESSON >= 6)
K6 = {'cash': '#0f9d90', 'cust': '#27447f', 'inv': '#e8960c'}
DAP = [('cash', 'מזומן', 30), ('cust', 'לקוחות', 120), ('inv', 'מלאי ספרים', 150)]   # הוצאת דפים, 31.12, thousands of NIS
DAP_CL = 200
_pct = lambda p: f'{round(p * 100)}%'


def NARROW(rows, assets=DAP, den=DAP_CL, cls='', chips=False):
    """The same current assets, counted again and again: one bar per ratio, each asset counted in full, in part, or not at all.
    rows: (click, name, small line, {asset key: share counted}, result). Columns keep their width in every row, so the eye sees what is cut."""
    tot = sum(a for _, _, a in assets)
    if MODE == 'pdf':
        h = '<tr><th></th>' + ''.join(f'<th>{TX(lab)} <span class="n">{a}</span></th>' for _, lab, a in assets) + f'<th>{TX("נספר")}</th><th>{TX("חלקי")} <span class="n">{den}</span></th></tr>'
        b = ''.join(f'<tr><td><b>{TX(nm)}</b></td>' + ''.join(f'<td class="amt">{_pct(sh.get(k, 0))}</td>' for k, _, _ in assets)
                    + f'<td class="amt">{sum(a * sh.get(k, 0) for k, _, a in assets):g}</td><td class="amt"><b>{res}</b></td></tr>' for n, nm, sm, sh, res in rows)
        return f'<table class="tbl2">{h}{b}</table>'
    head = ('<div class="nr nr-h"><div></div><div class="nr-bar">' + ''.join(f'<div class="nr-c" style="flex:{a} 1 0"><b>{TX(lab)}</b><span class="n">{a}</span></div>' for _, lab, a in assets)
            + f'</div><div class="nr-d">{TX("חלקי")}</div><div class="nr-r">{TX("היחס")}</div></div>')
    out = ''
    for n, nm, sm, sh, res in rows:
        cnt = sum(a * sh.get(k, 0) for k, _, a in assets)
        segs = ''
        for k, lab, a in assets:
            p = sh.get(k, 0)
            got = round(a * p)
            inner = (f'<div class="nr-in" style="width:{p * 100:.1f}%;background:{K6[k]}">' + (f'<span class="n">{got}</span>' if p > 0 else '') + '</div>') if p > 0 else ''
            segs += f'<div class="nr-c nr-s" style="flex:{a} 1 0">{inner}</div>'
        # chips=True: the share of each asset as a chip in its own colour, in the order of the columns, instead of a line of words
        sub = ('<span class="nr-ch">' + ''.join(f'<i class="{"on" if sh.get(k, 0) else "off"}" style="--c:{K6[k]}">{_pct(sh.get(k, 0))}</i>' for k, _, _ in assets) + '</span>') if chips else f'<small>{TX(sm)}</small>'
        out += ST(n, f'<div class="nr-nm"><b>{TX(nm)}</b>{sub}</div><div class="nr-bar">{segs}</div>'
                     f'<div class="nr-d"><span dir="ltr">{cnt:g} ÷ {den}</span></div><div class="nr-r"><b class="n">{res}</b></div>', cls='nr')
    return f'<div class="nar {cls}">{head}{out}</div>'


SH_CR, SH_QR, SH_CASH = {'cash': 1, 'cust': 1, 'inv': 1}, {'cash': 1, 'cust': 1, 'inv': 0}, {'cash': 1, 'cust': 0, 'inv': 0}
SH_DAP = {'cash': 1, 'cust': 0.9, 'inv': 0.2}
assert round(sum(a * SH_DAP[k] for k, _, a in DAP)) == 168 and f'{168 / DAP_CL:.2f}' == '0.84'


def ONEBAR(n, key, lab, book, p, get_lab, rest_lab):
    """One asset through its percentage, in three clicks: the amount in the balance sheet, the percentage, what reaches the till."""
    got = round(book * p)
    if MODE == 'pdf':
        return f'<div class="band prdef"><b>{TX(lab)}</b>: <span class="n">{book}</span> {TX("כפול")} <span class="n">{_pct(p)}</span> = <b class="n">{got}</b>. {TX(get_lab)}</div>'
    c = K6[key]
    return ('<div class="ob">'
            + ST(n, f'<span class="ob-l">{TX("במאזן, 31.12")}</span><div class="ob-bar"><div class="ob-full" style="background:{c}"><b>{TX(lab)}</b><span class="n">{book}</span></div></div>', cls='ob-row')
            + ST(n + 1, f'<span class="ob-x">×</span><b class="n">{_pct(p)}</b><span>{TX(get_lab)}</span>', cls='ob-pct')
            + ST(n + 2, f'<span class="ob-l">{TX("בקופה תוך חודשיים")}</span><div class="ob-bar"><div class="ob-get" style="width:{p * 100:.1f}%;background:{c}"><span class="n">{got}</span></div>'
                        f'<div class="ob-rest" style="width:{(1 - p) * 100:.1f}%"><span class="n">{book - got}</span></div></div><div class="ob-cap">{TX(f"{book - got} {rest_lab}")}</div>', cls='ob-row') + '</div>')


def FUN3(items, n0=1):
    """Three funnels, one per asset: the opening at the bottom is the percentage that gets through."""
    if MODE == 'pdf':
        return '<table class="tbl2"><tr>' + ''.join(f'<th>{TX(lab)}</th>' for _, lab, _, _ in items) + '</tr><tr>' + ''.join(f'<td class="amt">{a} × {_pct(p)} = {round(a * p)}</td>' for _, _, a, p in items) + '</tr></table>'
    out = ''
    for i, (k, lab, a, p) in enumerate(items):
        w = max(p, .12) * 100
        out += ST(n0 + i, f'<div class="fu-h"><b>{TX(lab)}</b><span class="n">{a}</span></div>'
                           f'<div class="fu-b" style="background:{K6[k]};clip-path:polygon(0 0,100% 0,{50 + w / 2:.1f}% 100%,{50 - w / 2:.1f}% 100%)"><b class="n">{_pct(p)}</b></div>'
                           f'<div class="fu-o" style="border-color:{K6[k]}"><span class="n">{round(a * p)}</span></div>', cls='fu')
    return f'<div class="fun3">{out}</div>'


def PAIRBAR(items, n0=1, W=580, H=450, hi=1.7, paper=1.5):
    """For each business: the current ratio on paper beside the realistic one, with a line at 1. Drawn at about 1:1 in a half-slide column."""
    if MODE == 'pdf':
        return '<table class="tbl2"><tr><th></th><th>על הנייר</th><th>במציאות</th></tr>' + ''.join(f'<tr><td>{TX(l)}</td><td class="amt">{paper:.2f}</td><td class="amt"><b>{v:.2f}</b></td></tr>' for l, v, c in items) + '</table>'
    top, bot = 34, H - 82
    Y = lambda v: bot - (bot - top) * v / hi
    gw = (W - 50) / len(items)
    p = [f'<line x1="36" y1="{bot}" x2="{W - 6}" y2="{bot}" stroke="#1b2d55" stroke-width="3"/>',
         f'<line x1="36" y1="{Y(1):.1f}" x2="{W - 6}" y2="{Y(1):.1f}" stroke="#c4421f" stroke-width="2.5" stroke-dasharray="8 6"/><text x="28" y="{Y(1) + 7:.1f}" text-anchor="end" font-size="21" font-weight="800" fill="#c4421f">1</text>']
    for i, (lab, v, c) in enumerate(items):
        cx = W - 10 - gw * i - gw / 2   # first business on the right
        bw = gw * .36
        xp, xr = cx + 4, cx - 4 - bw     # paper on the right, reality on the left
        p.append(f'<g class="st an-grow" data-n="{(n0 + i) * 10}">'
                 f'<rect class="bar" x="{xp:.1f}" y="{Y(paper):.1f}" width="{bw:.1f}" height="{bot - Y(paper):.1f}" rx="6" fill="#c9d0de"/><text x="{xp + bw / 2:.1f}" y="{Y(paper) - 10:.1f}" text-anchor="middle" font-size="22" font-weight="800" fill="#5d6a86">{paper:.2f}</text>'
                 f'<rect class="bar" x="{xr:.1f}" y="{Y(v):.1f}" width="{bw:.1f}" height="{bot - Y(v):.1f}" rx="6" fill="{c}"/><text x="{xr + bw / 2:.1f}" y="{Y(v) - 10:.1f}" text-anchor="middle" font-size="26" font-weight="800" fill="{c}">{v:.2f}</text>'
                 f'<text x="{xp + bw / 2:.1f}" y="{bot + 24}" text-anchor="middle" font-size="16" font-weight="700" fill="#5d6a86" direction="rtl">על הנייר</text>'
                 f'<text x="{xr + bw / 2:.1f}" y="{bot + 24}" text-anchor="middle" font-size="16" font-weight="800" fill="{c}" direction="rtl">במציאות</text>'
                 f'<text x="{cx:.1f}" y="{bot + 62}" text-anchor="middle" font-size="22" font-weight="800" fill="#1b2d55" direction="rtl">{lab}</text></g>')
    return f'<svg class="pairbar" viewBox="0 0 {W} {H}" dir="ltr" role="img" aria-label="יחס שוטף על הנייר ובמציאות">' + ''.join(p) + '</svg>'


# ---------------------------------------------------------------- title and route
SL.append(dict(id='s-title', title='פתיחה', kind='title', part=None, h='כמה באמת ייגבה, ומתי?', body='', cls='', kick=None))

ROUTE = [(1, 'רענון: איפה עצרנו', 'שלושה עסקים, יחס שוטף אחד', 'כ-10 דקות'),
         (2, 'כמה באמת ייגבה?', 'גבייה יחסית ודיפרנציאלית', 'כ-35 דקות'),
         (3, 'ימי לקוחות וימי ספקים', 'מתי הכסף חוזר?', 'כ-25 דקות'),
         (4, 'מחזור המזומנים', 'מי מממן את מי?', 'כ-15 דקות'),
         (5, 'הכול ביחד: גל הפקות בבנק', 'כשהיחס משתפר והמצב מחמיר', 'כ-20 דקות'),
         (6, 'תרגול עצמי', 'שמונה תרגולים, עם פתרון מלא', 'לתרגול עצמי')]
S('s-route', 'מסלול המפגש', 'מסלול המפגש',
  '<p class="lead">' + TX('במפגש 5 שאלנו אם יש לחברה ממה לשלם בשנה הקרובה, ועצרנו בשאלה פתוחה. היום ממשיכים בדיוק משם: כמה מכל נכס שוטף יהפוך באמת לכסף, ומתי. חוב, רווחיות ובורסה: במפגש 7.' + (' לחצו על חלק כדי לעבור אליו.' if MODE == 'deck' else '')) + '</p><div class="route r6">'
  + ''.join(rcard(n, t, d, m, f'p-{n}') for n, t, d, m in ROUTE) + '</div>'
  + BAND('note', 'הדקות הן הערכה. הוצאת דפים, מרכול השכונה, סטייל אופנה, גל הפקות בע״מ וקפה נועה בע״מ הומצאו להמחשה. החברות האמיתיות מצוטטות מהדוחות שלהן, עם קישור למקור.'), kick='לפני שמתחילים')

# ================================================================ part 1: where we stopped
opener(1, 'רענון: איפה עצרנו', 'שאלת החלק: מה כבר יודעים על שלושה עסקים עם אותו יחס שוטף, ומה עוד לא?',
       ['שלושה יחסים: אותו מכנה, מונה שהולך ומצטמצם', 'שלושה עסקים, יחס שוטף 1.5 לכולם', 'השאלה שנשארה פתוחה במפגש 5'], 10, art=('books', 'ספרים במחסן: כסף?'))

S('s-rec5', 'מה ראינו במפגש 5', 'מה ראינו במפגש 5: אותם נכסים, נספרים שוב ושוב',
  '<div class="card qstem q1line"><div class="q1t"><p>' + TX('הוצאת דפים, 31.12, באלפי ש״ח: מזומן 30, לקוחות (רשתות ספרים) 120, מלאי ספרים 150. התחייבויות שוטפות 200.') + '</p></div></div>'
  + NARROW([(1, 'יחס שוטף', 'כל הנכסים השוטפים', SH_CR, '1.50'), (2, 'יחס מהיר', 'בלי המלאי', SH_QR, '0.75'), (3, 'יחס מזומן', 'רק המזומן', SH_CASH, '0.15')])
  + BAND('dg', 'אותו מכנה בשלושת היחסים: 200 שצריך לשלם בשנה הקרובה. רק המונה מצטמצם: מה שסופרים כ״יהפוך לכסף״.', 4), kick='חלק 1 · רענון')

_T3 = [('', 'מרכול השכונה', 'הוצאת דפים', 'סטייל אופנה'), ('מזומן', '40', '30', '20'), ('לקוחות', '60', '120', '10'), ('מלאי', '200', '150', '270'),
       ('התחייבויות שוטפות', '200', '200', '200'), ('יחס שוטף', '1.50', '1.50', '1.50'), ('יחס מהיר', '0.50', '0.75', '0.15')]
S('s-stop', 'איפה עצרנו', 'איפה עצרנו: לפי היחס המהיר, המרכול מסוכן יותר מדפים. זה נכון?',
  '<div class="row g55 top"><div class="col">' + _dt(_T3[0], _T3[1:], {4: (1, 'k1'), 5: (2, 'k3')}, 'mdt')
  + BAND('note', 'באלפי ש״ח. שלושת העסקים הומצאו להמחשה.') + TOON('mag', 'כמה מכל נכס יגיע לקופה?', 6) + '</div><div class="col">'
  + ST(3, '<b class="ct">' + TX('מה היחס השוטף מניח') + '</b><p class="lg">' + TX('שכל שקל של לקוחות ושל מלאי יהפוך לשקל של מזומן, ובזמן.') + '</p>', cls='card')
  + ST(4, '<b class="ct">' + TX('מה היחס המהיר מניח') + '</b><p class="lg">' + TX('שמהמלאי לא יגיע אף שקל, גם במרכול שמוכר חלב ולחם כל יום.') + '</p>', cls='card warn')
  + ST(5, '<b class="ct">' + TX('והמציאות') + '</b><p class="lg">' + TX('איפשהו באמצע, ושונה בכל עסק. כדי לדעת מי באמת מסוכן, צריך לשאול על כל נכס: כמה ממנו יגיע לקופה, ומתי.') + '</p>', cls='card rule')
  + '</div></div>', kick='חלק 1 · השאלה הפתוחה')
