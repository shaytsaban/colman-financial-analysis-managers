# Shared by meetings 5 and 6 (split 3.12.2026): Noa's figures for 2026 and 2027, every ratio of Noa, and the ratio helpers.
# ---------------------------------------------------------------- Noa's figures, 2026 and 2027 (meetings 1 and 3)
NV = dict(cash=(81400, 185600), cust=(12000, 20000), inv=(8000, 12000), ppe=(120000, 120000), sup=(9000, 14000), acc=(2500, 3000), loan=(37500, 25000),
          eq=(172400, 295600), sales=(504000, 600000), cogs=(228000, 270000), op=(126000, 164000), fin=(6000, 4000), ni=(92400, 123200))
NV['ca'] = tuple(NV['cash'][y] + NV['cust'][y] + NV['inv'][y] for y in (0, 1))
NV['cl'] = tuple(NV['sup'][y] + NV['acc'][y] for y in (0, 1))
NV['tl'] = tuple(NV['cl'][y] + NV['loan'][y] for y in (0, 1))
NV['ta'] = tuple(NV['ca'][y] + NV['ppe'][y] for y in (0, 1))
assert NV['ca'] == (101400, 217600) and NV['cl'] == (11500, 17000) and NV['tl'] == (49000, 42000) and NV['ta'] == (221400, 337600)
assert all(NV['ta'][y] == NV['tl'][y] + NV['eq'][y] for y in (0, 1))
_r = lambda a, b, y: NV[a][y] / NV[b][y]
RT = {  # every ratio of Noa, (2026, 2027)
    'cr': tuple(_r('ca', 'cl', y) for y in (0, 1)), 'qr': tuple((NV['ca'][y] - NV['inv'][y]) / NV['cl'][y] for y in (0, 1)), 'cashr': tuple(_r('cash', 'cl', y) for y in (0, 1)),
    'da': tuple(_r('tl', 'ta', y) for y in (0, 1)), 'de': tuple(_r('tl', 'eq', y) for y in (0, 1)), 'icov': tuple(_r('op', 'fin', y) for y in (0, 1)),
    'dso': tuple(_r('cust', 'sales', y) * 365 for y in (0, 1)), 'dio': tuple(_r('inv', 'cogs', y) * 365 for y in (0, 1)), 'dpo': tuple(_r('sup', 'cogs', y) * 365 for y in (0, 1)),
    'at': tuple(_r('sales', 'ta', y) for y in (0, 1)), 'nm': tuple(_r('ni', 'sales', y) for y in (0, 1)), 'roa': tuple(_r('ni', 'ta', y) for y in (0, 1)),
    'roe': tuple(_r('ni', 'eq', y) for y in (0, 1)), 'em': tuple(_r('ta', 'eq', y) for y in (0, 1))}
RT['ccc'] = tuple(RT['dso'][y] + RT['dio'][y] - RT['dpo'][y] for y in (0, 1))
f2 = lambda x: f'{x:,.2f}'
f1 = lambda x: f'{x:,.1f}'
pc = lambda x: f'{x * 100:.1f}%'
assert (f2(RT['cr'][1]), f2(RT['qr'][1]), f2(RT['cashr'][1])) == ('12.80', '12.09', '10.92')
assert (pc(RT['da'][1]), f2(RT['de'][1]), f1(RT['icov'][1])) == ('12.4%', '0.14', '41.0')
assert (f1(RT['dso'][1]), f1(RT['dio'][1]), f1(RT['dpo'][1]), f1(RT['ccc'][1])) == ('12.2', '16.2', '18.9', '9.5')
assert (pc(RT['roe'][0]), pc(RT['roe'][1]), f2(RT['at'][0]), f2(RT['at'][1])) == ('53.6%', '41.7%', '2.28', '1.78')
for _y in (0, 1): assert abs(RT['nm'][_y] * RT['at'][_y] * RT['em'][_y] - RT['roe'][_y]) < 1e-12


def RULE(sid, title, defs, fracs, note=None, tag='הגדרה והדגמה'):
    """The definitions of a family, revealed one by one, then each ratio drawn as a fraction with Noa's 2027 numbers."""
    k = len(defs)
    body = f'<div class="row eq{k} top">' + ''.join(DEF(*d, n=i + 1) if len(d) == 3 else DEF(d[0], d[1], d[2], n=i + 1, trm=d[3]) for i, d in enumerate(defs)) + '</div>'
    if MODE == 'deck':
        body += f'<div class="row eq{k} top fr3row">' + ''.join(ST(k + i + 1, FRAC(*f), cls='card') for i, f in enumerate(fracs)) + '</div>'
    if note: body += BAND('note', note, 2 * k + 1)
    S(sid, title, title, body, kick=f'חלק {CUR[0]} · {tag}')


def RSHEET(rows, ratios, widths=(250, 125, 125, 340)):
    """A ratio sheet: Noa's figures in rows 2.., the ratios below them for both years, and how each one is computed in column D."""
    hr = len(rows) + 2

    def extra(d, g, f, st, sol, steps):
        d[f'A{hr}'] = 'יחס'; d[f'B{hr}'] = 'שנת 2026'; d[f'C{hr}'] = 'שנת 2027'; d[f'D{hr}'] = 'איך מחשבים'
        for c in 'ABCD': st[f'{c}{hr}'] = {'fill': '#fff0c2', 'b': True, 'al': 'center' if c in 'BC' else 'right'}
        for i, (n, fx, fm, how) in enumerate(ratios):
            r = hr + 1 + i; d[f'A{r}'] = n; d[f'D{r}'] = how
            cells = {}
            for c in 'BC':
                sol[f'{c}{r}'] = fx.format(c=c); f[f'{c}{r}'] = fm; st[f'{c}{r}'] = {'al': 'center'}; cells[f'{c}{r}'] = sol[f'{c}{r}']
            steps.append(dict(cells=cells, note=f'<b>{n}:</b> {how}: {XL(fx.format(c="B"))} ל-2026, וכך גם ל-2027.', sel=f'B{r}'))
    sp = _bigsheet(['נתון', 'שנת 2026', 'שנת 2027'], rows, [], list(widths), None, lambda i, r: '', extra)
    sp['steps'] = [x for x in sp['steps'] if x['cells']]
    return sp


def FL3(items):
    """The formulas of a tool card as a compact list: the name, then what is on top and what is below."""
    return '<div class="fl3">' + ''.join(f'<div class="fl-r"><b>{TX(n)}</b><span>{TX(t)}</span><i>÷</i><span>{TX(b)}</span></div>' for t, b, n in items) + '</div>'


_nr = lambda *keys: [(lab, NV[k][0], NV[k][1]) for k, lab in keys]
_side = lambda rows, hl=None: _dt(['יחס', '2026', '2027'], rows, hl, 'mdt')
