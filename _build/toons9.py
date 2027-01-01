# Meeting 9 (31.12.2026): the whole cast of the course, drawn again by hand. A soft wobbling pencil line, crayon colouring that leaves the lines a little, and
# handwritten words (the letters of board9.js). Everything is original drawing, no photograph and no stock art. draw9.js (slides) and board9.js (boards) draw it line by line.
exec(open(os.path.join(H, 'toons8.py'), encoding='utf8').read())
import math, random
_I9, _SK9, _BL9 = '#43344f', '#fbdcc4', '#f59a8b'

# ---- the hand: a path is cut into short steps and shaken a little; sharp corners stay
def _fl(d):
    T = re.findall(r'[MLHVCQZ]|-?\d*\.?\d+', d); out, cur, i, c, p, s0 = [], [], 0, None, (0, 0), (0, 0)
    num = lambda n: [float(T[i + j]) for j in range(n)]
    def go(f, L, corner=True):
        n = max(2, round(L / 10))
        for j in range(1, n + 1): cur.append((*f(j / n), j == n and corner))
    while i < len(T):
        if T[i].isalpha(): c = T[i]; i += 1
        if c == 'M':
            if cur: out.append((cur, False))
            p = s0 = tuple(num(2)); i += 2; cur = [(*p, True)]; c = 'L'
        elif c == 'Z':
            a, b = p, s0
            if math.dist(a, b) > 1: go(lambda t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t), math.dist(a, b))
            out.append((cur, True)); cur = []; p = s0
        elif c in 'LHV':
            q = tuple(num(2)) if c == 'L' else (num(1)[0], p[1]) if c == 'H' else (p[0], num(1)[0]); i += 2 if c == 'L' else 1; a = p
            go(lambda t: (a[0] + (q[0] - a[0]) * t, a[1] + (q[1] - a[1]) * t), math.dist(a, q)); p = q
        elif c == 'Q':
            x1, y1, x, y = num(4); i += 4; a = p
            go(lambda t: ((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * x1 + t * t * x, (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * y1 + t * t * y), (math.dist(a, (x1, y1)) + math.dist((x1, y1), (x, y))) * .92); p = (x, y)
        elif c == 'C':
            x1, y1, x2, y2, x, y = num(6); i += 6; a = p
            go(lambda t: tuple((1 - t) ** 3 * a[k] + 3 * t * (1 - t) ** 2 * (x1, y1)[k] + 3 * t * t * (1 - t) * (x2, y2)[k] + t ** 3 * (x, y)[k] for k in (0, 1)), (math.dist(a, (x1, y1)) + math.dist((x1, y1), (x2, y2)) + math.dist((x2, y2), (x, y))) * .86); p = (x, y)
    if cur: out.append((cur, False))
    return out
_n1 = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def _wb(d, a=1.1, dx=0, dy=0, seed=0):
    r = random.Random(sum(map(ord, d)) + seed); o = ''
    for P, z in _fl(d):
        f1, f2, f3 = (r.uniform(0, 6.3) for _ in range(3)); W = []
        for k, (x, y, c) in enumerate(P): W.append((x + dx + a * (math.sin(k * .9 + f1) * .7 + math.sin(k * .37 + f2)), y + dy + a * (math.cos(k * .8 + f3) * .7 + math.sin(k * .31 + f1)), c))
        if z and len(W) > 3: W[-1] = (W[0][0] + r.uniform(-1, 1) * a, W[0][1] + r.uniform(-1, 1) * a, True)
        def sharp(k):
            if not P[k][2] or k in (0, len(P) - 1): return False
            a1, a2 = math.atan2(P[k][1] - P[k - 1][1], P[k][0] - P[k - 1][0]), math.atan2(P[k + 1][1] - P[k][1], P[k + 1][0] - P[k][0]); return abs((a2 - a1 + math.pi) % (2 * math.pi) - math.pi) > .6
        o += f'M{_n1(W[0][0])} {_n1(W[0][1])}'
        for k in range(1, len(W)):
            if k == len(W) - 1 or sharp(k): o += f'L{_n1(W[k][0])} {_n1(W[k][1])}'
            else: o += f'Q{_n1(W[k][0])} {_n1(W[k][1])} {_n1((W[k][0] + W[k + 1][0]) / 2)} {_n1((W[k][1] + W[k + 1][1]) / 2)}'
    return o
def _dk(c, k=.78): return '#' + ''.join(f'{round(int(c[i:i + 2], 16) * k):02x}' for i in (1, 3, 5))
def _ln(d, w=3, s=_I9, a=1.1): return f'<path d="{_wb(d, a)}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def _cr(d, c, gap=9, o=.34, w=3, ang=.62):               # crayon: one zigzag that stays inside the shape
    P = [[(x, y) for x, y, _ in p] for p, _ in _fl(d)]; cs, sn = math.cos(ang), math.sin(ang); R = [[(x * cs + y * sn, y * cs - x * sn) for x, y in p] for p in P]
    ys = [y for p in R for _, y in p]; y, rows, r = min(ys) + gap * .6, [], random.Random(len(d))
    while y < max(ys):
        X = sorted(a[0] + (y - a[1]) / (b[1] - a[1]) * (b[0] - a[0]) for p in R for a, b in zip(p, p[1:] + p[:1]) if (a[1] <= y < b[1]) or (b[1] <= y < a[1]))
        rows += [(X[i] + 4, X[i + 1] - 4, y) for i in range(0, len(X) - 1, 2) if X[i + 1] - X[i] > 12]; y += gap
    q = ''
    for n, (a, b, y) in enumerate(rows):
        if n % 2: a, b = b, a
        p0, p1 = (a + r.uniform(-2, 2), y), (b + r.uniform(-2, 2), y + gap * .5); q += ('L' if n and abs(rows[n - 1][2] - y) < gap * 1.2 else 'M') + ' '.join(_n1(v) for v in (p0[0] * cs - p0[1] * sn, p0[0] * sn + p0[1] * cs)) + 'L' + ' '.join(_n1(v) for v in (p1[0] * cs - p1[1] * sn, p1[0] * sn + p1[1] * cs))
    return f'<path data-f="1" d="{q}" fill="none" stroke="{c}" stroke-width="{w}" stroke-opacity="{o}" stroke-linecap="round" stroke-linejoin="round"/>' if q else ''
def _fi(d, c, cray=True, o=1): return f'<path data-f="1" d="{_wb(d, 1.6, 2.4, 1.8, 5)}" fill="{c}" fill-opacity="{o}"/>' + (_cr(d, _dk(c)) if cray else '')
def _o(d, c, w=3, cray=True, s=_I9): return _fi(d, c, cray) + _ln(d, w, s)
def _el(x, y, rx, ry=None):
    ry = ry or rx; k = .5523; return f'M{x + rx} {y}C{x + rx} {y + ry * k} {x + rx * k} {y + ry} {x} {y + ry}C{x - rx * k} {y + ry} {x - rx} {y + ry * k} {x - rx} {y}C{x - rx} {y - ry * k} {x - rx * k} {y - ry} {x} {y - ry}C{x + rx * k} {y - ry} {x + rx} {y - ry * k} {x + rx} {y}Z'
def _rc(x, y, w, h): return f'M{x} {y}L{x + w} {y}L{x + w} {y + h}L{x} {y + h}Z'
def _dt(x, y, r, c=_I9): return f'<ellipse data-f="1" cx="{x}" cy="{y}" rx="{r}" ry="{r * 1.15:.1f}" fill="{c}"/>'
def _at(x, y, k, inner, r=0, flip=False): return f'<g transform="translate({x} {y}) rotate({r}) scale({-k if flip else k} {k})">{inner}</g>'
def _limb(pts, w=13):
    L, Rr = [], []
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]; t = math.atan2(b[1] - a[1], b[0] - a[0]); L.append((x - math.sin(t) * w / 2, y + math.cos(t) * w / 2)); Rr.append((x + math.sin(t) * w / 2, y - math.cos(t) * w / 2))
    Q = L + Rr[::-1]; return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in Q) + 'Z'
def _ck(*L): return ''.join(f'<g class="ck">{x}</g>' for x in L)

