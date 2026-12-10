# Meeting 7 (DRAFT, 17.12.2026; was the meeting 6 draft of 3.12.2026 until meeting 5 was split on 8.12, same standard: few families in depth, real media companies and
# press, a what-if sheet per idea, when each ratio matters and when it misleads). Two questions only: who finances the assets, and how
# much do they yield. The thread: two podcast studios with identical equipment, one funded by its owners, one with a bank loan.
# Parts: 1 the studios (this file), 2 leverage and 3 interest coverage (content_l8v), 4 ROA and ROE, 5 DuPont, 6 market ratios and
# Noa at the bank (content_l8y), 7 self practice (content_l8t). Real figures: content_l8v.py (REAL6), from the companies' annual reports.

# ---------------------------------------------------------------- helpers of meeting 7
TOONS.update({
    'mic': '<rect x="44" y="8" width="32" height="58" rx="16" fill="#27447f"/><path d="M50 24h20M50 34h20M50 44h20" stroke="#8a93aa" stroke-width="3"/>'
           '<path d="M32 50v8a28 28 0 0 0 56 0v-8" fill="none" stroke="#1b2d55" stroke-width="6" stroke-linecap="round"/>'
           '<path d="M60 86v18M40 106h40" stroke="#1b2d55" stroke-width="6" stroke-linecap="round"/><circle cx="96" cy="22" r="7" fill="#e0454f"/>'})
STU = dict(ta=500, loan=300, rate=0.06, op=(100, 60, 10))   # the studios, thousands of NIS, no tax
STU['int'] = STU['loan'] * STU['rate']
STU['eq'] = STU['ta'] - STU['loan']
assert STU['int'] == 18 and STU['eq'] == 200


def _p(x, d=1):
    """A percent with a real minus sign."""
    s = f'{abs(x) * 100:.{d}f}%'
    return ('−' if x < 0 else '') + s


def FUNDBAR(n, name, sub, parts, total, art='🎙️', k=''):
    """A studio, its assets, and below them who paid for the assets: one bar split into the sources of money. parts: (label, amount, cls)."""
    if MODE == 'pdf':
        return f'<div class="band note"><b>{TX(name)}</b> ({TX(sub)}): {TX("נכסים")} {total}. {TX("מי שילם")}: ' + ', '.join(f'{TX(l)} {a}' for l, a, c in parts if a) + '</div>'
    segs = ''.join(f'<div class="fb-s {c}" style="flex:{a} 1 0"><b>{TX(l)}</b><span class="n">{a}</span></div>' for l, a, c in parts if a)
    return ST(n, f'<div class="fb-h"><span class="fb-i">{art}</span><b>{TX(name)}</b><em>{TX(sub)}</em></div>'
                 f'<div class="fb-a"><span>{TX("הנכסים: מיקרופונים, מצלמות, מחשבים")}</span><b class="n">{total}</b></div>'
                 f'<div class="fb-l">{TX("ומי שילם עליהם?")}</div><div class="fb-bar">{segs}</div>', cls=f'card fbc {k}')


