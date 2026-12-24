# Meeting 8, question 1: a small drawing for each of the fourteen transactions, and one for each ratio (24.12.2026).
# Original vector drawings. The drawing tells the story of the transaction (what came in, what went out) and never the answer.
_N, _CO, _TE, _YE, _PA, _LI = '#1b2d55', '#ff6a4d', '#0f9d90', '#ffd37a', '#fffdf6', '#b9c4dd'
def _ic(x): return f'<svg viewBox="0 0 84 64" dir="ltr" aria-hidden="true"><g fill="none" stroke="{_N}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{x}</g></svg>'
def _co(x, y, r=9): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{_YE}" stroke="#8a5a08" stroke-width="2.2"/><path d="M{x - r * .42:.1f} {y + r * .38:.1f}V{y - r * .38:.1f}h{r * .36:.1f}q{r * .3:.1f} 0 {r * .3:.1f} {r * .34:.1f}v{r * .2:.1f}M{x + r * .42:.1f} {y - r * .38:.1f}V{y + r * .38:.1f}h-{r * .36:.1f}q-{r * .3:.1f} 0 -{r * .3:.1f} -{r * .34:.1f}v-{r * .2:.1f}" stroke="#8a5a08" stroke-width="1.7"/>'
def _ar(x1, y1, x2, y2, c=_CO):
    import math
    a = math.atan2(y2 - y1, x2 - x1); p = [(x2 - 8 * math.cos(a + d), y2 - 8 * math.sin(a + d)) for d in (.5, -.5)]
    return f'<path d="M{x1} {y1}L{x2} {y2}M{p[0][0]:.1f} {p[0][1]:.1f}L{x2} {y2}L{p[1][0]:.1f} {p[1][1]:.1f}" stroke="{c}" stroke-width="3.4"/>'
def _box(x, y, w=22, h=18, f='#e6b877'): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{f}"/><path d="M{x + w / 2} {y}v{h * .45:.1f}" stroke="#9a6a2c" stroke-width="4"/>'
def _cam(x, y, k=1): return f'<g transform="translate({x} {y}) scale({k})"><path d="M2 8h9l4-6h12l4 6h9v24H2z" fill="#33456f"/><circle cx="21" cy="20" r="8.500" fill="#dbe8ff"/><circle cx="21" cy="20" r="3.600" fill="{_N}"/><circle cx="35" cy="12.500" r="1.600" fill="{_CO}" stroke="none"/></g>'
_bank = f'<path d="M6 24L28 9l22 15z" fill="#dfe7f7"/><path d="M10 26v22M21 26v22M35 26v22M46 26v22" stroke-width="4.600" stroke="#6f82ad"/><path d="M5 51h46" stroke-width="4"/>'
TXI = [_ic(x) for x in (
    # 1 shares: a certificate with a seal, and money beside it
    f'<rect x="6" y="9" width="46" height="40" rx="4" fill="{_PA}"/><path d="M14 19h30M18 27h22M18 34h12" stroke="{_LI}" stroke-width="3"/><circle cx="42" cy="42" r="8" fill="{_CO}"/><path d="M38 49l-2 9 6-4 6 4-2-9" fill="{_CO}"/>' + _co(68, 22) + _co(70, 40, 8),
    # 2 the loan
    _bank + _co(74, 18, 8) + _ar(55, 36, 78, 36, _TE),
    # 3 equipment: a camera on a tripod and a ring light
    _cam(5, 8) + f'<path d="M26 41L14 60M26 41l12 19M26 41v19"/><circle cx="66" cy="22" r="13" fill="#fff6dc" stroke="{_YE}" stroke-width="6"/><circle cx="66" cy="22" r="16.500" stroke-width="2"/><path d="M66 39v21M58 60h16"/>',
    # 4 stock on the shelf
    _box(8, 36, 26, 22) + _box(36, 36, 26, 22, '#f0cb95') + _box(22, 13, 26, 22, '#f0cb95') + f'<path d="M4 60h64" stroke-width="4"/><path d="M68 10h12v16l-6-4-6 4z" fill="{_CO}"/>',
    # 5 the supplier's van, and the money that goes to it
    f'<path d="M4 20h38v28H4z" fill="#8ea6dc"/><path d="M42 29h13l9 10v9H42z" fill="#dfe7f7"/><circle cx="16" cy="50" r="6" fill="{_N}"/><circle cx="51" cy="50" r="6" fill="{_N}"/>' + _co(74, 15, 8) + _ar(72, 27, 60, 27),
    # 6 a sale
    f'<path d="M10 24h40l4 34H6z" fill="{_CO}"/><path d="M20 30V18a10 10 0 0 1 20 0v12"/>' + _cam(16, 34, .66) + _co(69, 20, 9) + _co(73, 42, 7),
    # 7 a box leaves the storeroom
    f'<path d="M4 58V20L26 7l22 13v38z" fill="#dfe7f7"/><path d="M15 58V32h22v26" fill="#8496bd"/>' + _box(50, 40, 20, 17) + _ar(54, 30, 80, 30),
    # 8 a transfer arrives on the phone
    f'<rect x="8" y="5" width="32" height="54" rx="6" fill="{_N}"/><rect x="12" y="11" width="24" height="40" fill="#e4f6f3" stroke="none"/><path d="M18 31l5 6 9-12" stroke="{_TE}" stroke-width="4"/>' + _co(72, 30) + _ar(60, 30, 45, 30, _TE),
    # 9 advertising
    f'<path d="M8 25h12l28-15v42L20 37H8z" fill="{_CO}"/><path d="M14 38l5 18h9l-5-17" fill="#ffb199"/><path d="M57 21l12-7M59 31h15M57 41l12 7" stroke="{_YE}" stroke-width="4.400"/>',
    # 10 rent and bookkeeping
    f'<path d="M6 30L28 11l22 19v28H6z" fill="#fbe9c8"/><rect x="21" y="38" width="14" height="20" fill="{_TE}"/><path d="M2 32L28 9l26 23"/><rect x="58" y="26" width="22" height="32" rx="3" fill="{_PA}"/><path d="M62 34h14M62 42h14M62 50h8" stroke="{_LI}" stroke-width="3"/>',
    # 11 electricity in December, the invoice is paid later
    f'<path d="M26 6a18 18 0 0 1 10 33v7H16v-7A18 18 0 0 1 26 6z" fill="{_YE}"/><path d="M17 51h18M20 57h12"/><path d="M28 16l-8 13h11l-6 11" stroke="{_CO}" stroke-width="3.200"/><circle cx="66" cy="34" r="13" fill="#fff"/><path d="M66 26v8l6 4" stroke-width="3"/>',
    # 12 one payment, two parts
    _bank + f'<circle cx="69" cy="28" r="13" fill="{_YE}" stroke="#8a5a08"/><path d="M69 28V15a13 13 0 0 1 12.600 9.600z" fill="{_CO}" stroke="#8a5a08"/>' + _ar(62, 50, 52, 50),
    # 13 the tax
    f'<path d="M12 5h30l10 10v44H12z" fill="{_PA}"/><path d="M42 5v10h10"/><circle cx="25" cy="29" r="4.600" stroke="{_CO}" stroke-width="3.400"/><circle cx="39" cy="43" r="4.600" stroke="{_CO}" stroke-width="3.400"/><path d="M41 27L23 45" stroke="{_CO}" stroke-width="3.400"/>' + _co(70, 46, 8) + _ar(70, 34, 70, 18),
    # 14 a contract is signed, the clock is still running
    f'<path d="M6 7h38v50H6z" fill="{_PA}"/><path d="M13 17h24M13 25h24M13 33h14" stroke="{_LI}" stroke-width="3"/><path d="M13 48q5-9 9 0t9-2" stroke="{_TE}"/><path d="M52 20l-16 25-2 8 7-4 16-25z" fill="{_CO}"/><circle cx="70" cy="44" r="11" fill="#fff"/><path d="M70 37v7l5 3" stroke-width="3"/>')]