# ---- handwriting: the single stroke letters of board9.js, with its rule for numbers inside Hebrew
_GL = {}
for _m in re.finditer(r"'(.)':\[([\d.]+),((?:'[^']*',?)+)\]", R('board9.js').split('const LTR')[0]): _GL[_m[1]] = (float(_m[2]), re.findall(r"'([^']*)'", _m[3]))
def _tw(t, s): return sum(5 * s / 10 if c == ' ' else (_GL[c][0] + 1.9) * s / 10 for c in t) - 1.9 * s / 10
def _hw(x, y, t, s=20, c=_I9, anc='c', w=None):           # one path for each word
    u = s / 10; X = {'c': x + _tw(t, s) / 2, 'r': x, 'l': x + _tw(t, s)}[anc]; W_ = lambda ch: (5 if ch == ' ' else _GL[ch][0] + 1.9) * u; o, r, wd = '', random.Random(sum(map(ord, t))), []
    def put(ch, px):
        if ch == ' ': wd.append([]); return
        dy, k = r.uniform(-.04, .04) * s, u * r.uniform(.98, 1.03)
        for d in _GL[ch][1]:
            n = [0]
            def f(m): n[0] += 1; return _n1(px + float(m[0]) * k if n[0] % 2 else y - s + dy + float(m[0]) * k) + ' '
            wd[-1].append(re.sub(r'\s+(?=[A-Z]|$)', '', re.sub(r'-?\d*\.?\d+\s*', f, d)))
    wd.append([])
    for run in re.findall(r'(?:(?<=\s)[+-])?\d[\d,.]*%?(?: [-+=×/] \d[\d,.]*%?)*|\D', t) if re.search('[א-ת]', t) else [t]:
        if len(run) > 1 or run.isdigit() or not re.search('[א-ת]', t):
            m = re.fullmatch(r'(.*?)([.,]?)', run); run, tail = m[1], m[2]; ww = sum(map(W_, run)); q = X - ww
            for ch in run: put(ch, q + (0 if ch == ' ' else 0)); q += W_(ch)
            X -= ww
            if tail: X -= W_(tail); put(tail, X)
        else: X -= W_({'(': ')', ')': '('}.get(run, run)); put({'(': ')', ')': '('}.get(run, run), X)
    return ''.join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w or max(1.9, s * .115):.1f}" stroke-linecap="round" stroke-linejoin="round"/>' for g in wd for d in g)
def _bb(cx, cy, lines, tx, ty, s=20, c='#ffffff', tc=_I9, lh=1.62):   # a speech bubble: hand drawn, with a small curved tail
    w = max(_tw(t, s) for t in lines) + s * 1.9; h = len(lines) * s * lh + s * 1.15; x, y = cx - w / 2, cy - h / 2; q = min(24, h / 2.4); dn = ty > cy
    if y + q < ty < y + h - q:                              # the speaker stands beside the bubble
        sx, si = (x + w, 1) if tx > cx else (x, -1); d = f'M{x + q} {y}L{x + w - q} {y}Q{x + w} {y} {x + w} {y + q}' + (f'L{sx} {ty - 9}L{tx} {ty}L{sx} {ty + 9}' if si > 0 else '') + f'L{x + w} {y + h - q}Q{x + w} {y + h} {x + w - q} {y + h}L{x + q} {y + h}Q{x} {y + h} {x} {y + h - q}' + (f'L{sx} {ty + 9}L{tx} {ty}L{sx} {ty - 9}' if si < 0 else '') + f'L{x} {y + q}Q{x} {y} {x + q} {y}Z'
        return _fi(d, c, False) + _ln(d, 2.8) + ''.join(_hw(cx, y + s * 1.7 + i * s * lh, t, s, tc) for i, t in enumerate(lines))
    bx = max(x + q + 14, min(x + w - q - 14, cx + (tx - cx) * .5)); e = y + h if dn else y; t1, t2 = (f'L{bx + 11} {e}Q{bx + (tx - bx) * .35} {e + (ty - e) * .7} {tx} {ty}Q{bx - 8 + (tx - bx) * .1} {e + (ty - e) * .5} {bx - 11} {e}', '') if dn else ('', f'L{bx - 11} {e}Q{bx + (tx - bx) * .35} {e + (ty - e) * .7} {tx} {ty}Q{bx + 8 + (tx - bx) * .1} {e + (ty - e) * .5} {bx + 11} {e}')
    d = f'M{x + q} {y}{t2}L{x + w - q} {y}Q{x + w} {y} {x + w} {y + q}L{x + w} {y + h - q}Q{x + w} {y + h} {x + w - q} {y + h}{t1}L{x + q} {y + h}Q{x} {y + h} {x} {y + h - q}L{x} {y + q}Q{x} {y} {x + q} {y}Z'
    return _fi(d, c, False) + _ln(d, 2.8) + ''.join(_hw(cx, y + s * 1.7 + i * s * lh, t, s, tc) for i, t in enumerate(lines))

# ---- faces. The head is centred on 0,0; the body goes down to 138
def _ey(k, look=0):
    e = lambda x: f'<ellipse data-f="1" cx="{x + look}" cy="4" rx="5.4" ry="7.4" fill="{_I9}"/><circle data-f="1" cx="{x + look + 1.8}" cy="1" r="2.1" fill="#fff"/>'
    up, wk = (lambda x: _ln(f'M{x - 8} 6Q{x} -6 {x + 8} 6', 3.2)), (lambda x: _ln(f'M{x - 8} 2Q{x} 10 {x + 8} 1', 3.2) + _ln(f'M{x + 8} 1L{x + 13} -2', 2.4))
    big = lambda x: f'<ellipse data-f="1" cx="{x + look}" cy="3" rx="8" ry="10" fill="{_I9}"/><circle data-f="1" cx="{x + look + 2.6}" cy="-1" r="3.3" fill="#fff"/><circle data-f="1" cx="{x + look - 2.4}" cy="7" r="1.7" fill="#fff"/>'
    lid = lambda x: e(x) + _fi(f'M{x - 9} 4Q{x} -9 {x + 9} 4Z', _SK9, False) + _ln(f'M{x - 9} 3L{x + 9} 3', 3)
    return {'dot': e(-17) + e(17), 'joy': up(-18) + up(18), 'wink': e(-17) + wk(18), 'big': big(-18) + big(18), 'lid': lid(-17) + lid(17), 'x': _ln('M-24 -2L-11 10M-11 -2L-24 10M11 -2L24 10M24 -2L11 10', 3), 'sleep': _ln('M-26 4Q-18 11 -10 4M10 4Q18 11 26 4', 3.2)}[k]
def _mo(k):
    return {'smile': _ln('M-10 21Q0 31 11 20', 3), 'grin': _o('M-15 18Q0 24 16 17Q14 34 0 35Q-13 34 -15 18Z', '#ffffff', 2.8, False) + _ln('M-13 26Q0 31 13 25', 1.6), 'open': _o('M-9 20Q0 16 9 20Q8 33 0 34Q-8 33 -9 20Z', '#e0637a', 2.8, False), 'kiss': _o('M-7 20Q-2 15 1 20Q6 15 9 21Q5 25 9 29Q2 35 -6 29Q-2 25 -7 20Z', '#e8627c', 2.4, False),
            'flat': _ln('M-9 25L9 24', 3), 'sad': _ln('M-10 29Q0 20 10 29', 3), 'wavy': _ln('M-12 25Q-6 19 0 25Q6 31 12 24', 3), 'o': _o(_el(0, 26, 5, 6), '#e0637a', 2.6, False), 'x0': _ln('M-9 27Q0 33 9 27', 2.8)}[k]
_ch = lambda x=0: _cr(_el(-28 + x, 17, 9, 7), _BL9, 4, .75, 2.4) + _cr(_el(28 + x, 17, 9, 7), _BL9, 4, .75, 2.4)
_HD = 'M-43 -6C-46 24 -26 43 0 43C26 43 46 24 43 -6C40 -46 -40 -46 -43 -6Z'
_BD = 'M-19 44C-34 50 -38 84 -37 110L37 110C38 84 34 50 19 44Z'
def _legs(c, sh='#6b5474'): return _o('M-31 108L-29 132L-5 132L0 118L5 132L29 132L31 108Z', c) + _o(_el(-18, 136, 14, 7), sh, 2.8, False) + _o(_el(18, 136, 14, 7), sh, 2.8, False)
def _arms(k, c, hand=True):
    P = {'down': ([(-30, 58), (-42, 78), (-44, 100)], [(30, 58), (42, 78), (44, 100)]), 'up': ([(-30, 60), (-50, 50), (-58, 24)], [(30, 60), (50, 50), (58, 24)]), 'out': ([(-30, 60), (-52, 66), (-70, 58)], [(30, 60), (52, 66), (70, 58)]), 'left': ([(-30, 60), (-52, 60), (-72, 48)], [(30, 58), (42, 78), (44, 100)]),
         'right': ([(-30, 58), (-42, 78), (-44, 100)], [(30, 60), (52, 60), (72, 48)]), 'front': ([(-32, 60), (-40, 84), (-14, 88)], [(32, 60), (40, 84), (14, 88)]), 'chin': ([(-30, 58), (-42, 78), (-44, 100)], [(32, 62), (46, 74), (34, 48)]), 'hip': ([(-30, 58), (-54, 74), (-36, 94)], [(30, 58), (54, 74), (36, 94)])}[k]
    return ''.join(_o(_limb(p, 14), c, 2.8, False) + (_o(_el(p[-1][0], p[-1][1], 8), _SK9, 2.6, False) if hand else '') for p in P)