def GBAR(groups, series, n0=1, W=1000, H=330, unit='%', dec=1, lo=None, hi=None):
    """Grouped columns around a zero line: one group per click, a column per series. groups: (label, [values], small line); series: (name, colour)."""
    fm = lambda v: ('−' if v < 0 else '') + f'{abs(v):.{dec}f}{unit}'
    if MODE == 'pdf':
        return ('<table class="tbl2"><tr><th></th>' + ''.join(f'<th>{TX(s)}</th>' for s, _ in series) + '</tr>'
                + ''.join('<tr><td>' + TX(l) + '</td>' + ''.join(f'<td class="amt">{fm(v)}</td>' for v in vs) + '</tr>' for l, vs, _ in groups) + '</table>')
    vals = [v for _, vs, _ in groups for v in vs]
    lo = min(0, min(vals)) if lo is None else lo
    hi = max(0, max(vals)) if hi is None else hi
    top, bot = 78, H - (112 if lo < 0 else 84)
    Y = lambda v: top + (hi - v) * (bot - top) / (hi - lo)
    y0 = Y(0)
    n, k = len(groups), len(series)
    gw = (W - 100) / n
    p = []
    for i, (s, c) in enumerate(series):   # the legend, centred above the chart
        cx = W / 2 - (i - (k - 1) / 2) * 340   # the first series on the right, as Hebrew reads
        p.append(f'<rect x="{cx + 118:.0f}" y="14" width="26" height="26" rx="5" fill="{c}"/><text x="{cx:.0f}" y="35" text-anchor="middle" font-size="23" font-weight="800" fill="#1b2d55" direction="rtl">{s}</text>')
    p.append(f'<line x1="60" y1="{y0:.1f}" x2="{W - 20}" y2="{y0:.1f}" stroke="#1b2d55" stroke-width="3"/>')
    for g, (l, vs, sub) in enumerate(groups):
        gx = 80 + gw * g + gw / 2
        bw = min(84, gw * .8 / k)
        q = []
        for j, v in enumerate(vs):
            c = series[j][1]
            x = gx - (j - (k - 1) / 2) * (bw + 10) - bw / 2   # the first series on the right
            yt, yb = (Y(v), y0) if v >= 0 else (y0, Y(v))
            vy = (yt - 10) if v >= 0 else (yb + 28)
            q.append(f'<rect x="{x:.1f}" y="{yt:.1f}" width="{bw:.1f}" height="{max(2, yb - yt):.1f}" rx="6" fill="{c}"/>'
                     f'<text x="{x + bw / 2:.1f}" y="{vy:.1f}" text-anchor="middle" font-size="23" font-weight="800" fill="{c}" direction="ltr">{fm(v)}</text>')
        q.append(f'<text x="{gx:.1f}" y="{H - 44}" text-anchor="middle" font-size="23" font-weight="800" fill="#1b2d55" direction="rtl">{l}</text>'
                 f'<text x="{gx:.1f}" y="{H - 16}" text-anchor="middle" font-size="18" font-weight="700" fill="#5d6a86" direction="rtl">{sub}</text>')
        p.append(f'<g class="st an-grow" data-n="{(n0 + g) * 10}">' + ''.join(q) + '</g>')
    return f'<svg class="colchart gbar" viewBox="0 0 {W} {H}" dir="ltr" role="img" aria-label="תרשים עמודות">' + ''.join(p) + '</svg>'


def CUSH(rows, n0=1, unit='אלפי ש״ח'):
    """Operating profit against the interest, as two bars, one row per click, and the coverage beside them. rows: (label, op, interest)."""
    if MODE == 'pdf':
        return ('<table class="tbl2"><tr><th></th><th>רווח תפעולי</th><th>ריבית</th><th>כיסוי ריבית</th></tr>'
                + ''.join(f'<tr><td>{TX(l)}</td><td class="amt">{o:g}</td><td class="amt">{i:g}</td><td class="amt">{o / i:.2f}</td></tr>' for l, o, i in rows) + '</table>')
    mx = max(max(o, i) for _, o, i in rows)
    out = ''
    for r, (l, o, i) in enumerate(rows):
        cov = o / i
        out += ST(n0 + r, f'<div class="cu-l">{TX(l)}</div><div class="cu-b"><div class="cu-o" style="width:{o / mx * 100:.1f}%"><span>{TX("רווח תפעולי")} <b class="n">{o:g}</b></span></div>'
                          f'<div class="cu-i" style="width:{i / mx * 100:.1f}%"><span>{TX("ריבית")} <b class="n">{i:g}</b></span></div></div>'
                          f'<div class="cu-r {"bad" if cov < 1 else ("mid" if cov < 2 else "ok")}"><b class="n">{cov:.2f}</b><em>{TX("פעמים")}</em></div>', cls='cu-row')
    return f'<div class="cush">{out}</div><div class="cu-u">{TX(unit)}</div>'


# ---------------------------------------------------------------- title and route
SL.append(dict(id='s-title', title='פתיחה', kind='title', part=None, h='חוב ורווחיות: מי מממן, וכמה זה מניב', body='', cls='', kick=None))

