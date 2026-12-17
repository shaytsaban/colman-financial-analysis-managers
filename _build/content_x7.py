# Meeting 7 visuals (2026-12-15, Shay: "תשפר פדגוגית ... הנפשות יותר יפות, אלמנטים חזותיים, פדגוגיה, עניין"). Exec'd by meeting 7 only.
# DMAP: the recap as a decision map the students click through (a question lights its path, step by step, and opens its answer).
# RACE: who pays first, on a day axis, one company per click. MEME: an original cartoon with a top and a bottom caption.
# STAIRS: the self practice as a ladder, easy to hard, each rung opens its exercise. DIRC: a drawn direction chip (no arrow characters).


def DMAP(start, decs, leaves, when, qs, answers):
    """decs: [(key, text, yes_leaf, no_target)] top to bottom; leaves: {key: (name, value)}; when: (title, text);
    qs: [(text, path keys, answer key)]; answers: {key: (title, html)}."""
    if MODE == 'pdf':
        return ('<table class="tbl2"><tr><th>השאלה</th><th>הכלי</th><th>אצל הוצאת דפים</th></tr>'
                + ''.join(f'<tr><td>{TX(q)}</td><td><b>{TX(answers[a][0])}</b></td><td>{TX(answers[a][1])}</td></tr>' for q, p, a in qs) + '</table>')
    W, cx, dw, dh, lw, lh = 760, 382, 300, 66, 176, 70
    ys = [140 + 122 * i for i in range(len(decs))]
    lx = 12 + lw / 2
    p = []
    def edge(k, d, lab=None, lx_=0, ly_=0, dash=False):
        da = ' stroke-dasharray="8 7"' if dash else ''
        base = f'<path d="{d}" fill="none" stroke="#c9d1e3" stroke-width="4"{da}/>'
        top = f'<path class="dm-e" data-k="{k}" d="{d}" pathLength="1" fill="none" stroke="#ff6a4d" stroke-width="6" stroke-linecap="round"/>'
        t = (f'<text class="dm-yn" data-k="{k}" x="{lx_}" y="{ly_}" text-anchor="middle" font-size="18" font-weight="800" fill="#5d6a86" direction="rtl">{lab}</text>' if lab else '')
        return base + top + t
    def leaf(k, x, y, name, val):
        return (f'<g class="dm-n dm-leaf" data-k="{k}" data-leaf="{k}"><rect x="{x - lw / 2}" y="{y - lh / 2}" width="{lw}" height="{lh}" rx="14"/>'
                f'<text x="{x}" y="{y - 6}" text-anchor="middle" font-size="18" font-weight="800" direction="rtl">{name}</text>'
                f'<text class="dm-v" x="{x}" y="{y + 24}" text-anchor="middle" font-size="25" font-weight="900" direction="ltr">{val}</text></g>')
    # start node and the edge to the first decision
    p.append(f'<g class="dm-n dm-s" data-k="n0"><rect x="{cx - 170}" y="10" width="340" height="58" rx="29"/><text x="{cx}" y="46" text-anchor="middle" font-size="20" font-weight="800" fill="#fff" direction="rtl">{start}</text></g>')
    p.append(edge('e0', f'M{cx} 68V{ys[0] - dh / 2}'))
    for i, (k, t, yes, no) in enumerate(decs):
        y = ys[i]
        p.append(edge('y' + k, f'M{cx - dw / 2} {y}H{12 + lw}', 'כן', (cx - dw / 2 + 12 + lw) / 2, y - 10))
        p.append(leaf(yes, lx, y, *leaves[yes]))
        if i + 1 < len(decs):
            p.append(edge('n' + k, f'M{cx} {y + dh / 2}V{ys[i + 1] - dh / 2}', 'לא', cx + 22, y + dh / 2 + 32))
        else:
            p.append(edge('n' + k, f'M{cx} {y + dh / 2}V{y + 122 - lh / 2}', 'לא', cx + 22, y + dh / 2 + 32))
            p.append(leaf(no, cx, y + 122, *leaves[no]))
        x0, x1 = cx - dw / 2, cx + dw / 2
        p.append(f'<g class="dm-n dm-d" data-k="{k}"><polygon points="{x0},{y} {x0 + 30},{y - dh / 2} {x1 - 30},{y - dh / 2} {x1},{y} {x1 - 30},{y + dh / 2} {x0 + 30},{y + dh / 2}"/>'
                 f'<text x="{cx}" y="{y + 7}" text-anchor="middle" font-size="19" font-weight="800" direction="rtl">{t}</text></g>')
    # the question the map cannot answer: when
    wx, wy = W - 12 - lw / 2, ys[1]
    p.append(edge('ew', f'M{cx + 170} 39H{wx}V{wy - lh / 2 - 6}', dash=True))
    p.append(f'<g class="dm-n dm-w" data-k="lw" data-leaf="when"><rect x="{wx - lw / 2}" y="{wy - lh / 2 - 6}" width="{lw}" height="{lh + 12}" rx="14"/>'
             f'<text x="{wx}" y="{wy - 6}" text-anchor="middle" font-size="19" font-weight="900" direction="rtl">{when[0]}</text>'
             f'<text x="{wx}" y="{wy + 22}" text-anchor="middle" font-size="17" font-weight="700" direction="rtl">{when[1]}</text></g>')
    H = ys[-1] + 122 + lh / 2 + 8
    svg = f'<svg class="dm-svg" viewBox="0 0 {W} {H:.0f}" dir="ltr" role="img" aria-label="מפת החלטה: איזה יחס עונה על איזו שאלה">' + ''.join(p) + '</svg>'
    qh = ''.join(f'<button class="dm-q" type="button" data-path="{" ".join(pt)}" data-a="{a}"><span class="dm-qn">{i + 1}</span><span>{TX(q)}</span></button>' for i, (q, pt, a) in enumerate(qs))
    ah = ''.join(f'<div class="dm-a" data-a="{k}"><b>{TX(t)}</b><p>{TX(h)}</p></div>' for k, (t, h) in answers.items())
    return (f'<div class="dmap"><div class="dm-side"><div class="dm-hint">{TX("בחרו שאלה, והמפה תדליק את הדרך אל הכלי.")}</div>{qh}'
            f'<div class="dm-ans"><div class="dm-a0">{TX("התשובה תופיע כאן.")}</div>{ah}</div></div><div class="card dm-map">{svg}</div></div>')