def _V(x, y, r=0): return _at(x, y, 1, _o('M-6 0L-12 -20Q-9 -26 -5 -21L0 -6L5 -22Q10 -26 12 -20L7 1Q8 12 0 13Q-9 12 -6 0Z', _SK9, 2.6, False), r)
def _hair(k, front=False):
    if k in ('long', 'curt'):
        if not front: return 'M-44 -8C-56 -62 56 -62 44 -8C52 26 56 62 49 90Q38 98 26 92L24 30L-24 30L-26 92Q-38 98 -49 90C-56 62 -52 26 -44 -8Z'
        return 'M1 -47C-34 -50 -47 -26 -46 12C-36 -2 -12 -16 1 -47C14 -16 36 -2 46 12C47 -26 34 -50 1 -47Z'
    if k == 'side': return 'M12 -48C-34 -54 -48 -26 -46 10C-34 -4 -4 -10 12 -34C22 -12 36 -4 45 10C48 -22 38 -46 12 -48Z' if front else _hair('long')
def _c(name, face=None, arms=None, legs=True):
    """One figure of the cast. face = (eyes, mouth)."""
    F = {'smile': ('joy', 'grin'), 'peace': ('big', 'smile'), 'kiss': ('wink', 'kiss'), 'prof': ('dot', 'smile'), 'yoel': ('lid', 'flat'), 'hila': ('dot', 'grin')}.get(name, ('dot', 'smile')); f = face or F; A = arms or {'smile': 'hip', 'peace': 'up', 'kiss': 'front', 'hila': 'front'}.get(name, 'down')
    H_ = lambda hair, back, front, body, leg, extra='', pre='', look=0, over='': ((_o(back, hair) if back else '') + (_legs(leg) if legs else '') + _o(_BD, body) + pre + _arms(A, body, name != 'peace' or A != 'up') + _o(_HD, _SK9, 3, False) + _ch(look) + _ey(f[0], look) + _ln(f'M{look} 9Q{-4 + look} 15 {1 + look} 16', 2, '#c98a6c') + _at(look, 0, 1, _mo(f[1])) + (_o(front, hair) if front else '') + extra + over)
    if name == 'smile': return H_('#5a3f38', _hair('long'), _hair('curt', True), '#fbf0cf', '#7a8fd0', _ln('M-14 45L-4 60L0 50L4 60L14 45', 2.6) + _ln('M0 62L0 106', 2) + _dt(5, 76, 2.2, '#b99f5c') + _dt(5, 92, 2.2, '#b99f5c') + _ln('M-26 -30Q-36 -10 -38 6M26 -32Q38 -12 39 6M-46 40Q-49 62 -45 82M46 40Q49 62 45 82', 1.8, '#9a7a6c'))
    if name == 'peace': return H_('#3a2c33', _hair('long'), _hair('side', True), '#5b86e5', '#454a66', _o('M-13 45L-9 108L9 108L13 45Q0 56 -13 45Z', '#4b5170', 2.6) + _ln('M-26 -30Q-36 -10 -38 6M-44 40Q-49 62 -44 82M46 40Q49 62 44 82', 1.8, '#7c656e') + (_V(-59, 14, -10) + _V(59, 14, 12) if A == 'up' else ''))
    if name == 'kiss': return H_('#a87a52', _hair('long'), _hair('side', True), '#f3e6d2', '#c98f7b', _ln('M-24 58L-26 106M-8 54L-8 108M8 54L8 108M24 58L26 106', 1.8, '#cdb898') + _ln('M-26 -30Q-36 -10 -38 6M-46 36Q-50 60 -45 84M46 36Q50 60 45 84', 2.2, '#dcb283')
                                 + _ln('M-46 -4C-52 -72 52 -72 46 -4', 9) + _ln('M-46 -4C-52 -72 52 -72 46 -4', 4, '#ff7d62') + _o(_el(-48, 4, 10, 16), '#ff7d62', 3) + _o(_el(48, 4, 10, 16), '#ff7d62', 3))
    if name == 'prof': return H_('#80573f', 'M-40 -14C-46 -62 58 -64 46 -10C64 14 50 34 62 54C54 74 66 92 50 104Q30 100 26 86L22 30L-22 30L-30 60Q-46 50 -42 30C-48 14 -44 0 -40 -14Z', 'M-18 -46C-40 -42 -46 -22 -44 2C-34 -6 -28 -20 -18 -34C0 -14 34 -14 45 12C50 -30 24 -56 -18 -46Z', '#6b5b95', '#4a4468', _ln('M48 10Q58 26 50 44M54 58Q58 76 48 92M-4 -40Q22 -34 34 -12', 2.2, '#bd8e66'), look=-6)
    if name == 'yoel': return H_('#2f2530', None, 'M-44 -2C-54 -40 -34 -60 -14 -56C0 -72 34 -66 38 -50C52 -42 48 -14 44 0C40 -12 38 -22 30 -28C10 -22 -14 -30 -30 -26C-38 -20 -40 -12 -44 -2Z', '#494556', '#5d6a8c', ''.join(_dt(x, y, 1, '#8a7672') for x, y in ((-24, 26), (-18, 32), (-10, 36), (0, 38), (10, 36), (18, 32), (24, 26), (-28, 20), (28, 20), (-14, 28), (15, 28))) + _ln('M-28 -9Q-17 -15 -8 -9M8 -9Q17 -15 28 -9', 5, '#2f2530') + _ln('M18 -52Q30 -46 26 -36Q18 -30 14 -38', 2, '#7a6a78'), pre=_o('M-12 45L0 66L12 45Z', '#c9c4d0', 2.4, False))
    if name == 'hila': return H_('#35272f', _hair('long'), _hair('curt', True), '#f58fb4', '#5d6a8c', _ln('M-30 -5L-6 -5L-6 13L-30 13ZM6 -5L30 -5L30 13L6 13ZM-6 1L6 1M-30 0L-42 -3M30 0L42 -3', 3.4, '#2d3a66', .6) + _ln('M-26 -32Q-36 -12 -38 4M-46 40Q-49 62 -45 82M46 40Q49 62 45 82', 1.8, '#7c656e'), pre=''.join(_ln(f'M{-33 - i * .8} {58 + i * 14}Q0 {64 + i * 14} {33 + i * .8} {58 + i * 14}', 5.5, '#7c7a46', .6) for i in range(4)))
    if name == 'barista': return H_('#96603c', 'M28 -40C62 -44 66 -6 54 18Q46 26 42 14C50 -6 44 -22 28 -24Z', 'M-46 0C-52 -58 52 -58 46 0C38 -20 18 -30 -6 -30C-26 -28 -38 -16 -46 0Z', '#35b3a2', '#5d6a8c', '', pre=_o('M-18 56L18 56L22 104L-22 104Z', '#ffffff', 2.6) + _ln('M-8 78Q0 84 8 78', 2, '#d08a5a'))
    if name == 'banker': return H_('#46424e', None, 'M-46 -2C-52 -56 52 -58 46 -2C42 -18 30 -28 14 -30C-10 -26 -34 -26 -46 -2Z', '#33467e', '#33467e', '', pre=_o('M-13 45L0 62L13 45Z', '#ffffff', 2.4, False) + _o('M-4 58L4 58L7 84L0 94L-7 84Z', '#e4556a', 2.4))
    if name == 'invest': return H_('#e9d6b0', None, None, '#3b4c80', '#3b4c80', _ln('M-16 -36Q-10 -44 -2 -38M4 -40Q10 -46 16 -37', 2), pre=_o('M-13 45L0 62L13 45Z', '#ffffff', 2.4, False) + _o('M-4 58L4 58L7 84L0 94L-7 84Z', '#ff8a5c', 2.4))
    if name == 'tax': return H_('#5a5566', None, 'M-44 -4C-46 -16 -44 -26 -40 -32L40 -32C44 -26 46 -16 44 -4Q38 -18 34 -22L-34 -22Q-38 -18 -44 -4Z', '#8a90a6', '#5d6278', '', over=_o('M-30 -34L-27 -72L27 -72L30 -34Z', '#4b5170') + _o('M-50 -32Q0 -42 50 -32Q0 -22 -50 -32Z', '#4b5170') + _ln('M-28 -44Q0 -50 28 -44', 5, '#e4556a'))
    if name == 'detect': return H_('#6b4a38', None, 'M-44 0C-46 -14 -42 -22 -38 -26L38 -26C42 -22 46 -14 44 0Q36 -14 32 -18L-32 -18Q-36 -14 -44 0Z', '#c9a26c', '#7a6652', _ln('M-10 46L-16 66L0 58L16 66L10 46M0 60L0 106', 2.4), over=_o('M-32 -28C-32 -66 32 -66 32 -28Z', '#a5713f') + _o('M-60 -24Q0 -44 60 -24Q0 -10 -60 -24Z', '#a5713f') + _ln('M-31 -36Q0 -44 31 -36', 5, '#5a3a22'))
    if name == 'founder': return H_('#d9713f', 'M-44 -10C-62 -46 -22 -62 0 -58C22 -62 62 -46 44 -10C60 4 58 24 48 32L-48 32C-58 24 -60 4 -44 -10Z', 'M-45 2C-52 -40 -28 -54 0 -52C28 -54 52 -40 45 2C38 -8 34 -18 24 -24C16 -16 4 -18 0 -26C-6 -18 -18 -16 -24 -24C-34 -18 -38 -8 -45 2Z', '#ffd36b', '#7a8fd0', _o(_el(0, -64, 15, 13), '#d9713f'))
    if name == 'shay': return H_('#8d8683', None, 'M-44 -4C-50 -50 50 -52 44 -4C42 -14 38 -22 32 -26C22 -34 12 -28 0 -31C-12 -28 -22 -34 -32 -26C-38 -22 -42 -14 -44 -4Z', '#33467e', '#5d6278',
        _cr('M-43 8C-42 34 -24 43 0 43C24 43 42 34 43 8L35 8C32 20 20 24 14 34L-14 34C-20 24 -32 20 -35 8Z', '#7d7672', 5, .8, 2.6) + _o('M-19 21Q-10 12 0 17Q10 12 19 21Q10 23 0 21Q-10 23 -19 21Z', '#4a3a36', 2.4, False) + _o('M-6 35L6 35L0 42Z', '#4a3a36', 1.8, False) + _ln('M-31 -7L-5 -7Q-5 14 -18 14Q-31 12 -31 -7ZM5 -7L31 -7Q31 12 18 14Q5 14 5 -7ZM-5 -3Q0 -6 5 -3M-31 -4L-43 -7M31 -4L43 -7', 3.6, '#2b2540', .5) + _ln('M-28 -15Q-18 -21 -8 -15M8 -17Q18 -25 28 -17', 4.4, '#4a3a36') + _at(52, -17, .8, _o('M-16 4L22 -10L26 -2L-13 12Z', '#f7c545', 2.6) + _o('M22 -10L30 -13L34 -5L26 -2Z', '#f58fa3', 2.2), -14), pre=_o('M-14 45L0 72L14 45Z', '#f2c9ad', 2.4, False) + _ln('M-14 45L-22 58L-4 70M14 45L22 58L4 70', 2.6))
    if name == 'standup': return H_('#33292e', None, 'M-44 -4C-50 -44 -26 -60 2 -57C32 -60 50 -40 44 -4C42 -14 40 -20 36 -26C22 -36 -6 -28 -28 -34C-36 -26 -42 -16 -44 -4Z', '#3b3a44', '#6d97cf', _ln('M-28 -9Q-18 -17 -8 -10M8 -11Q18 -19 28 -9', 4.4, '#33292e') + _ln('M-22 -48Q-8 -40 10 -46M4 -54Q18 -48 28 -40', 2, '#7b6a70') + ''.join(_dt(x, y, .9, '#a08a80') for x, y in ((-26, 28), (-18, 35), (18, 35), (26, 28), (-9, 39), (9, 39))), pre=_o('M-11 45L0 62L11 45Z', _SK9, 2.4, False) + _ln('M-11 45L-20 56L-2 64M11 45L20 56L2 64', 2.6))
    raise KeyError(name)
