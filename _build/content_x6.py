# Helpers of meetings 6 and 7 (moved out of content_l6o.py on 10.12.2026, when meeting 6 was cut at slide 20 and days, the cash cycle and
# Gal at the bank moved to meeting 7): the Dapim data, NARROW, ONEBAR, FUN3, PAIRBAR. Styles in deck_l6.css (LESSON >= 6).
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