def RACE(rows, maxd=200):
    """Who pays first: per company, the day the money comes in (green) and the day it goes out to suppliers (red), and the days between.
    rows: (click, name, line, day in, label in, day out, label out, pill)."""
    if MODE == 'pdf':
        return ('<table class="tbl2"><tr><th>החברה</th><th>הכסף נכנס</th><th>הכסף יוצא</th><th>מה זה אומר</th></tr>'
                + ''.join(f'<tr><td><b>{TX(nm)}</b></td><td>{TX(li)}</td><td>{TX(lo)}</td><td>{TX(pill)}</td></tr>' for n, nm, ln, di, li, do, lo, pill in rows) + '</table>')
    W, x0, x1, y = 820, 34, 780, 62
    X = lambda d: x0 + (x1 - x0) * d / maxd
    out = ''
    for n, nm, ln, di, li, do, lo, pill in rows:
        neg = di < do
        a, b = (di, do) if neg else (do, di)
        col, bg = ('#107c41', '#dcf5e6') if neg else ('#c4421f', '#fde2da')
        ticks = ''.join(f'<line x1="{X(t):.1f}" y1="{y - 6}" x2="{X(t):.1f}" y2="{y + 6}" stroke="#8a93aa" stroke-width="2"/>'
                        f'<text x="{X(t):.1f}" y="{y + 52}" text-anchor="middle" font-size="15" font-weight="700" fill="#8a93aa">{t}</text>' for t in range(0, maxd, 50))
        svg = (f'<svg class="rc-svg" viewBox="0 0 {W} 122" dir="ltr" role="img" aria-label="מתי הכסף נכנס ומתי הוא יוצא">'
               f'<line x1="{x0 - 8}" y1="{y}" x2="{x1 + 18}" y2="{y}" stroke="#1b2d55" stroke-width="4" stroke-linecap="round"/><polygon points="{x1 + 32},{y} {x1 + 16},{y - 8} {x1 + 16},{y + 8}" fill="#1b2d55"/>{ticks}'
               f'<text x="{x1 + 10}" y="{y + 52}" text-anchor="middle" font-size="15" font-weight="700" fill="#8a93aa" direction="rtl">{maxd} ימים</text>'
               f'<rect class="rc-gap" x="{X(a):.1f}" y="{y - 9}" width="{X(b) - X(a):.1f}" height="18" rx="9" fill="{bg}" stroke="{col}" stroke-width="3"/>'
               f'<g class="rc-c rc-in" style="--f:{x0 - X(di):.1f}px"><circle cx="{X(di):.1f}" cy="{y}" r="15" fill="#25a65f" stroke="#fff" stroke-width="3"/><text x="{X(di):.1f}" y="{y + 6}" text-anchor="middle" font-size="16" font-weight="900" fill="#fff">₪</text></g>'
               f'<g class="rc-c rc-out" style="--f:{x0 - X(do):.1f}px"><circle cx="{X(do):.1f}" cy="{y}" r="15" fill="#c4421f" stroke="#fff" stroke-width="3"/><text x="{X(do):.1f}" y="{y + 6}" text-anchor="middle" font-size="16" font-weight="900" fill="#fff">₪</text></g>'
               f'<text class="rc-l" x="{min(max(X(di), 120), W - 150):.1f}" y="{y - 26}" text-anchor="middle" font-size="19" font-weight="800" fill="#107c41" direction="rtl">{li}</text>'
               f'<text class="rc-l" x="{min(max(X(do), 120), W - 150):.1f}" y="{y + 34}" text-anchor="middle" font-size="19" font-weight="800" fill="#c4421f" direction="rtl">{lo}</text></svg>')
        out += ST(n, f'<div class="rc-who"><b>{TX(nm)}</b><span class="rc-pill {"g" if neg else "r"}">{TX(pill)}</span><p>{TX(ln)}</p></div><div class="rc-track">{svg}</div>', cls='rc-row')
    return f'<div class="race">{out}</div>'