def _tall9(h=300, c='#8d93a8'):                              # always too tall: the head is somewhere above the picture. The feet stand at 138
    y = 138 - h
    return _o(f'M-36 {y + 150}L-34 128L-6 128L0 {y + 176}L6 128L34 128L36 {y + 150}Z', '#5d6278') + _o(_el(-20, 134, 17, 8), '#6b5474', 2.8, False) + _o(_el(20, 134, 17, 8), '#6b5474', 2.8, False) + _o(f'M-18 {y}C-48 {y + 6} -52 {y + 50} -48 {y + 156}L48 {y + 156}C52 {y + 50} 48 {y + 6} 18 {y}Z', c) + _ln(f'M-16 {y + 2}Q0 {y + 14} 16 {y + 2}', 2.6) + _o(_limb([(-44, y + 34), (-64, y + 74), (-36, y + 84)], 17), c, 2.8, False) + _o(_limb([(44, y + 34), (60, y + 80), (54, y + 122)], 17), c, 2.8, False) + _o(_el(54, y + 128, 10), _SK9, 2.6, False) + _at(-28, y + 80, 1, _o(_rc(-9, -18, 17, 32), '#33467e', 2.6) + _o(_el(-10, 4, 9, 8), _SK9, 2.6, False), -14)
def _deer9(face=('big', 'smile'), sign=None):                # the fallow deer of meeting 6
    return (_o('M-13 26L-17 70L17 70L13 26Z', '#c98a52', 2.8) + _o('M-26 60C-38 80 -38 112 -26 124L26 124C38 112 38 80 26 60Z', '#c98a52') + _o('M-12 66C-18 86 -16 112 -10 122L10 122C16 112 18 86 12 66Z', '#f6dfc0', 2.2, False) + _o(_limb([(-18, 120), (-18, 138)], 13), '#a86f40', 2.6, False) + _o(_limb([(18, 120), (18, 138)], 13), '#a86f40', 2.6, False)
            + _ln('M-18 -34C-34 -52 -30 -70 -44 -84M-29 -58L-46 -60M-33 -70L-24 -84M18 -34C34 -52 30 -70 44 -84M29 -58L46 -60M33 -70L24 -84', 5.5, '#7d5433') + _o('M-34 -20C-62 -30 -66 -12 -60 0C-48 4 -40 -4 -34 -10Z', '#c98a52') + _o('M34 -20C62 -30 66 -12 60 0C48 4 40 -4 34 -10Z', '#c98a52')
            + _o('M-36 -14C-38 -46 38 -46 36 -14C36 8 30 22 24 34C18 48 -18 48 -24 34C-30 22 -36 8 -36 -14Z', '#d99a60') + _o(_el(0, 28, 17, 13), '#f6dfc0', 2.4, False) + _dt(0, 21, 5.4) + _at(0, -10, .95, _ey(face[0])) + _at(0, 9, .7, _mo(face[1])) + _cr(_el(-26, 12, 7, 5), _BL9, 4, .7, 2.2) + _cr(_el(26, 12, 7, 5), _BL9, 4, .7, 2.2)
            + ''.join(_dt(x, y, 2.6, '#fff3dc') for x, y in ((-12, -34), (0, -38), (12, -34), (-28, 82), (-30, 98), (28, 82), (30, 98))))