def _rp(x): return f'<svg viewBox="0 0 120 84" dir="ltr" aria-hidden="true"><g fill="none" stroke="{_N}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">{x}</g></svg>'
RPIC = [_rp(x) for x in (
    # a round coin of 100, and the slice that stays with the owners
    f'<circle cx="56" cy="44" r="33" fill="#f6dfae" stroke="#8a5a08"/><circle cx="56" cy="44" r="26" stroke="#d9b46a" stroke-width="2"/><path d="M66 34V1a33 33 0 0 1 33 32z" fill="{_CO}" stroke="{_N}"/><path d="M100 60l10 10M110 60l-10 10" stroke="none"/>',
    # what becomes money within a year against what is paid within a year
    f'<path d="M60 12v58M42 76h36" stroke-width="5"/><path d="M22 28L98 14" stroke-width="5"/><path d="M22 28L8 56h28zM98 14L84 42h28z" stroke-width="2.200"/><path d="M4 56h36q-3 12-18 12T4 56z" fill="{_TE}"/><path d="M80 42h36q-3 12-18 12T80 42z" fill="{_CO}"/>' + _co(22, 47, 7) + _co(13, 50, 6) + _co(31, 50, 6) + '<circle cx="60" cy="12" r="5" fill="#1b2d55"/>',
    # only what is in the till today
    f'<rect x="22" y="38" width="76" height="40" rx="5" fill="#8ea6dc"/><path d="M32 38V24h42v14" fill="#dfe7f7"/><rect x="40" y="28" width="26" height="6" fill="{_PA}" stroke-width="1.800"/><rect x="28" y="54" width="64" height="17" rx="3" fill="{_PA}"/><path d="M54 63h12" stroke-width="4"/>' + _co(84, 26, 8) + _co(40, 48, 6) + _co(56, 47, 6) + _co(72, 48, 6))]
