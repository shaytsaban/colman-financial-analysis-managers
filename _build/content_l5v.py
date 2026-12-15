# Meeting 5 visuals (3.12.2026): media cartoons, Maya's bank balance over time, the "end of month + N" calendar, and the gap between
# paying suppliers and collecting from customers. Inline SVG only. Every visual has a print branch for the summary PDF.

TOONS.update({
 'camera': '<rect x="14" y="40" width="70" height="50" rx="10" fill="#27447f"/><path d="M84 52l24-14v54l-24-14z" fill="#0f9d90"/><circle cx="40" cy="30" r="14" fill="#1b2d55"/>'
           '<circle cx="66" cy="30" r="14" fill="#1b2d55"/><circle cx="40" cy="30" r="5" fill="#8a93aa"/><circle cx="66" cy="30" r="5" fill="#8a93aa"/>'
           '<circle cx="30" cy="54" r="5" fill="#e0454f"/><path d="M40 90l-10 24M58 90l10 24" stroke="#1b2d55" stroke-width="5" stroke-linecap="round"/>',
 'tv': '<rect x="10" y="22" width="100" height="70" rx="10" fill="#1b2d55"/><rect x="18" y="30" width="84" height="54" rx="6" fill="#58e0cf"/>'
       '<path d="M44 8l16 14 16-14" fill="none" stroke="#1b2d55" stroke-width="4" stroke-linecap="round"/><path d="M40 100h40" stroke="#1b2d55" stroke-width="6" stroke-linecap="round"/>'
       '<text x="60" y="66" text-anchor="middle" font-size="22" font-weight="800" fill="#1b2d55">LIVE</text>',
 'news': '<rect x="14" y="16" width="92" height="88" rx="6" fill="#fff" stroke="#1b2d55" stroke-width="3"/><rect x="22" y="24" width="76" height="14" fill="#1b2d55"/>'
         '<rect x="22" y="46" width="34" height="28" fill="#c8d4f2"/><path d="M62 48h36M62 56h36M62 64h36M62 72h24M22 82h76M22 90h76" stroke="#8a93aa" stroke-width="3"/>',
 'books': '<rect x="14" y="30" width="20" height="78" fill="#e0454f"/><rect x="36" y="22" width="18" height="86" fill="#0f9d90"/><rect x="56" y="36" width="22" height="72" fill="#e8960c"/>'
          '<rect x="80" y="26" width="18" height="82" fill="#6d4df2" transform="rotate(8 89 67)"/><path d="M10 108h100" stroke="#1b2d55" stroke-width="5" stroke-linecap="round"/>'
          '<path d="M18 44h12M40 38h10M60 50h14" stroke="#fff" stroke-width="3"/>',
 'milk': '<path d="M42 10h36v14l10 16v68H32V40l10-16z" fill="#fff" stroke="#1b2d55" stroke-width="3"/><rect x="32" y="56" width="56" height="30" fill="#58b8e0"/>'
         '<text x="60" y="78" text-anchor="middle" font-size="16" font-weight="800" fill="#fff">חלב</text><rect x="42" y="4" width="36" height="8" rx="3" fill="#0f9d90"/>',
})


def _ax(x0, x1, y, months, X):
    p = [f'<line x1="{x0 - 16}" y1="{y}" x2="{x1 + 16}" y2="{y}" stroke="#1b2d55" stroke-width="4" stroke-linecap="round"/>']
    for d, t in months:
        p.append(f'<line x1="{X(d):.1f}" y1="{y - 10}" x2="{X(d):.1f}" y2="{y + 10}" stroke="#1b2d55" stroke-width="3"/>'
                 f'<text x="{X(d) + 4:.1f}" y="{y + 34}" text-anchor="start" font-size="19" font-weight="800" fill="#5d6a86" direction="rtl">{t}</text>')
    return p