def _kb9(x, y, k=1, r=0): return _at(x, y, k, _o('M-42 6C-46 -6 -34 -12 -24 -12Q4 -20 34 -10Q46 -6 42 6Q38 12 28 8Q2 -2 -24 6Q-38 14 -42 6Z', '#b0452f', 2.8) + ''.join(_dt(a, b, 1.8, '#f7cdb0') for a, b in ((-30, -1), (-18, -5), (-4, -6), (10, -5), (24, -1), (34, 0))), r)
def _coin9(x, y, r=18, face='smile', eyes='dot', k=None): return _o(_el(x, y, r), '#ffd36b', 2.8) + _at(x, y - r * .1, r / 46, _ey(eyes) + _mo(face)) if face else _o(_el(x, y, r), '#ffd36b', 2.8) + _ln(_el(x, y, r * .62), 1.8, '#b98a1e')
def _robot9(): return _ln('M0 -44L0 -62', 3) + _o(_el(0, -67, 6), '#ff7d62', 2.6) + _o('M-42 -36Q-44 -44 -34 -44L34 -44Q44 -44 42 -36L42 34Q44 42 34 42L-34 42Q-44 42 -42 34Z', '#4fae74') + _hw(0, -18, 'f', 18, '#ffffff') + _ln('M9 -30L19 -18M19 -30L9 -18', 2.4, '#ffffff') + _at(0, 2, .9, _ey('dot') + _mo('smile')) + _ch() + _o('M-24 46L24 46L28 96L-28 96Z', '#8bd0a4') + _arms('out', '#8bd0a4') + _o(_limb([(-14, 96), (-14, 132)], 12), '#4fae74', 2.6, False) + _o(_limb([(14, 96), (14, 132)], 12), '#4fae74', 2.6, False)
def _barrel9(face=('dot', 'smile')): return _o('M-36 -56Q-46 0 -36 56L36 56Q46 0 36 -56Z', '#b97a45') + _o(_el(0, -56, 36, 9), '#d79a62', 2.8) + _ln('M-41 -28Q0 -18 41 -28M-41 32Q0 42 41 32', 4.5, '#6b4526') + _at(0, 0, .95, _ey(face[0]) + _mo(face[1]))
def _pig9(face=('dot', 'smile')): return _o(_limb([(-24, 26), (-24, 46)], 14), '#f59bb0', 2.6, False) + _o(_limb([(24, 26), (24, 46)], 14), '#f59bb0', 2.6, False) + _o('M-56 0C-56 -44 40 -48 50 -8C54 24 22 38 -8 36C-38 36 -56 24 -56 0Z', '#ffb3c4') + _o('M22 -34L42 -48L44 -24Z', '#f59bb0', 2.6) + _o(_el(50, 4, 11, 13), '#f59bb0', 2.8) + _dt(47, 4, 2) + _dt(54, 4, 2) + _dt(30, -10, 4.4) + _ln('M-18 -36L4 -38', 5) + _ln('M-56 -6Q-72 -10 -66 -22Q-58 -26 -62 -14', 2.8) + _ln('M34 18Q28 24 20 20', 2.6)
def _sofa9(face=('dot', 'flat')): return _o('M-62 -8C-62 -44 62 -44 62 -8L62 22L-62 22Z', '#58c9b9') + _o('M-82 2Q-84 -14 -68 -12Q-56 -10 -58 6L-58 38L-80 38Z', '#3fae9e') + _o('M82 2Q84 -14 68 -12Q56 -10 58 6L58 38L80 38Z', '#3fae9e') + _o('M-58 14L58 14L58 38L-58 38Z', '#7fdccd') + _ln('M-68 38L-70 50M68 38L70 50', 5) + _at(0, -14, .8, _ey(face[0]) + _mo(face[1]))
def _paper9(w=54, h=70, lines=3, c='#fffdf4'): return _o(f'M{-w / 2} {-h / 2}L{w / 2} {-h / 2}L{w / 2} {h / 2}L{-w / 2} {h / 2}Z', c, 2.6, False) + ''.join(_ln(f'M{-w / 2 + 9} {-h / 2 + 15 + i * 13}L{w / 2 - 9 - (i == lines - 1) * 14} {-h / 2 + 15 + i * 13}', 2.2, '#9fb0d6') for i in range(lines))
def _mic9(): return _ln('M0 30L0 86M-24 88L24 88', 6) + _o(_el(0, 0, 23, 34), '#8ea6dc') + _ln('M-20 -12L20 -12M-22 2L22 2M-9 -30L-9 12M9 -30L9 12', 2, '#4b5f94') + _o('M-25 14L25 14L22 26L-22 26Z', '#ffd36b', 2.6)
def _purse9(): return _o('M-26 -6C-40 10 -36 32 0 32C36 32 40 10 26 -6Z', '#e4556a') + _ln('M-26 -6Q0 -14 26 -6', 4) + _o(_el(-5, -13, 5), '#ffd36b', 2.2) + _o(_el(5, -13, 5), '#ffd36b', 2.2)
def _cup9(steam=True): return _o('M-22 -22L22 -22L18 26Q0 32 -18 26Z', '#ffffff', 2.8, False) + _ln('M21 -12Q38 -12 36 2Q32 14 19 14', 3.4) + _at(0, -4, .5, _ey('dot') + _mo('smile')) + (_ln('M-8 -30Q-14 -38 -7 -45M8 -30Q2 -38 9 -45', 2.4, '#9aa5c0') if steam else '')
def _plant(x, y): return _at(x, y, 1, _o('M-16 0L16 0L11 26L-11 26Z', '#e08a5f', 2.6) + _ln('M0 0Q-2 -24 -20 -32M0 0Q4 -30 20 -38M0 0L0 -44', 3.4, '#4fae74'))
def _heart(x, y, k=1, r=0): return _at(x, y, k, _o('M0 6C-14 -10 -24 8 0 24C24 8 14 -10 0 6Z', '#f0708a', 2.6), r)
def _web(x, y, k=1): return _at(x, y, k, _ln('M0 0L46 6M0 0L34 34M0 0L6 46M14 2Q14 14 2 14M28 4Q26 26 4 28', 1.8, '#9a93a6'))
def _svg9(w, h, inner, pk=1.1, paper=True): return f'<svg class="cmk" viewBox="0 0 {w} {h}" direction="ltr" data-pk="{pk}" aria-hidden="true">{inner}</svg>'

# ================================================================= the comics
def C_HOOK():                                               # the cover: a treasure chest named equity
    chest = _o('M196 306L212 236Q340 196 468 236L484 306Z', '#d79a62') + _o('M190 306L490 306L478 470L202 470Z', '#b97a45') + _ln('M196 362Q340 370 484 362', 3, '#6b4526') + _o(_rc(318, 346, 44, 38), '#ffd36b', 2.8) + _dt(340, 362, 4)
    return _svg9(600, 560, _ck(
        _at(262, 210, .8, _mic9(), -14), _at(400, 196, .92, _sofa9(), 9), _at(330, 176, .86, _paper9(), 6) + _at(486, 262, .7, _paper9(), 24),
        chest + _hw(340, 440, 'הון עצמי 190,000', 23, '#fff7e0', w=3.3),
        _at(96, 300, 1.12, _c('kiss', ('big', 'o'), 'right')), _bb(150, 112, ['חיפשתי מזומן.', 'מצאתי ספה'], 104, 232, 23),
        _at(540, 330, .98, _c('yoel', ('dot', 'open'), 'left'), 0), _kb9(462, 366, .62, -20), _bb(462, 74, ['אפשר את ההון', 'בשטרות של 200?'], 524, 262, 20, lh=1.95),
        _at(396, 514, 1.2, _purse9()) + _hw(282, 532, '58,000', 33, '#c23a52')), 1.3)
def _fr(x, y, w, h, c): return _fi(_rc(x, y, w, h), c, False, .75) + _cr(_rc(x, y, w, h), _dk(c, .9), 15, .3, 4) + _ln(_rc(x, y, w, h), 2.6)
def K_EQ():                                                 # board of question 2: three panels, one a click
    p1 = _fr(596, 14, 270, 552, '#dcd3ff') + _ck(_at(736, 338, 1.35, _c('yoel', ('dot', 'grin'), 'up')), _kb9(666, 372, .7, -30), _bb(730, 116, ['יש לנו 190,000', 'הון עצמי.', 'קניתי אולפן!'], 738, 254, 23))
    p2 = _fr(304, 14, 278, 552, '#cdeee8') + _ck(_at(450, 372, 1.22, _c('kiss', ('dot', 'wavy'), 'out')), _at(350, 268, .62, _mic9(), -8), _at(532, 276, .46, _sofa9()), _at(346, 372, .7, _paper9()), _at(552, 390, .66, _purse9()), _bb(443, 104, ['הוא כבר הפך לציוד,', 'לחוב של לקוחות', 'ולארגז של ספלים'], 450, 306, 19))
    p3 = _fr(12, 14, 278, 552, '#fde5b8') + _ck(_at(222, 380, 1.1, _c('yoel', ('dot', 'wavy'), 'left')), _at(82, 380, 1.1, _c('invest', ('dot', 'flat'), 'hip')), _at(152, 418, .72, _cup9(False)) + _at(152, 466, .72, _cup9(False)), _bb(184, 88, ['אפשר לשלם', 'בספלים?'], 222, 316, 21), _bb(102, 206, ['לא. גם לא', 'בחולצות'], 82, 322, 20))
    return [p1, p2, p3]
def K_GROW():                                               # question 3: the race of the income statement
    sky = _fi(_rc(14, 14, 852, 552), '#eaf3ff', False) + _fi('M14 392L866 392L866 566L14 566Z', '#f7c9a4', False) + _cr('M14 392L866 392L866 566L14 566Z', '#dd9a6c', 16, .35, 4) + _ln('M14 392L866 392M14 448L866 448M14 506L866 506', 2.6, '#ffffff') + _ln('M820 392L820 566', 6, '#ffffff') + _ck(_o(_rc(690, 302, 116, 90), '#d79a62') + _hw(748, 358, 'זינוק', 24, '#5a3a22'))
    a = sky + _ck(_at(404, 344, 1.0, _coin9(0, 0, 44, 'grin', 'joy') + _ln('M-40 -16Q0 -30 40 -16', 7, '#e4556a') + _ln('M-14 44L-34 74L-50 66M14 44L24 72L10 86', 5) + _ln('M-42 6L-66 22M42 6L64 -12', 5)), _hw(392, 494, 'מכירות +25%', 22, '#17713c'), _ln('M472 330L520 330M476 352L536 352M472 374L514 374', 2.6, '#9fb0d6'),
                  _at(748, 164, 1.0, _c('smile', None, 'right')) + _at(812, 210, .4, _mic9(), 24), _bb(520, 78, ['המכירות רצות מהר!'], 686, 144, 23))
    b = _ck(_at(142, 356, 1.0, _barrel9(('joy', 'grin')) + _ln('M-14 58L-36 88L-54 80M14 58L26 88L10 102', 5) + _ln('M-42 4L-66 -10M42 4L62 24', 5)), _hw(142, 494, 'עלות +43.8%', 22, '#b3470a'), _o(_rc(248, 243, 92, 149), '#d79a62') + _hw(294, 326, 'יציע', 21, '#5a3a22'), _ln('M204 330L236 330M210 354L240 354M204 378L232 378', 2.6, '#9fb0d6'),
            _at(724, 452, .9, _coin9(0, 0, 38, 'flat', 'sleep')) + _hw(662, 428, 'ז ז ז', 18, '#6b5474') + _hw(672, 542, 'רווח 208, כמו אשתקד', 20, '#c23a52'), _at(294, 130, .82, _c('detect', None, 'left')), _bb(126, 74, ['ומי עקף אותן?'], 256, 118, 21))
    return [a, b]