ROUTE = [(1, 'שני אולפנים, אותו ציוד', 'מי מרוויח יותר לבעלים?', 'כ-15 דקות'),
         (2, 'כמה מהמימון הוא חוב?', 'התחייבויות מסך הנכסים, חוב להון', 'כ-30 דקות'),
         (3, 'הרווח מכסה את הריבית?', 'כיסוי ריבית', 'כ-25 דקות'),
         (4, 'המנוף: תשואה על הנכסים ועל ההון', 'חוב מגדיל לשני הכיוונים', 'כ-30 דקות'),
         (5, 'דופונט: שלוש דרכים לתשואה', 'מאיפה באה התשואה על ההון', 'כ-25 דקות'),
         (6, 'בורסה ובנק', 'יחסי שוק, וההחלטה על נועה', 'כ-20 דקות'),
         (7, 'תרגול עצמי', 'עשרה תרגולים, עם פתרון מלא', 'לתרגול עצמי')]
S('s-route', 'מסלול המפגש', 'מסלול המפגש',
  '<p class="lead">' + TX('במפגשים 5 עד 7 שאלנו אם יש לחברה ממה לשלם, כמה באמת ייגבה, ומתי הכסף חוזר. היום שתי שאלות חדשות, לעומק: מי מממן את הנכסים של החברה, וכמה הם מניבים לבעלים.' + (' לחצו על חלק כדי לעבור אליו.' if MODE == 'deck' else '')) + '</p><div class="route r7">'
  + ''.join(rcard(n, t, d, m, f'p-{n}') for n, t, d, m in ROUTE) + '</div>'
  + BAND('note', 'טיוטה. הדקות הן הערכה. אולפן קול, אולפן הד, קפה נועה בע״מ ושאר החברות הקטנות הומצאו להמחשה. החברות האמיתיות מצוטטות מהדוחות שלהן, עם קישור למקור, והיחסים הם חישוב שלנו.'), kick='לפני שמתחילים')

# ================================================================ part 1: two studios, the same equipment
opener(1, 'שני אולפנים, אותו ציוד', 'שאלת החלק: שני אולפני פודקאסט קנו ציוד זהה. אחד מומן בכסף של הבעלים, השני בהלוואה. לבעלים של מי זה השתלם יותר?',
       ['מה ראינו במפגשים 5 עד 7, ומה עוד חסר', 'אולפן קול ואולפן הד: אותו ציוד, מימון אחר', 'ניחוש לפני חישוב', 'שתי השאלות של היום'], 15, art=('mic', 'אותו ציוד. מי מרוויח?'))

_D5 = [('💧', 'יש ממה לשלם?', 'יחס שוטף, מהיר ומזומן. ויחס שוטף מציאותי: כל נכס לפי מה שבאמת יגיע ממנו לקופה.', 'k1', 'מפגשים 5 ו-6'),
       ('⏳', 'מתי הכסף חוזר?', 'ימי לקוחות, ימי ספקים, מחזור המזומנים. גל הפקות: יחס שוטף שעלה, וקופה שהתרוקנה.', 'k2', 'מפגש 7')]
S('s-from5', 'מה ראינו במפגשים 5 עד 7', 'מה ראינו במפגשים 5 עד 7: השאלות של השנה הקרובה',
  '<div class="row eq2 top">' + ''.join(ST(i + 1, f'<div class="q2-i">{ic}</div><b class="ct">{TX(h)}</b><p class="lg">{TX(t)}</p><div class="q2-w">{TX(w)}</div>', cls=f'card q2c {k}') for i, (ic, h, t, k, w) in enumerate(_D5)) + '</div>'
  + BAND('dg', 'שתי השאלות האלה עוסקות בשנה הקרובה. אבל בנק שנותן הלוואה לחמש שנים, ובעלים ששמו את החיסכון שלהם בחברה, שואלים גם על הטווח הארוך: כמה מהחברה ממומן בחוב, ומה מקבלים הבעלים על הכסף שלהם.', 3)
  + TOON('banker', 'שנה קרובה: בדקנו. ועכשיו: חמש שנים קדימה.', 4), kick='חלק 1 · רענון')

_STORY = ('שתי חברות קטנות פתחו אולפן פודקאסטים. כל אחת קנתה ציוד זהה ב-500 אלף ש״ח: מיקרופונים, מצלמות, מחשבים ועמדות עריכה. '
          'שני האולפנים מקליטים תוכניות דומות ללקוחות דומים, ולכן הרווח התפעולי שלהם זהה. ההבדל היחיד: מאיפה בא הכסף.')