def MAYA(start=2500, rent=4500, fee=18000, clicks=(1, 2, 3, 4, 5)):
    """Maya's bank balance from January to May: rent leaves on the 1st of every month, the fee arrives only on 1 May (end of January + 90)."""
    ev = [(31, 'שכר דירה, 1.2', -rent), (59, 'שכר דירה, 1.3', -rent), (90, 'שכר דירה, 1.4', -rent), (120, 'התשלום מהמשרד, 1.5', fee)]
    if MODE == 'pdf':
        bal, rows = start, []
        for d, t, v in ev:
            bal += v; rows.append(f'<tr><td>{TX(t)}</td><td class="amt">{v:+,}</td><td class="amt">{bal:,}</td></tr>')
        return f'<table class="tbl2"><tr><th>מה קרה</th><th>סכום</th><th>יתרה בבנק</th></tr><tr><td>{TX("יתרה בתחילת ינואר")}</td><td></td><td class="amt">{start:,}</td></tr>' + ''.join(rows) + '</table>'
    W, H, x0, x1 = 1100, 330, 70, 1040
    lo, hi = -13000, 9000
    X = lambda d: x0 + (x1 - x0) * d / 136
    Y = lambda v: 50 + (hi - v) * (H - 120) / (hi - lo)
    y0 = Y(0)
    p = [f'<rect x="{x0 - 16}" y="{y0:.1f}" width="{x1 - x0 + 32}" height="{Y(lo) - y0:.1f}" fill="#fde2da" opacity=".6"/>',
         f'<text x="{x0 + 130}" y="{Y(lo) - 12:.1f}" text-anchor="middle" font-size="19" font-weight="800" fill="#b8391f" direction="rtl">מתחת לאפס: אוברדרפט</text>']
    p += _ax(x0, x1, y0, [], X)
    for d, t in ((0, 'ינואר'), (31, 'פברואר'), (59, 'מרץ'), (90, 'אפריל'), (120, 'מאי')):   # months on top, so the balance line never crosses them
        p.append(f'<line x1="{X(d):.1f}" y1="34" x2="{X(d):.1f}" y2="{Y(lo):.1f}" stroke="#c9d0e0" stroke-width="2" stroke-dasharray="4 6"/>'
                 f'<text x="{X(d):.1f}" y="24" text-anchor="middle" font-size="21" font-weight="800" fill="#5d6a86" direction="rtl">{t}</text>')
    p.append(f'<circle cx="{X(0):.1f}" cy="{Y(start):.1f}" r="8" fill="#0f9d90"/><text x="{X(0) + 6:.1f}" y="{Y(start) - 14:.1f}" font-size="19" font-weight="800" fill="#087469">{start:,}</text>')
    p.append(f'<g class="st" data-n="{clicks[0] * 10}"><circle cx="{X(9):.1f}" cy="{y0:.1f}" r="9" fill="#e8960c"/><text x="{X(9) - 25:.1f}" y="{y0 + 32:.1f}" text-anchor="middle" font-size="19" font-weight="800" fill="#a86703" direction="rtl">חשבונית 18,000, 10.1</text></g>')
    bal, px = start, X(0)
    for k, (d, t, v) in enumerate(ev):
        nb = bal + v
        col = '#107c41' if v > 0 else '#c4421f'
        p.append(f'<g class="st" data-n="{clicks[k + 1] * 10 if k + 1 < len(clicks) else clicks[-1] * 10}">'
                 f'<path d="M{px:.1f} {Y(bal):.1f}H{X(d):.1f}V{Y(nb):.1f}" fill="none" stroke="#1b2d55" stroke-width="4"/>'
                 f'<circle cx="{X(d):.1f}" cy="{Y(nb):.1f}" r="8" fill="{col}"/>'
                 f'<text x="{X(d) - 12:.1f}" y="{Y(nb) + (30 if v < 0 else 26):.1f}" text-anchor="end" font-size="19" font-weight="800" fill="{col}" direction="ltr">{nb:,}</text>'
                 f'<text x="{X(d) - 12:.1f}" y="{Y(nb) + (54 if v < 0 else 50):.1f}" text-anchor="end" font-size="17" font-weight="700" fill="#5d6a86" direction="rtl">{t}</text></g>')
        bal, px = nb, X(d)
    return f'<svg class="mayatl" viewBox="0 0 {W} {H}" dir="ltr" role="img" aria-label="היתרה בבנק של מאיה">' + ''.join(p) + '</svg>'