def K_WIN():                                                # question 3: the shop window and the back room
    a = _fr(446, 14, 420, 552, '#dff0ff') + _ck(_o('M470 96L842 96L856 150L456 150Z', '#ff8f74') + ''.join(_fi(f'M{496 + i * 76} 98L{532 + i * 76} 98L{534 + i * 80} 148L{494 + i * 80} 148Z', '#fff8ec', False) for i in range(5)), _o(_rc(482, 156, 348, 262), '#fff6d6', 3.2, False), _at(740, 262, 1.02, _c('peace')), _at(588, 262, 1, _o('M-78 -58L78 -58L78 52L-78 52Z', '#ffffff', 3, False) + _hw(0, -18, 'יחס שוטף', 21) + _hw(0, 34, '1.54', 34, '#17713c')),
                                                         _at(520, 460, .72, _c('invest', ('joy', 'open'), 'up')), _bb(716, 486, ['איזה חלון', 'יפה!'], 574, 484, 20))
    b = _fr(14, 14, 416, 552, '#e6dfee') + _ck(_at(116, 246, .92, _c('yoel', ('lid', 'flat'), 'down')) + _kb9(146, 282, .55, -14) + _o('M60 330L300 330L300 376L60 376Z', '#8d93a8') + _o('M44 376L316 376L316 432L44 432Z', '#ffffff', 3, False) + _web(52, 382, .9) + _hw(214, 418, 'קופה: 0', 24, '#c23a52'), _at(352, 268, 1.06, _deer9(('big', 'o'))), _bb(262, 82, ['ומה יש', 'מאחורי החלון?'], 340, 158, 22), _hw(222, 500, 'שילמנו הכול לספקים.', 21) + _hw(222, 538, 'נשאר קבנוס', 21))
    return [a, b]
def K_OLD():                                                # question 4: the old invoice
    inv = _o('M-72 -104L72 -104L72 96L-72 96Z', '#fffaf0', 3.2, False) + _hw(0, -66, 'חשבונית', 23) + _hw(0, -34, 'בת 130 יום', 18, '#c23a52') + _at(0, 0, 1.1, _ey('lid') + _ln('M-30 -8Q-18 -16 -8 -8M8 -8Q18 -16 30 -8', 5, '#cfcad6')) + _o('M-34 26Q-18 16 0 24Q18 16 34 26C36 66 14 92 0 104C-14 92 -36 66 -34 26Z', '#ffffff', 2.8) + _ln('M-10 34Q0 40 10 34', 3) + _ln('M-12 48Q-8 70 -2 86M12 48Q8 70 4 84', 1.8, '#b9b3c4') + _ln('M72 10L104 34L104 132M104 34Q120 26 116 12', 6, '#8a5a2b') + _ln('M-28 96L-28 126M28 96L28 126', 5) + _o(_el(-36, 130, 18, 8), '#e08a5f', 2.6) + _o(_el(22, 130, 18, 8), '#e08a5f', 2.6)
    a = _fr(330, 14, 536, 552, '#fdeccb') + _ck(_at(748, 398, 1.18, _tall9(326)), _at(470, 388, 1.12, inv), _web(334, 20, 1.3), _bb(566, 84, ['שלום, אפשר לדבר', 'עם התשלום?'], 700, 176, 22), _bb(452, 206, ['בזמני זה היה', 'שוטף ועוד נצח'], 462, 268, 20))
    b = _fr(14, 14, 300, 552, '#d9efe2') + _ck(_at(160, 344, 1.2, _deer9(('big', 'wavy'))), _bb(164, 112, ['1.30 על הנייר,', '0.96 במציאות.', 'זה יחס חמור'], 162, 226, 22), _hw(164, 548, 'יחמור, יועץ ליחסים', 17, '#5a6b5f'))
    return [a, b]
def K_JAM():                                                # question 5: the money is stuck in a traffic jam
    car = lambda x, y, c, f=('dot', 'flat'), k=1: _at(x, y, k, _coin9(0, -28, 24, f[1], f[0]) + _o('M-54 -6Q-52 -14 -40 -14L38 -14Q52 -12 54 2L54 18L-54 18Z', c) + _o(_el(-30, 20, 12), '#5a5566', 2.8, False) + _o(_el(30, 20, 12), '#5a5566', 2.8, False))
    road = _fi(_rc(14, 14, 852, 552), '#eaf6ff', False) + _fi('M14 300L866 300L866 460L14 460Z', '#a9a6b5', False) + _cr('M14 300L866 300L866 460L14 460Z', '#8a8698', 18, .3, 4) + _ln('M14 300L866 300M14 460L866 460', 3) + _ln('M40 380L100 380M160 380L220 380M280 380L340 380M400 380L460 380M520 380L580 380M640 380L700 380M760 380L820 380', 4, '#ffffff')
    a = road + _ck(_o(_rc(744, 176, 108, 122), '#f0b39a') + _o('M734 176L798 128L862 176Z', '#e4556a') + _hw(798, 224, 'בית', 19) + _hw(798, 252, 'הדפוס', 19), car(762, 420, '#7fb2ff'), car(552, 338, '#ffb35c', ('lid', 'flat')), car(414, 334, '#8bd0a4', ('sleep', 'flat')), car(620, 430, '#f58fb4', ('lid', 'sad')), car(482, 432, '#b79df0'), _hw(520, 510, '90 ימים במחסן, ועוד 80 אצל הלקוח, פחות 60 של הספק', 19, '#6b5474'), _bb(470, 208, ['אני בדרך לקופה.', 'עוד 110 ימים'], 418, 280, 21))
    b = _ck(_at(90, 356, 1.05, _pig9(('dot', 'sad')), 0, True) + _hw(92, 440, 'הקופה', 23, '#33293c'), _at(248, 196, .96, _c('hila', ('dot', 'open'), 'left')) + _o('M206 146Q248 122 290 146L286 162L210 162Z', '#33467e'), _bb(140, 66, ['אפשר גם לפתוח', 'את הפקק'], 214, 140, 21), _at(676, 186, .8, _c('banker', ('dot', 'flat'), 'down')), _bb(500, 72, ['רוצים הלוואה', 'של 150?'], 632, 146, 21))
    return [a, b]
def K_KAB():                                                # question 5: the credit committee
    a = _fr(14, 14, 852, 552, '#e3ebff') + _ck(_at(620, 220, 1.12, _c('prof', ('dot', 'flat'), 'front', False)) + _at(480, 212, 1.16, _c('banker', ('dot', 'flat'), 'front', False)) + _at(338, 220, 1.12, _c('smile', ('dot', 'smile'), 'front', False)), _o('M250 326L716 326L734 366L232 366Z', '#d79a62') + _o('M252 366L714 366L714 520L252 520Z', '#b97a45') + _hw(482, 454, 'ועדת האשראי', 30, '#fff7e0', w=4), _at(790, 372, 1.14, _c('yoel', ('big', 'smile'), 'left')), _kb9(700, 318, 1.05, -14), _bb(716, 92, ['יש לי ביטחונות'], 782, 292, 23), _bb(486, 84, ['זה קבנוס'], 484, 148, 23))
    b = _ck(_bb(232, 98, ['ואם פשוט נגבה', 'מהלקוחות? זה 100', 'בלי ריבית'], 316, 168, 21), _at(122, 378, 1.02, _pig9(('dot', 'smile'))) + _coin9(116, 294, 17, None) + _coin9(150, 268, 14, None) + _coin9(92, 262, 13, None))
    return [a, b]