S('s-studios', 'אולפן קול ואולפן הד', 'אולפן קול ואולפן הד: אותו ציוד, מימון אחר',
  '<div class="card qstem q1line"><div class="q1t"><p>' + TX(_STORY) + '</p></div></div>'
  + '<div class="row eq2 top">'
  + FUNDBAR(1, 'אולפן קול', 'הבעלים שילמו הכול', [('הבעלים (הון עצמי)', 500, 'eq')], 500, '🎙️', 'k1')
  + FUNDBAR(2, 'אולפן הד', 'חלק מהבעלים, רוב מהבנק', [('הלוואה מהבנק', 300, 'dt'), ('הבעלים (הון עצמי)', 200, 'eq')], 500, '🎧', 'k2') + '</div>'
  + BAND('dg', 'על ההלוואה של הד משלמים ריבית של 6% בשנה: 18 אלף ש״ח. לקול אין ריבית בכלל. הכול באלפי ש״ח, ובלי מס, כדי שהחשבון יהיה פשוט.', 3), kick='חלק 1 · סיפור')

_HK = [('נכסים (ציוד)', '500', '500'), ('הלוואה מהבנק', '0', '300'), ('הון עצמי (הבעלים)', '500', '200'), ('רווח תפעולי, שנה טובה', '100', '100'), ('ריבית בשנה', '0', '18')]
MC1('m-hook', 'ניחוש לפני חישוב', 'שנה טובה: לשני האולפנים רווח תפעולי של 100 אלף ש״ח. לבעלים של איזה אולפן הניב כל שקל שהשקיעו יותר?',
    ['לבעלים של הד, אף שהם משלמים ריבית', 'לבעלים של קול, כי אין להם ריבית', 'אותו דבר: אותו ציוד ואותו רווח', 'אי אפשר לדעת בלי מחיר המניה'], 0,
    'בקול: רווח 100 על 500 שהבעלים השקיעו, כלומר 20 אגורות לכל שקל. בהד: 100 פחות 18 ריבית, כלומר 82, על 200 בלבד שהבעלים השקיעו: 41 אגורות לכל שקל, פי שניים. '
    'הבנק מימן את רוב הציוד, ולקח רק 6%. ומה יקרה בשנה רעה? על זה בחלק 4.',
    side=_dt(['אלפי ש״ח', 'קול', 'הד'], _HK, {1: (0, 'k3'), 2: (0, 'k1'), 4: (0, 'k3')}, 'mdt'), toon=('mic', 'מה הייתם בוחרים?'))

_Q6 = [('🛡️', 'מי מממן את הנכסים?', 'כמה מהנכסים ממומנים בחוב, ואם הרווח מספיק לשלם את הריבית. זו השאלה של הבנק.', 'התחייבויות מסך הנכסים, חוב להון, כיסוי ריבית', 'חלקים 2 ו-3', 'k1'),
       ('💰', 'כמה הם מניבים?', 'כמה רווח מניב כל שקל של נכסים, וכל שקל של הבעלים, ומאיפה הוא בא. זו השאלה של הבעלים.', 'תשואה על הנכסים, תשואה על ההון, פירוק דופונט', 'חלקים 4 ו-5', 'k2')]
S('s-two6', 'שתי השאלות של היום', 'שתי השאלות של היום',
  '<div class="row eq2 top">' + ''.join(ST(i + 1, f'<div class="q2-i">{ic}</div><b class="ct">{TX(h)}</b><p class="lg">{TX(t)}</p><div class="q2-r"><b>{TX("היחסים:")}</b> {TX(r)}</div><div class="q2-w">{TX(w)}</div>', cls=f'card q2c {k}') for i, (ic, h, t, r, w, k) in enumerate(_Q6)) + '</div>'
  + BAND('note', 'שתי השאלות קשורות: אותו חוב שמגדיל את התשואה לבעלים מגדיל גם את הסיכון של הבנק. בחלק 6: מה משקיעים בבורסה משלמים על הרווח, וההחלטה של הבנקאית על קפה נועה.', 3), kick='חלק 1 · המפה')