def CALN(n=90, clicks=(1, 2, 3)):
    """End of month + n: three invoices of January, all paid on the same day (31 January + n)."""
    pay = {30: '2.3', 45: '17.3', 60: '1.4', 90: '1.5', 120: '31.5'}[n]
    days = [(0, '1.1', 30 + n), (14, '15.1', 16 + n), (30, '31.1', n)]
    if MODE == 'pdf':
        return (f'<table class="tbl2"><tr><th>תאריך החשבונית</th><th>סוף החודש</th><th>ועוד {n} יום: התשלום</th><th>ימים מהחשבונית</th></tr>'
                + ''.join(f'<tr><td>{a}</td><td>31.1</td><td>{pay}</td><td class="amt">{d}</td></tr>' for _, a, d in days) + '</table>')
    W, x0, x1, y = 1100, 60, 1040, 170
    end = 30 + n
    X = lambda d: x0 + (x1 - x0) * d / (end + 8)
    months = [(m, t) for m, t in ((0, 'ינואר'), (31, 'פברואר'), (59, 'מרץ'), (90, 'אפריל'), (120, 'מאי')) if m < end + 6]
    p = _ax(x0, x1, y, months, X)
    p.append(f'<g class="st" data-n="{clicks[0] * 10}"><line x1="{X(30):.1f}" y1="{y - 6}" x2="{X(30):.1f}" y2="{y - 150}" stroke="#8a93aa" stroke-width="2" stroke-dasharray="5 5"/>'
             f'<text x="{X(30):.1f}" y="{y - 156}" text-anchor="middle" font-size="17" font-weight="800" fill="#5d6a86" direction="rtl">סוף החודש: 31.1</text>'
             f'<line x1="{X(end):.1f}" y1="{y - 6}" x2="{X(end):.1f}" y2="{y - 150}" stroke="#107c41" stroke-width="3"/>'
             f'<text x="{X(end):.1f}" y="{y - 156}" text-anchor="middle" font-size="18" font-weight="800" fill="#107c41" direction="rtl">התשלום: {pay}</text></g>')
    for k, (d0, t, dd) in enumerate(days):
        a, b = X(d0), X(end)
        col = ['#e8960c', '#c4421f', '#6d4df2'][k]
        h = [118, 84, 50][k]
        p.append(f'<g class="st an-draw" data-n="{clicks[min(k, len(clicks) - 1)] * 10}"><circle cx="{a:.1f}" cy="{y}" r="8" fill="{col}"/>'
                 f'<text x="{a:.1f}" y="{y + 62}" text-anchor="middle" font-size="17" font-weight="800" fill="{col}">{t}</text>'
                 f'<path d="M{a:.1f} {y - 8}Q{(a + b) / 2:.1f} {y - 8 - 2 * h} {b - 4:.1f} {y - 10}" pathLength="1" fill="none" stroke="{col}" stroke-width="3.5"/>'
                 f'<text x="{(a + b) / 2:.1f}" y="{y - 8 - h - 4}" text-anchor="middle" font-size="19" font-weight="800" fill="{col}" direction="rtl">{dd} יום</text></g>')
    big = lambda t: re.sub(r'font-size="(\d+)"', lambda m: f'font-size="{round(int(m.group(1)) * 1.2)}"', t)   # the calendar sits in a narrow column
    return f'<svg class="cal60" viewBox="0 -30 {W} {y + 120}" dir="ltr" role="img" aria-label="שוטף ועוד {n}">' + big(''.join(p)) + '</svg>'