# ---- a small drawing for every opener
def _op(k):
    W = lambda c, *L: _svg9(400, 400, _fi('M14 26Q200 4 386 22Q398 200 384 380Q200 398 16 382Q4 200 14 26Z', c, False) + _cr('M14 26Q200 4 386 22Q398 200 384 380Q200 398 16 382Q4 200 14 26Z', _dk(c, .9), 17, .28, 5) + _ck(*L), 1.1)
    if k == 1: return W('#ffe9b0', _o('M26 44L212 44L212 194L26 194Z', '#5f9c84', 3.4) + _hw(119, 84, 'שאלות 1 עד 3' if LESSON == 10 else 'שאלה 1', 19 if LESSON == 10 else 24, '#ffffff') + _ln('M88 118L108 134L150 96', 6, '#ffe08a') + _hw(119, 176, 'עכשיו: 4 ו-5' if LESSON == 10 else 'עכשיו: 2 ו-3', 17.5, '#ffe08a'), _at(292, 226, 1.08, _c('shay', ('dot', 'x0'), 'left')) + _at(204, 272, .94, _o('M-8 -76L10 -76L10 48L1 72L-8 48Z', '#f7c545') + _o('M-8 48L10 48L1 72Z', '#fbdcc4', 2.4, False) + _o('M-8 -76L10 -76L10 -92L-8 -92Z', '#f58fa3', 2.6), 16), _bb(300, 78, ['העיפרון אצלי,', 'הגיליון אצלכם'], 300, 164, 17.5), _at(66, 298, .56, _c('peace')) , _at(128, 304, .5, _robot9()))
    if k == 2: return W('#dcd3ff', _at(196, 234, 1, _o('M-120 90Q-96 -20 0 -34Q96 -20 120 90Z', '#f6efe0') + _at(-52, 34, .7, _paper9(), -18) + _at(38, 20, .76, _paper9(), 14) + _at(74, 60, .6, _paper9(), 40) + _at(-10, 58, .7, _paper9(), 4)), _at(200, 128, 1.02, _c('kiss', ('big', 'wavy'), 'up', False)), _at(334, 240, .74, _mic9(), 10), _at(78, 92, .8, _paper9(), -24) + _at(326, 84, .8, _paper9(), 22), _hw(200, 368, '19 יתרות, אפס סדר', 22))
    if k == 3: return W('#ffd9cb', _o('M196 64L372 64L372 196L196 196Z', '#ffffff', 3.2, False) + _ln('M212 172L252 142L290 152L352 86', 6, '#17713c') + _ln('M334 86L354 84L352 106', 6, '#17713c') + _hw(272, 104, '+25%', 22, '#17713c'), _at(116, 208, 1.12, _c('smile', ('joy', 'grin'), 'right')), _at(292, 292, 1.05, _purse9()) + _ln('M262 256Q256 246 264 238M318 252Q326 242 318 234', 2.4, '#9a93a6'), _hw(292, 366, 'ובקופה 40', 22, '#c23a52'))
    if k == 4: return W('#ffe9b5', _at(276, 230, 1.0, _tall9(322)), _at(98, 262, 1.0, _paper9(74, 96, 4)) + _at(70, 304, .8, _paper9(), -16) + _at(150, 312, .8, _paper9(), 14), _bb(116, 106, ['הלו? חייבים', 'לנו 420'], 236, 118, 22), _hw(120, 376, 'תשע חשבוניות', 21))
    if k == 5: return W('#cfe1fb', _o('M46 136L200 60L354 136Z', '#7f9bdc') + _o(_rc(62, 136, 276, 18), '#dfe8fb', 2.8) + ''.join(_o(_rc(x, 156, 26, 128), '#ffffff', 2.8, False) for x in (74, 134, 240, 300)) + _hw(200, 118, 'בנק', 26, '#ffffff', w=3.4) + _o(_rc(50, 284, 300, 18), '#dfe8fb', 2.8), _at(202, 236, .98, _c('banker', None, 'hip')), _at(80, 288, .72, _c('yoel', ('big', 'smile'), 'right')), _kb9(134, 322, .7, -10), _at(326, 290, .7, _c('hila')))
    return W('#e3ebff', _at(268, 190, 1.12, _c('prof', None, 'front', False)), _at(118, 196, 1.08, _c('yoel', ('dot', 'wavy'), 'front', False)), _o('M20 304L384 296L384 384L18 384Z', '#d79a62'), _at(268, 330, 1.0, _paper9(120, 60, 3)) + _ln('M282 336L322 280', 7, '#f0b429') + _ln('M282 336L286 326', 5), _at(112, 336, 1.0, _paper9(110, 58, 2)) + _kb9(140, 310, .8, -46), _bb(196, 66, ['לא כותבים בקבנוס'], 252, 136, 21))
def C_END():                                                # the last slide: everybody who ever appeared in the course, one after the other
    W, g = 1180, 330
    L = [_fi('M8 300Q590 286 1172 300L1172 326L8 326Z', '#bfe3c8', False) + _ln('M8 300Q590 288 1172 300', 3, '#5f9c84')]
    row = [(1128, 1.0, _deer9(), 0), (1052, .86, _c('barista', None, 'right'), 0), (1000, .55, _cup9(), 200), (936, .92, _c('kiss', None, 'up'), 0), (850, .8, _c('tax', ('dot', 'flat'), 'down'), 0), (768, .94, _c('smile', None, 'up'), 0), (700, .78, _robot9(), 0), (608, .98, _c('peace'), 0), (524, .9, _c('yoel', ('dot', 'smile'), 'right'), 0), (440, .92, _c('hila', None, 'up'), 0), (360, .8, _c('detect', None, 'up'), 0), (282, .86, _c('prof', ('joy', 'smile'), 'up'), 0), (200, .8, _c('banker', ('joy', 'smile'), 'up'), 0), (62, 1.0, _tall9(330), 0)]
    for x, k, a, y in row: L.append(_at(x, y or 300 - 140 * k, k, a))
    L += [_kb9(584, 226, .5, -20), _at(134, 262, .72, _pig9()), _coin9(168, 206, 15), _at(1002, 262, .0001, '') if 0 else _coin9(1000, 274, 22, 'grin', 'joy')]
    return _svg9(W, g, _ck(*L), 1.1).replace(f'viewBox="0 0 {W} {g}"', f'viewBox="-22 -8 {W + 44} {g + 12}"', 1)
def K_STAND():                                              # question 4: a stand up set about an old debt. An original text of the course, and marked so
    cur = _fi(_rc(14, 14, 852, 552), '#c9485b', False) + ''.join(_ln(f'M{40 + i * 62} 16Q{52 + i * 62} 240 {38 + i * 62} 470', 5, '#a3324a') for i in range(14)) + _fi('M14 452Q440 424 866 452L866 566L14 566Z', '#d79a62', False) + _cr('M14 452Q440 424 866 452L866 566L14 566Z', '#a86f40', 17, .35, 4) + _ln('M14 452Q440 424 866 452', 3.2) + _fi('M560 14L780 14L872 500L440 500Z', '#fff3c4', False, .34)
    a = cur + _ck(_at(652, 290, 1.42, _c('standup', ('dot', 'grin'), 'chin')), _at(690, 344, .62, _ln('M0 24L6 70', 9) + _o(_el(0, 4, 19, 22), '#9aa3b8') + _ln('M-16 -2L16 -2M-15 10L15 10', 2), -24), _bb(300, 74, ['חבר חייב לי 50 שקל', 'על פלאפל'], 584, 206, 25), _hw(660, 530, 'קריקטורה. הטקסט נכתב לקורס', 15, '#4b2f22') + _hw(660, 554, 'ואינו ציטוט של שחר חסון', 15, '#4b2f22'))
    b = _ck(_bb(236, 194, ['אמר לי: שוטף', 'ועוד 90'], 578, 214, 25))
    c = _ck(_bb(262, 326, ['עברו 130 יום. לפי הטבלה', 'יחזרו לי 30%. זה הטחינה'], 580, 306, 22), _at(116, 476, .62, _c('invest', ('joy', 'grin'), 'up', False)) + _at(212, 484, .62, _c('hila', ('joy', 'grin'), 'up', False)) + _at(312, 482, .6, _c('smile', None, 'up', False)) + _at(406, 480, .56, _deer9(('big', 'smile'))))
    return [a, b, c]

# ---- the small pauses of meeting 8, with new lines of the same people in the new hand (a sorting board that is complete, a written answer, the last check)
def _strip9(cls, w, h, who, lines, tx, s=15.5, bg='#fff6dc', bx=None, fr=True):
    x0 = 112; ww = w - x0 - 9
    while max(_tw(l, s) for l in lines) + s * 1.9 > ww: s -= .2
    bx = w - 9 - (max(_tw(l, s) for l in lines) + s * 1.9) / 2
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" direction="ltr" aria-hidden="true">' + (_fi(f'M4 4L{w - 4} 4L{w - 4} {h - 4}L4 {h - 4}Z', bg, False) + _ln(f'M4 4L{w - 4} 4L{w - 4} {h - 4}L4 {h - 4}Z', 2.2) if fr else '') + f'<svg x="4" y="4" width="{w - 8}" height="{h - 8}" viewBox="0 0 {w - 8} {h - 8}">{who}</svg>' + _bb(bx, h / 2, lines, tx, h / 2 + 4, s) + '</svg>'
def _pause8(i):
    F, L = {'f2': (_at(50, 48, .78, _c('kiss', ('dot', 'wavy'), 'down', False)), ['שילמו לי 8,000 מראש.', 'עכשיו אני חייבת פרקים']), 'f3': (_at(50, 50, .78, _c('yoel', ('lid', 'flat'), 'down', False)), ['0.07 אינו סוכן חשאי.', 'הוא יחס המזומן']), 'f4': (_at(50, 124, .5, _tall9(280)), ['מעל 90 יום זה לא חוב.', 'זו מערכת יחסים']), 'f5b': (_at(50, 50, .74, _c('peace', None, 'up', False)), ['404 מקורות, 404 שימושים.', 'והדף דווקא נמצא'])}[i]
    return _strip9('jp8', 352, 92, F, L, 92, 15.5)