def MEME(key, top, bot, n=0, cls=''):
    """An original cartoon with a top and a bottom caption. Not in the printed summary."""
    if MODE == 'pdf':
        return ''
    inner = f'<div class="mm-t">{TX(top)}</div><div class="mm-a">{_svg(TOONS[key])}</div><div class="mm-b">{TX(bot)}</div>'
    return ST(n, inner, cls='meme ' + cls) if n else f'<div class="meme {cls}">{inner}</div>'


def STAIRS(items):
    """The self practice as a ladder, easy to hard: (rung, title, kind, slide id). Each rung opens its exercise."""
    if MODE == 'pdf':
        return ('<table class="tbl2"><tr><th>מדרגה</th><th>התרגול</th><th>סוג</th></tr>'
                + ''.join(f'<tr><td class="amt">{k}</td><td>{TX(t)}</td><td>{TX(kd)}</td></tr>' for k, t, kd, sid in items) + '</table>')
    n = len(items)
    return ('<div class="stairs">' + ''.join(
        f'<button class="stp" type="button" data-go="{sid}" style="--k:{k}"><span class="stp-k">{TX(f"מדרגה {k}")}</span><b>{TX(t)}</b><span class="stp-kd">{TX(kd)}</span>'
        f'<span class="stp-dots">' + ''.join(f'<i class="{"on" if j < k else ""}"></i>' for j in range(n)) + '</span></button>' for k, t, kd, sid in items) + '</div>')


def DIRC(way, good, lab):
    """A drawn direction chip: way up, down or flat; good: g (green), r (red) or n (grey)."""
    return f'<span class="dch {way} dc-{good}" dir="rtl"><i></i>{TX(lab)}</span>'