def GAPTL(dpo, dso, clicks=(1, 2, 3), who_in='הלקוח משלם לנו', who_out='אנחנו משלמים לספקים', cap_gap='אנחנו מממנים'):
    """A service business on a time axis: the work is done and invoiced on day 0, suppliers are paid on day dpo, customers pay on day dso.
    The days between the two are financed by the business itself (or by the bank)."""
    gap = dso - dpo
    if MODE == 'pdf':
        return (f'<table class="tbl2"><tr><th>מה</th><th>ימים מהעבודה</th></tr><tr><td>{TX(who_out)}</td><td class="amt">{dpo:g}</td></tr>'
                f'<tr><td>{TX(who_in)}</td><td class="amt">{dso:g}</td></tr><tr><td><b>{TX(cap_gap)}</b></td><td class="amt"><b>{gap:g}</b></td></tr></table>')
    W, x0, x1, y = 1000, 50, 930, 130
    mx = max(dso, dpo) * 1.12 + 4
    X = lambda d: x0 + (x1 - x0) * d / mx
    p = [f'<line x1="{x0 - 16}" y1="{y}" x2="{x1 + 26}" y2="{y}" stroke="#1b2d55" stroke-width="5" stroke-linecap="round"/><polygon points="{x1 + 44},{y} {x1 + 24},{y - 10} {x1 + 24},{y + 10}" fill="#1b2d55"/>',
         f'<line x1="{X(0):.1f}" y1="{y - 10}" x2="{X(0):.1f}" y2="{y + 10}" stroke="#1b2d55" stroke-width="4"/><text x="{X(0):.1f}" y="{y + 34}" text-anchor="middle" font-size="20" font-weight="800" fill="#1b2d55">0</text>'
         f'<text x="{X(0) + 4:.1f}" y="{y + 58}" text-anchor="start" font-size="17" font-weight="700" fill="#5d6a86" direction="rtl">העבודה והחשבונית</text>']
    def bar(a, b, yy, col, bg, t, n):
        return (f'<g class="st" data-n="{n * 10}"><rect x="{X(a):.1f}" y="{yy}" width="{X(b) - X(a):.1f}" height="44" rx="10" fill="{bg}" stroke="{col}" stroke-width="3"/>'
                f'<text x="{(X(a) + X(b)) / 2:.1f}" y="{yy + 30}" text-anchor="middle" font-size="21" font-weight="800" fill="{col}" direction="rtl">{t}</text>'
                f'<line x1="{X(b):.1f}" y1="{y - 10}" x2="{X(b):.1f}" y2="{y + 10}" stroke="#1b2d55" stroke-width="4"/><text x="{X(b):.1f}" y="{y + 34}" text-anchor="middle" font-size="20" font-weight="800" fill="#1b2d55">{b:g}</text></g>')
    p.append(bar(0, dpo, y + 66, K_AP, '#efe9ff', f'{who_out}: יום {dpo:g}', clicks[0]))
    p.append(bar(0, dso, y - 60, K_AR, '#fff0d2', f'{who_in}: יום {dso:g}', clicks[1]))
    if gap > 0:
        p.append(f'<g class="st hot" data-n="{clicks[2] * 10}"><rect x="{X(dpo):.1f}" y="{y + 122}" width="{X(dso) - X(dpo):.1f}" height="44" rx="12" fill="#fde2da" stroke="{K_CC}" stroke-width="3.5"/>'
                 f'<text x="{(X(dpo) + X(dso)) / 2:.1f}" y="{y + 152}" text-anchor="middle" font-size="22" font-weight="800" fill="{K_CC}">{gap:g}</text>'
                 f'<text x="{X(dpo) - 14:.1f}" y="{y + 152}" text-anchor="start" font-size="21" font-weight="800" fill="{K_CC}" direction="rtl">{gap:g} יום: {cap_gap}</text></g>')
    return f'<svg class="cyctl" viewBox="0 0 {W} {y + 176}" dir="ltr" role="img" aria-label="מתי משלמים ומתי מקבלים">' + ''.join(p) + '</svg>'


def SHOPC(n, art, name, what, rows, foot, k=''):
    """One business as a card: a picture, what it sells, its current assets and liabilities, and a line about its inventory."""
    t = '<table class="tbl2 stmt sub">' + ''.join(f'<tr><td>{TX(a)}</td><td class="c"><b class="n">{b}</b></td></tr>' for a, b in rows) + '</table>'
    pic = _svg(TOONS[art]) if MODE == 'deck' else ''   # no picture in the printed summary
    inner = f'<div class="sh-h">{pic}<div><b>{TX(name)}</b><span>{TX(what)}</span></div></div>{t}<p class="sh-f">{TX(foot)}</p>'
    return ST(n, inner, cls=f'card shopc {k}') if n else f'<div class="card shopc {k}">{inner}</div>'