def _peek8(q):
    F, L = {2: (_at(52, 56, .8, _c('kiss', ('big', 'o'), 'down', False)), ['חיפשתי את ההון העצמי', 'בקופה. הוא הפך לציוד']), 3: (_at(52, 56, .8, _c('smile', None, 'hip', False)), ['25% יותר מכירות,', '0% יותר רווח. מוכר?']), 4: (_at(52, 140, .52, _tall9(290)), ['1.30 על הנייר? על הנייר', 'גם לי יש ראש']), 5: (_at(52, 56, .8, _c('yoel', ('big', 'smile'), 'down', False)), ['ואם אצרף לבקשה', 'קבנוס כביטחון?'])}[q]
    return _strip9('jk8', 330, 112, F, L, 96, 14.8, '#fffdf4', fr=False)
def _window8():
    return '<svg class="hw8" viewBox="0 0 158 250" direction="ltr" aria-hidden="true">' + _bb(79, 36, ['חלון הראווה מסודר.', 'מאחוריו קופה ריקה'], 60, 92, 11.6) + _at(79, 150, .84, _o('M-84 -44L84 -44L90 -20L-90 -20Z', '#ff8f74', 3) + _o('M-80 -20L80 -20L80 54L-80 54Z', '#fff6d6', 3) + _at(-34, 14, .62, _paper9(84, 64, 0) + _hw(0, 10, '1.54', 30, '#17713c')) + _at(38, 12, .42, _c('peace'))) + _at(79, 226, .8, _o('M-46 -14L46 -14L46 12L-46 12Z', '#ffffff', 3, False) + _hw(0, 8, 'קופה: 0', 15, '#c23a52')) + '</svg>'
def _wave():
    return '<svg class="cmk" viewBox="0 0 520 300" direction="ltr" data-pk=".9" aria-hidden="true">' + _ck(*[_at(x, y, k, a) for x, y, k, a in ((468, 158, .7, _deer9()), (392, 146, .78, _c('smile', None, 'up')), (308, 142, .8, _c('kiss', None, 'up')), (222, 142, .82, _c('peace')), (138, 146, .78, _c('hila', None, 'up')), (54, 146, .78, _c('yoel', ('dot', 'smile'), 'up')))], _fi('M10 252L510 246L510 292L10 294Z', '#ffd36b', False) + _ln('M10 252L510 246L510 292L10 294Z', 2.8) + _hw(260, 280, 'הוועדה מאשרת: מותר גם לחזור על הכול', 19)) + '</svg>'
def K_FOUND():                                              # question 5: the detective has the missing balance
    return [_ck(_at(806, 482, .56, _c('detect', ('joy', 'grin'), 'left')), _bb(778, 424, ['מצאתי!'], 796, 450, 19))]
def _way9(q):
    """The way of the evening on an opener: four stations, a tick on what is behind us, and the partner with the kabanos at the station of now."""
    C, X = {2: '#C9B8FF', 3: '#FFB199', 4: '#FFD270', 5: '#A9CCFF'}, {2: 540, 3: 384, 4: 228, 5: 72}
    s = _ln('M590 116Q560 100 540 108Q462 132 384 108Q306 86 228 108Q150 130 72 108Q44 100 14 112', 3.4, '#7f93c9')
    for k, x in X.items(): s += _o(_el(x, 108, 19 if k == q else 16), C[k] if k <= q else '#33467e', 3, False, '#0f1b3d' if k <= q else '#7f93c9') + (_ln(f'M{x - 8} 108L{x - 2} 115L{x + 9} 101', 4.4, '#0f1b3d') if k < q else _hw(x + 4, 116, str(k), 20, '#0f1b3d' if k == q else '#c8d4f2', w=2.6))
    return '<svg class="way9" viewBox="0 0 600 136" direction="ltr" aria-hidden="true">' + s + _at(X[q], 31, .42, _c('yoel', ('joy', 'grin') if q == 5 else ('dot', 'smile'), 'right')) + _kb9(X[q] + 34, 44, .36, -24) + '</svg>'

# ================================================================= meeting 10 (7.1.2027): the invoices are in the waiting room. Original drawings, like all the rest
def _inv9(days, face, old=0, c='#fffaf0', legs=True):        # an invoice with its age; an old one has eyebrows, a beard and a stick
    s = _o('M-62 -96L62 -96L62 84L-62 84Z', c, 3, False) + _hw(0, -62, 'חשבונית', 21) + _hw(0, -32, f'בת {days} יום', 17, '#c23a52' if old else '#17713c' if days < 31 else '#b3470a') + _at(0, 2, 1, _ey(face[0]) + _mo(face[1])) + (_ch() if not old else '')
    if old: s += _ln('M-28 -7Q-17 -15 -8 -8M8 -8Q17 -15 28 -7', 4.6, '#cfcad6') + _o('M-32 27Q-17 17 0 25Q17 17 32 27C34 62 13 84 0 95C-13 84 -34 62 -32 27Z', '#ffffff', 2.6) + _ln('M-9 35Q0 41 9 35', 2.8) + _ln('M-11 48Q-7 66 -2 80M11 48Q7 66 3 78', 1.7, '#b9b3c4') + _ln('M-62 16L-92 40L-92 126M-92 40Q-106 32 -102 20', 5.4, '#8a5a2b')
    return s + (_ln('M-24 84L-24 118M24 84L24 118', 4.6) + _o(_el(-31, 122, 16, 7), '#e08a5f', 2.4) + _o(_el(19, 122, 16, 7), '#e08a5f', 2.4) if legs else '')
def C_HOOK10():                                             # the cover: the queue to the cash box
    bench = _o('M40 458L428 458L428 478L40 478Z', '#b97a45', 2.8) + _ln('M70 478L64 528M398 478L404 528', 6, '#6b4526')
    return _svg9(600, 560, _ck(
        _o(_rc(168, 14, 190, 54), '#1f6b62', 3, False) + _hw(263, 51, 'תור לקופה', 27, '#ffffff', w=3.4), _web(2, 2, 1.25),
        bench,
        _at(350, 350, .94, _inv9(20, ('joy', 'grin')) + _ln('M62 -6L88 -34M-62 -6L-86 -30', 5)) + _ln('M282 234L274 220M418 234L428 220M350 226L350 212', 3, '#e8960c'),
        _at(228, 356, .84, _inv9(75, ('sleep', 'flat'))) + _hw(226, 258, 'נים ולא נים', 15.5, '#8a8698'),
        _at(108, 350, .94, _inv9(130, ('lid', 'flat'), 1)),
        _at(516, 372, 1, _tall9(520)),
        _bb(404, 130, ['אני כבר בדרך', 'לקופה!'], 356, 246, 20), _bb(118, 158, ['גם אני אמרתי ככה.', 'לפני 130 יום'], 104, 250, 18.5)), 1.3)
def C_NEXT9():                                              # the end of meeting 9: to be continued
    W, g = 1180, 292
    days = [15, 20, 28, 40, 50, 55, 75, 100, 130]
    L = [_fi('M8 268Q590 256 1172 268L1172 290L8 290Z', '#f3dcae', False) + _ln('M8 268Q590 257 1172 268', 3, '#a86f40')]
    for i, d in enumerate(days):
        x = 300 + i * 84
        f = ('joy', 'grin') if d < 31 else ('dot', 'smile') if d < 51 else ('dot', 'flat') if d < 61 else ('lid', 'flat')
        o = d >= 100
        L.append(_at(x, 196, .6, _o('M-52 -84L52 -84L52 84L-52 84Z', '#fffaf0' if d < 91 else '#f4ead6', 3.4, False) + _hw(0, -36, str(d), 33, '#17713c' if d < 31 else '#7d5a00' if d < 61 else '#b3470a' if d < 91 else '#c23a52', w=4) + _at(0, 8, 1.05, _ey(f[0]) + _mo(f[1]))
                     + (_o('M-32 33Q-17 23 0 31Q17 23 32 33C34 62 13 78 0 86C-13 78 -34 62 -32 33Z', '#ffffff', 2.8) if o else '') + _ln('M-22 84L-22 112M22 84L22 112', 5.4) + _o(_el(-29, 116, 15, 7), '#e08a5f', 2.8) + _o(_el(17, 116, 15, 7), '#e08a5f', 2.8)))
    L += [_at(108, 206, 1.5, _purse9()) + _hw(108, 240, '36', 28, '#ffffff', w=3.8), _bb(128, 82, ['בקופה יש 36.', 'מי ראשון?'], 112, 160, 20), _at(1106, 130, .98, _tall9(290)), _bb(890, 58, ['אל תאבדו את התור.', 'ממשיכים במפגש 10'], 1050, 92, 18.5)]
    return _svg9(W, g, _ck(*L), 1.1)