# ---------------------------------------------------------------- active layer (Shay, 17.12.2026: "יותר אקטיבי ופחות מצגתי ... ותשפר פדגוגיה")
# GUESS: the students commit to a guess before the slide reveals the number. TRY: they compute it themselves and check (result only,
# a cue on the first miss, the answer with its explanation on the second). LAB7: the cash cycle as three sliders, with three challenges.
# All deck only: the summary PDF keeps the worked content.
def GUESS(q, opts, a, after='', fl=True):
    if MODE != 'deck':
        return ''
    bs = ''.join(f'<button type="button" class="gq-b" data-i="{i}">{TX(o)}</button>' for i, o in enumerate(opts))
    h = (f'<div class="gq" data-a="{a}"><span class="gq-q"><i>נחשו קודם</i>{TX(q)}</span><span class="gq-o">{bs}</span>'
         f'<span class="gq-a">{TX(after)}</span></div>')
    return f'<div class="flw">{h}</div>' if fl else h   # floats over the part still hidden, and leaves at the first click


def TRY(q, val, tol, show, cue, why, unit='', fl=True):
    if MODE != 'deck':
        return ''
    h = (f'<div class="ty" data-v="{val}" data-tol="{tol}"><span class="ty-q"><i>נסו לבד</i>{TX(q)}</span>'
            f'<span class="ty-in"><input class="ty-i" inputmode="decimal" dir="ltr" autocomplete="off" aria-label="התשובה שלכם">'
            f'<span class="ty-u">{TX(unit)}</span><button type="button" class="ty-b">בדיקה</button></span>'
            f'<span class="ty-m"></span><span class="ty-cue" hidden>{TX(cue)}</span><span class="ty-why" hidden>{TX("התשובה: " + show + ". " + why)}</span></div>')
    return f'<div class="flw">{h}</div>' if fl else h


def LAB7(presets, challenges):
    """presets: [(name, inv, cus, sup, cost_per_day or None)]; challenges: [(text, preset index or -1, test, done text)],
    test in JS terms on c (cycle), i, u, s (inventory, customer, supplier days)."""
    if MODE != 'deck':
        return ''
    import json as _j
    pb = ''.join(f'<button type="button" class="lb-p" data-p="{k}">{TX(p[0])}</button>' for k, p in enumerate(presets))
    sl = ''.join(f'<label class="lb-r lb-{k}"><span class="lb-n">{TX(n)}</span><input type="range" min="0" max="{mx}" step="1" data-k="{k}" dir="ltr">'
                 f'<b class="lb-v" data-k="{k}">0</b></label>' for k, n, mx in (('i', 'ימי מלאי', 200), ('u', 'ימי לקוחות', 200), ('s', 'ימי ספקים', 200)))
    ch = ''.join(f'<li data-p="{p}" data-t="{t}"><span class="lb-ck"></span><span class="lb-ct">{TX(x)}</span><span class="lb-cd">{TX(d)}</span></li>'
                 for x, p, t, d in challenges)
    data = _j.dumps([dict(n=p[0], i=p[1], u=p[2], s=p[3], c=p[4]) for p in presets], ensure_ascii=False).replace('"', '&quot;')
    tl = ('<div class="lb-tl" dir="ltr"><div class="lb-ax"></div><div class="lb-seg lb-si">מלאי</div><div class="lb-seg lb-su">לקוחות</div>'
          '<div class="lb-gap"></div><div class="lb-mk lb-ms"><span>משלמים לספק</span></div><div class="lb-mk lb-mu"><span>הכסף חוזר מהלקוח</span></div>'
          '<div class="lb-tk">' + ''.join(f'<i style="left:{d / 3}%">{d}</i>' for d in range(0, 301, 50)) + '</div></div>')
    return (f'<div class="lab7" data-p="{data}"><div class="lb-top"><span class="lb-pl">חברה:</span>{pb}</div>'
            f'<div class="lb-g"><div class="lb-ctl card">{sl}</div><div class="lb-out card">{tl}'
            '<div class="lb-res"><span>מחזור המזומנים</span><b class="lb-c">0</b><span>ימים</span><span class="lb-mn"></span></div>'
            '<div class="lb-msg"></div></div></div><ol class="lb-ch">' + ch + '</ol></div>')


def INJECT(sid, marker, html):
    """Put an active block into the slide just built: after the first `marker` in its body, or at the top when marker is ''."""
    s = SL[-1]
    assert s['id'] == sid, (s['id'], sid)
    if not html:
        return
    b = s['body']
    k = b.find(marker) + len(marker) if marker else 0
    assert not marker or k >= len(marker), (sid, marker)
    s['body'] = b[:k] + html + b[k:]
