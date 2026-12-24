# Meeting 8: hand drawn cartoon cast (the running jokes of meetings 6 and 7), set inside the scenes of the five questions.
# Everything here is original vector drawing in a 400 x 400 frame. No photograph is used. Executed by content_e8.py in deck mode.
import math
_K = '#2a2140'                                             # ink
_SK, _SH, _BL = '#f8d5bd', '#e9b294', '#f2937f'            # skin, shade, blush
def _p(d, f='none', s=_K, w=3.4, x=''): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def _g(x, y, k, inner, r=0, flip=False): return f'<g transform="translate({x} {y}) rotate({r}) scale({-k if flip else k} {k})">{inner}</g>'
def _face(jaw=0): return _p(f'M-41 -16C-44 22 -30 {50 + jaw} 0 {58 + jaw}C30 {50 + jaw} 44 22 41 -16C40 -54 -40 -54 -41 -16Z', _SK) + f'<ellipse cx="-25" cy="22" rx="9" ry="6" fill="{_BL}" opacity=".45"/><ellipse cx="25" cy="22" rx="9" ry="6" fill="{_BL}" opacity=".45"/>'
def _eye(x, y, look=0, lid=0, r=9.5):
    return (f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 1.08:.1f}" fill="#fff" stroke="{_K}" stroke-width="2.4"/><circle cx="{x + look}" cy="{y + 1}" r="5.6" fill="#5a3825"/><circle cx="{x + look}" cy="{y + 1}" r="3" fill="#150d1d"/><circle cx="{x + look + 2}" cy="{y - 1.6}" r="1.7" fill="#fff"/>'
            + (f'<path d="M{x - r - 1} {y - 1}a{r + 1} {r + 1} 0 0 1 {2 * r + 2} 0z" fill="{_SH}" stroke="{_K}" stroke-width="2.4"/>' if lid else '')
            + _p(f'M{x - r - 3} {y - 3}Q{x} {y - r - 7} {x + r + 3} {y - 3}', w=3.6))
def _hatch(pts, c, w=2.2, o=.7): return ''.join(_p(d, s=c, w=w, x=f'opacity="{o}"') for d in pts)
def _hand(x, y, k=1, r=0): return _g(x, y, k, _p('M-11 14C-17 2 -13 -9 -3 -11C8 -13 14 -4 12 8L9 18H-9Z', _SK, w=3))
def _vsign(x, y, k=1, r=0):                                # two raised fingers
    return _g(x, y, k, _p('M-8 0L-17 -34a5.500 5.500 0 0 1 10.500 -3L1 -10L8 -39a5.500 5.500 0 0 1 11 2.500L13 2', _SK, w=3) + _p('M-13 20C-19 6 -12 -4 -1 -5C10 -6 18 0 16 12L13 26H-10Z', _SK, w=3) + _p('M-9 7q9 -6 15 1M-8 13q8 -5 13 1', w=2.4), r)

# ---- the cast: each figure is head and shoulders, the head centred on 0,0
def _smile(prop=True):
    hair = '#3b2a2a'
    return (_p('M-50 -22C-60 -84 62 -88 54 -18C64 34 68 104 60 168L-60 168C-68 104 -62 34 -50 -22Z', hair)
            + _p('M-74 176C-76 112 -46 84 0 80C46 84 76 112 74 176Z', '#fbf1d3') + _p('M-13 48V84L0 98L13 84V48Z', _SK, w=3) + _p('M-15 80L-38 90L-22 122L0 98L22 122L38 90L15 80L0 98Z', '#fff8e4', w=3)
            + _p('M0 100V176', w=2.6) + '<circle cx="8" cy="128" r="3.4" fill="#d9c48d" stroke="#2a2140" stroke-width="1.8"/><circle cx="8" cy="152" r="3.4" fill="#d9c48d" stroke="#2a2140" stroke-width="1.8"/>'
            + _face(2) + _p('M-28 -6Q-18 -19 -8 -6', w=4) + _p('M9 -6Q19 -19 29 -6', w=4) + _p('M-31 -8l-5 -4M32 -8l5 -4', w=2.6) + _p('M-32 -22Q-19 -32 -7 -24M8 -24Q20 -32 33 -22', s=hair, w=5) + _p('M1 0Q-7 14 4 16', s='#c98a6c', w=3)
            + _p('M-25 21Q0 32 26 18Q24 47 1 48Q-20 47 -25 21Z', '#fff', w=3.2) + _p('M-23 30Q2 40 24 28', w=1.8) + _p('M-12 26V43M0 28V47M12 26V44', s='#c9c3d6', w=1.4) + _p('M-29 17q3 4 5 5M30 14q-2 4 -5 5', w=2.6)
            + _p('M-4 -62C-46 -58 -56 -14 -56 30C-62 76 -58 120 -50 160C-34 112 -46 46 -42 6C-38 -26 -24 -46 -4 -62Z', hair) + _p('M-4 -62C42 -64 58 -16 56 30C62 80 60 124 50 162C36 112 48 48 42 4C36 -28 20 -48 -4 -62Z', hair)
            + _hatch(['M-50 40Q-54 90 -48 130', 'M50 40Q56 92 50 134', 'M-30 -44Q-46 -20 -49 8', 'M24 -46Q44 -24 49 6'], '#8a6a5c'))
def _peace(hands=True):
    hair = '#2f2329'
    return (_p('M-48 -20C-58 -80 58 -82 50 -18C60 20 60 66 50 96L-50 96C-60 66 -58 20 -48 -20Z', hair)
            + _p('M-78 176C-80 112 -48 82 0 78C48 82 80 112 78 176Z', '#2f55c8') + _p('M-26 82C-20 118 20 118 26 82L34 176H-34Z', '#2a2f45', w=3) + _p('M-12 48V82Q0 94 12 82V48Z', _SK, w=3)
            + _hatch(['M-62 130q10 -8 18 -2', 'M-66 146q12 -8 20 -2', 'M50 130q10 -8 18 0', 'M48 148q12 -8 20 0'], '#7f9bf0', 2.6, .9)
            + _face() + _eye(-18, -4) + _eye(18, -4) + _p('M-31 -23Q-18 -31 -7 -25M7 -25Q19 -31 31 -23', s=hair, w=5) + _p('M0 2Q-8 15 3 17', s='#c98a6c', w=3) + _p('M-20 28Q2 46 24 24', w=3.8) + _p('M24 24q5 -2 5 -6', w=2.8) + _p('M-8 43q7 4 14 1', s='#c98a6c', w=2.4)
            + _p('M0 -62C-44 -62 -56 -20 -54 30C-52 62 -50 78 -44 90C-38 52 -46 26 -40 -4C-34 -28 -18 -42 0 -62Z', hair) + _p('M0 -62C44 -62 56 -20 54 30C52 62 50 78 44 90C38 52 46 26 40 -4C34 -28 18 -42 0 -62Z', hair)
            + _hatch(['M-14 -48Q-42 -30 -47 4', 'M14 -48Q42 -30 47 4'], '#7b5f63')
            + ((_p('M-70 172C-92 150 -96 122 -88 96L-62 98C-66 122 -58 140 -46 156Z', '#2f55c8') + _vsign(-76, 80, 1.1, -10) + _p('M70 172C92 150 96 122 88 96L62 98C66 122 58 140 46 156Z', '#2f55c8') + _vsign(76, 80, 1.1, 12)) if hands else ''))
def _kiss(phones=False):
    hair, hi = '#8a6242', '#c99a68'
    return (_p('M-50 -20C-60 -82 60 -84 52 -18C62 30 60 82 54 112Q30 124 0 120Q-32 124 -54 112C-62 82 -60 30 -50 -20Z', hair)
            + _p('M-72 176C-74 114 -46 86 0 82C46 86 74 114 72 176Z', '#efe6da') + _p('M-20 80Q0 104 20 80L24 88Q0 116 -24 88Z', '#dccfbd', w=2.8) + _p('M-12 48V82Q0 94 12 82V48Z', _SK, w=3) + _hatch(['M-40 120v40', 'M-20 126v40', 'M0 128v40', 'M20 126v40', 'M40 120v40'], '#cbbba5', 2.4, .8)
            + _face(-2) + _eye(-18, -3, 2) + _p('M8 -2Q18 6 29 -3', w=4) + _p('M29 -3l5 3M26 0l3 5', w=2.6) + _p('M-31 -25Q-18 -36 -7 -28M8 -20Q19 -28 31 -20', s='#6d4a31', w=4.4) + _p('M0 2Q-8 14 3 16', s='#c98a6c', w=3)
            + _p('M-9 29Q-4 22 1 27Q6 21 11 28Q7 33 11 38Q1 48 -9 38Q-4 33 -9 29Z', '#e0506a', w=2.8) + _p('M-6 33.500h13', w=1.8)
            + _p('M-10 -62C-48 -58 -58 -16 -57 30C-60 70 -60 92 -52 112C-36 80 -48 34 -42 2C-38 -24 -28 -44 -10 -62Z', hair) + _p('M-10 -62C36 -68 58 -20 57 30C60 70 60 92 52 112C38 80 48 34 42 0C34 -30 14 -50 -10 -62Z', hair)
            + _hatch(['M-50 30Q-54 74 -49 100', 'M-44 -18Q-52 10 -50 28', 'M50 26Q56 70 50 100', 'M20 -46Q42 -26 47 2'], hi, 3.4, .95)
            + ((_p('M-56 -8C-58 -92 58 -92 56 -8', s='#c4421f', w=9) + _p('M-56 -8C-58 -92 58 -92 56 -8', s='#ff8f74', w=3) + f'<rect x="-68" y="-18" width="22" height="42" rx="10" fill="#c4421f" stroke="{_K}" stroke-width="3.2"/><rect x="46" y="-18" width="22" height="42" rx="10" fill="#c4421f" stroke="{_K}" stroke-width="3.2"/>') if phones else ''))
def _prof():                                               # looks to the left
    hair, hi = '#6b4a38', '#a77d5c'
    return (_p('M-20 -58C34 -78 66 -34 60 18C78 48 60 76 74 104C64 132 76 146 70 172L4 172C-6 130 10 90 2 40Z', hair) + _p('M-62 176C-62 120 -36 92 8 86C48 90 70 116 72 176Z', '#3a3550') + _p('M-14 46L-10 88Q8 98 22 86L18 40Z', _SK, w=3)
            + _p('M-24 -52C-38 -36 -40 -20 -38 -10L-52 8Q-54 13 -44 14L-46 22Q-48 26 -42 28Q-48 32 -42 37Q-46 52 -26 54C0 56 24 40 28 8C34 -30 14 -62 -24 -52Z', _SK) + f'<ellipse cx="-16" cy="22" rx="9" ry="6" fill="{_BL}" opacity=".45"/>'
            + f'<path d="M-37 -10Q-26 -17 -18 -7Q-27 0 -36 -4Z" fill="#fff" stroke="{_K}" stroke-width="2.4"/><circle cx="-31" cy="-7" r="4" fill="#3b2316"/>' + _p('M-39 -11Q-27 -21 -16 -8', w=3.6) + _p('M-40 -25Q-28 -33 -14 -25', s=hair, w=5) + _p('M-42 29q8 3 13 -2', w=2.8)
            + _p('M-28 -54C-8 -76 44 -70 58 -24C62 14 74 30 64 58C74 84 62 100 72 128C52 118 52 92 44 74C54 52 34 40 40 16C36 0 30 -10 20 -8C6 -8 -6 -34 -28 -54Z', hair) + _p('M14 -2q11 -7 14 4q1 12 -10 14', _SK, w=2.8)
            + _hatch(['M-4 -56Q38 -48 46 -12', 'M50 10Q60 34 54 56', 'M54 70Q64 88 60 106', 'M10 -44Q32 -34 38 -10', 'M20 150Q12 130 20 112', 'M44 160Q36 138 44 122'], hi, 3, .9))
def _kab(x, y, k=1, r=0):                                  # the famous kabanos
    return _g(x, y, k, _p('M-44 0Q0 -12 44 0', s='#4a150d', w=16) + _p('M-44 0Q0 -12 44 0', s='#a03020', w=11) + _p('M-40 -3Q0 -14 40 -3', s='#d2694f', w=3) + ''.join(f'<circle cx="{a}" cy="{b}" r="1.7" fill="#f3d3b8"/>' for a, b in ((-34, 0), (-24, -5), (-12, -2), (-3, -8), (8, -3), (17, -7), (28, -2), (36, -1))), r)
def _yoel(hand=True, kab=True, up=False):
    hair = '#231a22'; st = '#8f7c78'
    ey = (_eye(-18, -3, -1) + _eye(18, -3, -1)) if up else (_eye(-18, -2, 0, 1) + _eye(18, -2, 0, 1))
    return (_p('M-84 176C-86 112 -52 86 0 82C52 86 86 112 84 176Z', '#26242f') + _p('M-22 84L0 132L22 84Z', '#a9a5ad', w=3) + _p('M-24 82L-34 100L-6 146M24 82L34 100L6 146', w=3) + _p('M-15 46V84Q0 98 15 84V46Z', _SK, w=3)
            + _p('M-42 -8q-15 -7 -13 10q2 15 14 14', _SK) + _p('M42 -8q15 -7 13 10q-2 15 -14 14', _SK) + _p('M-42 -18C-44 20 -38 46 -16 58Q0 64 16 58C38 46 44 20 42 -18C40 -52 -40 -52 -42 -18Z', _SK)
            + f'<path d="M-41 12C-39 40 -30 54 -14 59Q0 64 14 59C30 54 39 40 41 12C34 26 22 20 0 21C-22 20 -34 26 -41 12Z" fill="{st}" opacity=".3"/>' + ey + _p('M-34 -21Q-20 -32 -6 -21M6 -21Q20 -32 34 -21', s=hair, w=8) + _p('M0 0Q-10 16 2 18Q8 18 9 14', s='#c98a6c', w=3)
            + (_p('M-14 38Q0 30 15 38', w=3.8) if not up else _p('M-18 34Q0 48 20 32', w=3.8))
            + _p('M-44 -16C-52 -44 -48 -62 -34 -70C-30 -86 -6 -92 10 -84C34 -92 56 -68 44 -16C42 -32 38 -42 28 -47C10 -42 -14 -44 -30 -52C-40 -42 -42 -30 -44 -16Z', hair) + _p('M10 -48q14 0 11 12q-3 6 -8 2', s=hair, w=4) + _hatch(['M-28 -68Q-6 -84 12 -74', 'M-26 -60Q0 -70 34 -62'], '#6d5a68', 3)
            + (_kab(-36, 44, .78, -22) if kab else '')
            + ((_p('M92 176C96 130 84 96 58 74L34 96C46 116 50 140 50 176Z', '#26242f') + _g(-13, -4, 1, _p('M30 92C20 66 28 44 36 18Q40 6 47 9Q52 12 49 24L53 14Q59 8 63 16L62 30Q70 28 69 38C70 62 66 82 54 100Z', _SK, w=3.2) + _p('M49 24L45 44M62 30L56 50', w=2.4))) if hand else ''))
# striped sweater, big dark glasses, a wide smile, fingers laced under the chin (24.12.2026)
def _hila(hands=True):
    hair, hi, P1, P2 = '#241c22', '#6b5a66', '#ee86b7', '#45432f'
    body = 'M-86 178C-92 122 -62 90 -18 82H18C62 90 92 122 86 178Z'
    return (_p('M-46 -26C-56 -92 58 -92 50 -24C58 24 62 74 56 128L-54 128C-62 74 -56 24 -46 -26Z', hair)
            + f'<clipPath id="hl8"><path d="{body}"/></clipPath>' + _p(body, P1) + f'<g clip-path="url(#hl8)">' + ''.join(_p(f'M-100 {y + 10}Q0 {y - 10} 100 {y + 10}', s=P2, w=17, x='style="stroke-linecap:butt"') for y in (112, 146, 180)) + '</g>' + _p(body, w=3.4)
            + _p('M-17 46V80Q0 104 17 80V46Z', _SK, w=3) + _face(1)
            + _p('M-29 -27Q-18 -35 -8 -29M8 -29Q18 -35 29 -27', s=hair, w=5) + f'<path d="M-38 -17H-3L-7 9L-26 11L-36 3Z M38 -17H3L7 9L26 11L36 3Z" fill="#e6f3ff"/>' + _eye(-19, -4, 1, 0, 7.6) + _eye(19, -4, 1, 0, 7.6) + _p('M-28 6Q-19 2 -10 6M10 6Q19 2 28 6', s=_SH, w=2.6)
            + _p('M-38 -17L-6 -17Q-3 -17 -3 -13L-6 4Q-8 11 -16 11H-26Q-34 11 -36 3L-39 -13Q-39 -17 -38 -17Z', 'none', w=5.4) + _p('M38 -17L6 -17Q3 -17 3 -13L6 4Q8 11 16 11H26Q34 11 36 3L39 -13Q39 -17 38 -17Z', 'none', w=5.4)
            + _p('M-4 -10Q0 -14 4 -10', w=4.6) + _p('M-38 -14L-43 -17M38 -14L43 -17', w=5) + _p('M-31 -11L-25 -13M11 -11L17 -13', s='#fff', w=3)
            + _p('M1 8Q-6 19 4 21', s='#c98a6c', w=3) + _p('M-21 28Q0 34 21 26Q18 46 1 46Q-16 46 -21 28Z', '#fff', w=3.2) + _p('M-18 36Q1 42 18 34', w=1.6) + _p('M-10 31V44M1 32V46M12 30V43', s='#c9c3d6', w=1.3) + _p('M-26 25q2 4 4 4M26 23q-2 4 -4 4', w=2.6)
            + _p('M0 -70C-44 -68 -54 -28 -51 20C-52 62 -56 96 -52 134C-41 100 -46 48 -42 4C-38 -26 -24 -44 0 -58Z', hair, s=hair, w=2) + _p('M-1 -60C-24 -46 -38 -26 -42 4C-46 48 -41 100 -52 136', w=3) + _p('M-2 -70C42 -68 55 -28 52 20C54 62 58 96 54 136C41 100 47 48 42 4C38 -26 22 -44 -2 -58Z', hair, s=hair, w=2) + _p('M-1 -60C22 -46 38 -26 42 4C47 48 41 100 54 138', w=3) + _p('M-1 -74V-59', s=hi, w=2)
            + _hatch(['M-20 -52Q-44 -28 -47 8', 'M-51 44Q-53 80 -50 110', 'M18 -52Q43 -28 47 8', 'M52 44Q55 80 52 112'], hi, 2.4, .85)
            + ((_p('M-78 176C-74 140 -52 112 -22 100L-10 120C-34 134 -46 152 -48 176Z', P1) + _p('M-66 146L-40 158M-50 122L-26 138', s=P2, w=13, x='style="stroke-linecap:butt"') + _p('M78 176C74 140 52 112 22 100L10 120C34 134 46 152 48 176Z', P1) + _p('M66 146L40 158M50 122L26 138', s=P2, w=13, x='style="stroke-linecap:butt"')
                + _p('M-78 176C-74 140 -52 112 -22 100M-10 120C-34 134 -46 152 -48 176M78 176C74 140 52 112 22 100M10 120C34 134 46 152 48 176')
                + _p('M-24 98C-26 84 -14 74 0 74C14 74 26 84 24 98C22 114 10 122 0 122C-10 122 -22 114 -24 98Z', _SK, w=3.2) + _p('M-15 83L8 103M-6 77L15 96M4 75L20 89M-20 92L0 111', w=2.6) + ''.join(f'<ellipse cx="{a}" cy="{b}" rx="4.6" ry="3" transform="rotate(42 {a} {b})" fill="#f3f0ff" stroke="{_K}" stroke-width="1.6"/>' for a, b in ((9, 106), (16, 99), (21, 91), (1, 113)))) if hands else ''))
def _tall(h=250, phone=True, y0=-40):                      # always too tall for the frame: the head never gets in
    return (_p(f'M-78 {y0}C-92 40 -88 120 -84 {h}H84C88 120 92 40 78 {y0}Z', '#565765') + _p(f'M-26 {y0}Q0 {y0 + 34} 26 {y0}', w=3) + _hatch([f'M-54 {y0 + 70}Q-44 {y0 + 130} -52 {y0 + 190}', f'M50 {y0 + 60}Q40 {y0 + 130} 50 {y0 + 190}', f'M8 {y0 + 90}Q14 {y0 + 130} 6 {y0 + 180}'], '#8b8c9d', 3)
            + (_p('M-84 60C-112 100 -96 142 -46 132L-10 122L-16 98L-54 104C-62 92 -58 78 -52 66Z', '#4a4b58') + f'<rect x="-8" y="78" width="26" height="46" rx="5" transform="rotate(18 5 100)" fill="#1b2d55" stroke="{_K}" stroke-width="3"/>' + _p('M-18 98q-2 26 12 26q15 1 14 -12q9 -2 5 -10q7 -4 1 -10L-6 94Z', _SK, w=3) if phone else ''))
def _bottle(x, y, k=1): return _g(x, y, k, f'<rect x="-17" y="-52" width="34" height="96" rx="9" fill="#f4a9bd" stroke="{_K}" stroke-width="3.2"/><rect x="-17" y="-32" width="34" height="8" fill="#e588a2"/>' + _p('M-15 -52L-9 -70H9L15 -52Z', '#f9c6d3') + _p('M9 -68q18 0 14 18', s='#e588a2', w=5) + _p('M-9 -12v42', s='#fbdbe4', w=4))
def _bag(x, y, k=1): return _g(x, y, k, _p('M-44 -40L44 -48L50 44H-46Z', '#c99455') + _p('M-44 -40Q-22 -20 -10 -38Q6 6 22 -42L44 -48', '#a87539', w=3) + _p('M-16 -40q0 -26 16 -26q16 0 16 24', w=4) + _p('M-34 0l4 30M30 -6l4 36', s='#a87539', w=3))
def _bub(cx, cy, w, lines, tx, ty, fs=22):                 # a speech bubble with a tail that points at tx, ty
    h = 20 + len(lines) * (fs + 6); x, y = cx - w / 2, cy - h / 2; dy = 1 if ty > cy else -1; ye = cy + dy * h / 2; bx = max(x + 26, min(x + w - 26, cx + (tx - cx) * .45))
    return (_p(f'M{bx - 13:.0f} {ye:.0f}L{tx} {ty}L{bx + 13:.0f} {ye:.0f}Z', '#fff') + f'<rect x="{x:.0f}" y="{y:.0f}" width="{w}" height="{h}" rx="17" fill="#fff" stroke="{_K}" stroke-width="3.4"/>' + f'<path d="M{bx - 11:.0f} {ye - dy * 3:.0f}h22" stroke="#fff" stroke-width="6"/>'
            + ''.join(f'<text x="{cx}" y="{y + 10 + fs * .92 + i * (fs + 6):.0f}" direction="rtl" text-anchor="middle" font-size="{fs}" font-weight="800" fill="{_K}">{t}</text>' for i, t in enumerate(lines)))
def _dots(c, o=.5): return f'<g fill="{c}" opacity="{o}">' + ''.join(f'<circle cx="{20 + 40 * i + (20 if j % 2 else 0)}" cy="{18 + 34 * j}" r="4"/>' for j in range(7) for i in range(10)) + '</g>'
def _coin(x, y, r=17): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffd37a" stroke="#8a5a08" stroke-width="3"/><text x="{x}" y="{y + r * .42:.1f}" text-anchor="middle" font-size="{r * 1.2:.0f}" font-weight="800" fill="#8a5a08">₪</text>'

# ---- the scenes. say=False leaves the speech bubbles out, for the small tiles on the cover
def _scene(k, say=True):
    B = (lambda *a, **w: _bub(*a, **w)) if say else (lambda *a, **w: '')
    if k == 'env':      # the credit committee jumps out of the envelope with the five questions
        cards = ''.join(_g(x, y, 1, f'<rect x="-25" y="-34" width="50" height="68" rx="7" fill="#fff" stroke="{_K}" stroke-width="3"/><path d="M-25 -12V-27a7 7 0 0 1 7 -7H18a7 7 0 0 1 7 7V-12Z" fill="{QCOL[n]}" stroke="{_K}" stroke-width="3"/><text x="0" y="24" text-anchor="middle" font-size="34" font-weight="800" fill="{QCOL[n]}">{n}</text>', r) for n, x, y, r in ((5, 60, 270, -12), (4, 130, 262, -5), (3, 200, 258, 0), (2, 270, 262, 5), (1, 340, 270, 12)))
        o = ('<rect width="400" height="400" fill="#e3ebff"/>' + _dots('#b9c8f2') + _p('M20 232L200 120L380 232V400H20Z', '#16264a') + _g(292, 90, .84, _tall(300, False, -110)) + _g(66, 160, .8, _peace(False), -8) + _vsign(26, 98, .9, -12) + _g(334, 164, .8, _prof(), 4) + _g(152, 138, .82, _kiss(), -4) + _g(246, 134, .84, _smile(), 7) + cards
             + _p('M20 292L200 366L380 292V404H20Z', '#2f55a4') + _p('M20 292L200 366L380 292', s='#8ea6dc', w=4) + _p('M20 404L150 344M380 404L250 344', s='#16264a', w=3.4))
    elif k == 'kit':    # unboxing in front of the ring light
        o = ('<rect width="400" height="400" fill="#cdeee8"/>' + _dots('#93d6cb') + f'<circle cx="196" cy="140" r="116" fill="none" stroke="{_K}" stroke-width="30"/><circle cx="196" cy="140" r="116" fill="none" stroke="#fff3c4" stroke-width="22"/>' + ''.join(f'<circle cx="{196 + 116 * math.cos(a * math.pi / 9):.1f}" cy="{140 + 116 * math.sin(a * math.pi / 9):.1f}" r="4" fill="#ffc93c"/>' for a in range(18))
             + _g(196, 154, 1.02, _peace()) + _p('M0 316H400V400H0Z', '#0f7f74') + _p('M0 316H400', w=4)
             + _g(92, 322, 1, _p('M-72 -8L-60 -66H60L72 -8Z', '#3d5a9b') + _p('M-72 -8H72V62H-72Z', '#27447f') + f'<rect x="-16" y="16" width="32" height="13" rx="6" fill="none" stroke="#ffd37a" stroke-width="5"/>' + _p('M-40 -8V-34H-22L-16 -44H14L20 -34H42V-8Z', '#14203d') + f'<circle cx="0" cy="-20" r="13" fill="#dfe7fb" stroke="{_K}" stroke-width="3"/><circle cx="0" cy="-20" r="6" fill="#27447f"/><circle cx="33" cy="-26" r="3" fill="#ff6a4d"/>')
             + _g(322, 334, 1, _bag(0, 0, 1.0)) + _coin(236, 356) + _coin(204, 368, 15) + _coin(258, 378, 14) + B(292, 46, 200, ['14 עסקאות?', 'שתיים כבר ביד'], 238, 108))
    elif k == 'mic':    # the podcast of the equity
        o = ('<rect width="400" height="400" fill="#dcd3ff"/>' + _p('M0 0H400V60H0Z', '#c3b5fb', w=0) + ''.join(_p(f'M{x} {y}h50v50h-50z', c, s='#a995f2', w=3) + _p(f'M{x} {y + 50}l50 -50', s='#a995f2', w=2) for x, y, c in ((10, 40, '#cbbffc'), (66, 14, '#bfb0fa'), (330, 30, '#cbbffc'), (340, 88, '#bfb0fa'), (6, 98, '#bfb0fa')))
             + _g(150, 176, 1.22, _kiss(True), -5) + ''.join(_g(x, y, s, _p('M0 8C-14 -8 -22 8 0 24C22 8 14 -8 0 8Z', '#e0506a', w=3), r) for x, y, s, r in ((238, 196, .8, 10), (266, 168, 1.05, -8), (302, 146, 1.3, 12)))
             + _p('M0 326H400V400H0Z', '#6d4df2') + _p('M0 326H400', w=4)
             + _p('M250 352V300Q250 270 278 262', s='#1b2d55', w=9) + _g(302, 246, 1.05, f'<rect x="-26" y="-50" width="52" height="92" rx="26" fill="#1b2d55" stroke="{_K}" stroke-width="4"/><rect x="-20" y="-44" width="40" height="48" rx="20" fill="#e8eefb"/>' + _p('M-19 -28H19M-20 -14H20M-9 -43V2M9 -43V2', s='#8ea6dc', w=2.6) + '<rect x="-26" y="8" width="52" height="8" fill="#ffd37a"/>', 24) + f'<ellipse cx="250" cy="356" rx="46" ry="11" fill="#1b2d55" stroke="{_K}" stroke-width="3"/>'
             + ''.join(_g(x, y, 1, f'<rect x="-30" y="-20" width="60" height="40" rx="4" fill="#fff" stroke="{_K}" stroke-width="3"/>' + _p('M-20 -7H20M-20 4H8', s='#8ea6dc', w=4), r) for x, y, r in ((54, 366, -14), (92, 372, 8), (346, 372, -9), (372, 348, 16))) + B(292, 52, 206, ['הגעתם להון העצמי.', 'אין כאן מזומן'], 216, 178))
    elif k == 'std':    # the producer at the mixing desk, two years on the screen
        o = ('<rect width="400" height="400" fill="#ffd9cb"/>' + ''.join(_p(f'M{x} {y}h44l-44 44z', '#f6b8a2', s='#ee9d82', w=2) for x in range(0, 400, 48) for y in (0, 48, 96)) + f'<rect x="20" y="86" width="142" height="104" rx="9" fill="#1b2d55" stroke="{_K}" stroke-width="4"/><rect x="30" y="96" width="122" height="84" rx="4" fill="#eef2ff"/><rect x="44" y="124" width="20" height="50" fill="#8ea6dc"/><rect x="66" y="108" width="20" height="66" fill="#c4421f"/><rect x="100" y="112" width="20" height="62" fill="#8ea6dc"/><rect x="122" y="158" width="20" height="16" fill="#c4421f"/>'
             + _g(258, 172, 1.2, _smile(), 6) + _bottle(368, 268, 1.02)
             + _p('M-10 300H410L420 410H-20Z', '#1b2d55') + _p('M6 312H394L402 400H-2Z', '#2f4f92') + ''.join(_p(f'M{x} 324V384', s='#101b38', w=6) + f'<rect x="{x - 13}" y="{y}" width="26" height="15" rx="4" fill="{c}" stroke="{_K}" stroke-width="2.6"/>' for x, y, c in ((34, 362, '#ffd37a'), (78, 340, '#ffd37a'), (122, 354, '#ffd37a'), (166, 328, '#ff6a4d'), (210, 348, '#ffd37a'), (254, 366, '#ffd37a'), (298, 334, '#ffd37a'), (342, 356, '#ffd37a'))) + _hand(150, 316, 1.25) + _hand(318, 318, 1.25)
             + B(112, 44, 204, ['המכירות עלו ב-25%.', 'איפה הכסף?'], 196, 136))
    elif k == 'bil':    # collection by phone: once again the head stays outside the frame
        o = ('<rect width="400" height="400" fill="#ffe9b5"/>' + _p('M0 210H40V150H78V210H100V400H0Z', '#f1cf83', s='#d9ab5a', w=3) + f'<rect x="14" y="96" width="196" height="118" rx="8" fill="#1b2d55" stroke="{_K}" stroke-width="4"/><rect x="25" y="107" width="174" height="96" rx="3" fill="#fff"/><text x="112" y="140" direction="rtl" text-anchor="middle" font-size="25" font-weight="800" fill="#1b2d55">חייבים לנו</text><text x="112" y="184" text-anchor="middle" font-size="42" font-weight="800" fill="#c4421f">420</text>' + _p('M58 216V330M168 216V330', s='#1b2d55', w=10)
             + _g(298, 62, 1.12, _tall(330)) + _p('M0 324H400V400H0Z', '#d39b3f') + _p('M0 324H400', w=4) + _bag(360, 338, .82)
             + ''.join(_g(x, y, 1, f'<rect x="-34" y="-46" width="68" height="90" rx="5" fill="#fff" stroke="{_K}" stroke-width="3.2"/>' + _p('M-22 -28H22M-22 -14H22M-22 0H4', s='#8ea6dc', w=4.6) + f'<rect x="-24" y="14" width="48" height="19" rx="4" fill="{c}"/><text x="0" y="29" text-anchor="middle" font-size="16" font-weight="800" fill="#fff">{t}</text>', r) for x, y, r, c, t in ((52, 336, -12, '#c4421f', '90+'), (116, 344, 6, '#965b00', '60'), (184, 338, -4, '#0c7a6f', '30')))
             + B(120, 42, 214, ['הלו? שוטף + נצח?', 'זה לא בחוק'], 238, 140))
    elif k == 'bnk':    # the committee behind the desk, and the applicant
        o = ('<rect width="400" height="400" fill="#cfe1fb"/>' + ''.join(_p(f'M{x} 40H{x + 40}V240H{x}Z', '#eef5ff', s='#a9c6ec', w=3) + _p(f'M{x + 13} 48V236M{x + 27} 48V236', s='#c9dcf6', w=3) for x in (6, 354)) + _p('M-6 8H406V42H-6Z', '#27447f') + '<text x="200" y="34" direction="rtl" text-anchor="middle" font-size="25" font-weight="800" fill="#ffd37a">ועדת האשראי</text>'
             + _g(92, 154, .84, _prof(), 0, True) + _g(306, 152, .84, _kiss(), 6) + _g(198, 142, .92, _smile(), 5) + _p('M0 236H400V276H0Z', '#8a5a2b') + _p('M12 276H388V400H12Z', '#a66f38') + _p('M12 292H388', s='#8a5a2b', w=3)
             + f'<rect x="24" y="206" width="82" height="32" rx="5" fill="#b9bfcc" stroke="{_K}" stroke-width="3"/>' + _bottle(368, 200, .62) + _g(214, 336, .8, _yoel(False, True, True)) + ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="19" rx="4" fill="{c}" stroke="{_K}" stroke-width="3"/>' for x, y, w, c in ((292, 378, 96, '#c4421f'), (300, 359, 84, '#ffd37a'), (290, 340, 92, '#0f9d90'), (302, 321, 74, '#6d4df2')))
             + B(84, 324, 150, ['150 אלף?', 'בלי קבנוס'], 150, 216))
    elif k == 'wri':    # writing the answer: one with a pen, one with a kabanos
        o = ('<rect width="400" height="400" fill="#e3ebff"/>' + _dots('#b9c8f2') + _g(290, 168, 1.06, _prof(), 3) + _g(112, 172, 1.04, _yoel(True, False)) + _p('M0 296H400V400H0Z', '#27447f') + _p('M0 296H400', w=4)
             + _g(262, 340, 1, _p('M-66 -30L58 -38L68 36L-58 44Z', '#fffdf6') + _p('M-46 -16L40 -22M-44 0L42 -6M-42 16L10 13', s='#27447f', w=4.6)) + _g(300, 330, 1, _p('M-6 26L-30 32L-24 8L22 -42L42 -24Z', '#ffd37a') + _p('M-30 32l6 -8', w=5)) + _hand(318, 322, 1.3)
             + _g(92, 346, 1, _p('M-70 -34L62 -34L70 34L-64 38Z', '#fffdf6') + _p('M-48 -14H44M-48 2H46M-48 18H48', s='#d3dcf0', w=3)) + _kab(116, 332, 1.05, -38) + _hand(94, 346, 1.25)
             + B(200, 42, 296, ['משפט, מספר, ומה הוא אומר.', 'לא קבנוס'], 262, 120))
    else:               # tvm: a kabanos today or a kabanos next year
        o = ('<rect width="400" height="400" fill="#e3ebff"/>' + _dots('#b9c8f2') + f'<circle cx="286" cy="150" r="92" fill="#fff" stroke="{_K}" stroke-width="13"/>' + ''.join(_p(f'M{286 + 76 * math.sin(a * math.pi / 6):.1f} {150 - 76 * math.cos(a * math.pi / 6):.1f}L{286 + 66 * math.sin(a * math.pi / 6):.1f} {150 - 66 * math.cos(a * math.pi / 6):.1f}', w=6 if a % 3 == 0 else 3) for a in range(12)) + _p('M286 96V150L326 178', s='#ff6a4d', w=10) + f'<circle cx="286" cy="150" r="9" fill="{_K}"/>'
             + _g(112, 196, 1.16, _yoel(False, False, True)) + _p('M0 322H400V400H0Z', '#27447f') + _p('M0 322H400', w=4) + _kab(116, 296, 1.25, -8) + _hand(74, 302, 1.35) + _hand(166, 296, 1.35)
             + ''.join(_coin(x, 372 - i * 13, 19) for x, n in ((232, 1), (286, 3), (344, 5)) for i in range(n)) + B(128, 48, 236, ['קבנוס היום שווה יותר', 'מקבנוס בעוד שנה'], 116, 116))
    return f'<g transform="scale(.3)">{o}</g>'
TOONS.update({'e8env': _scene('env'), 'e8wri': _scene('wri'), 'e8tvm': _scene('tvm'), **{f'e8{k}': _scene(k) for k in ('kit', 'mic', 'std', 'bil', 'bnk')}, **{f'c8{k}': re.sub(r'<text\b.*?</text>', '', _scene(k, False)) for k in ('kit', 'mic', 'std', 'bil', 'bnk')}})   # the cover tiles carry no words: a number inside them would be wrapped by TX

def _wave():
    return ('<svg viewBox="0 0 520 300" dir="ltr" aria-hidden="true">' + _g(448, 60, .86, _tall(300, True, -120)) + _g(62, 140, .82, _peace(), -5) + _g(158, 122, .84, _kiss(), -3) + _g(356, 122, .86, _smile(), 5) + _g(257, 150, .9, _hila(), -4) + _g(462, 176, .86, _yoel(False, True, True), 3)
            + _p('M-10 268H530V310H-10Z', '#ffd37a') + '<text x="260" y="293" direction="rtl" text-anchor="middle" font-size="21" font-weight="800" fill="#2a2140">הוועדה מאשרת: מותר גם לחזור על הכול</text></svg>')
# five small figures for the five steps of a big question
def _how(i):
    I = {0: _g(58, 78, .78, _prof(), 0) + _g(24, 96, .62, _p('M-34 -44H34V44H-34Z', '#fff') + _p('M-20 -24H20M-20 -6H20M-20 12H4', s='#8ea6dc', w=6), -8),
         1: _g(120, 40, .72, _tall(200, False, -90)) + ''.join(_g(x, 108, .5, f'<rect x="-46" y="-34" width="92" height="68" rx="8" fill="{c}" stroke="{_K}" stroke-width="5"/><rect x="-26" y="-14" width="52" height="24" rx="4" fill="#fff"/>') for x, c in ((40, '#0f9d90'), (96, '#ffd37a'), (152, '#ff6a4d'), (208, '#8ea6dc'))),
         2: _g(150, 74, .76, _smile(), 5) + _p('M22 58H106V124H22Z', '#fff') + _p('M22 58H106V74H22Z', '#217346') + _p('M22 90H106M22 107H106M50 74V124M78 74V124', s='#b9c4dd', w=2.4) + '<rect x="51" y="91" width="26" height="15" fill="#ffe08a"/>',
         3: _g(118, 74, .74, _peace(False)) + _g(52, 70, .82, _vsign(0, 0), -14) + _g(186, 70, .82, _vsign(0, 0), 14),
         4: _g(78, 74, .74, _yoel(True, False)) + _p('M128 96L214 90L220 134H124Z', '#fffdf6') + _p('M142 110H196M142 122H180', s='#d3dcf0', w=4) + _kab(182, 92, .72, -38) + _hand(166, 104, .8)}[i]
    return f'<svg viewBox="0 0 240 130" dir="ltr" aria-hidden="true">{I}</svg>'

def _side(cx, cy, w, lines, tx, ty, fs=18):                # the same bubble, with its tail on the left side
    h = 20 + len(lines) * (fs + 6); x, y = cx - w / 2, cy - h / 2
    return (f'<rect x="{x:.0f}" y="{y:.0f}" width="{w}" height="{h}" rx="15" fill="#fff" stroke="{_K}" stroke-width="3"/>' + _p(f'M{x:.0f} {cy - 8}L{tx} {ty}L{x:.0f} {cy + 12}', '#fff', w=3) + f'<path d="M{x + 1:.0f} {cy - 6}V{cy + 10}" stroke="#fff" stroke-width="5"/>'
            + ''.join(f'<text x="{cx}" y="{y + 10 + fs * .92 + i * (fs + 6):.0f}" direction="rtl" text-anchor="middle" font-size="{fs}" font-weight="800" fill="{_K}">{t}</text>' for i, t in enumerate(lines)))
# a figure peeks into the empty answer box of each written slide; it leaves once the student starts to write
def _peek8(q):
    F, L = {1: (_g(58, 62, .66, _peace(False), -4), ['הקופה מלאה!', 'רגע, זה הכסף של הבנק']), 2: (_g(58, 62, .66, _kiss(True), -4), ['חיפשתי את ההון העצמי', 'בקופה. הוא הפך לציוד']),
            3: (_g(58, 62, .66, _smile(), -4), ['25% יותר מכירות,', '0% יותר רווח. מוכר?']), 4: (_g(62, 40, .62, _tall(300, True, -100)), ['1.30 על הנייר? על הנייר', 'גם לי יש ראש']), 5: (_g(58, 62, .66, _yoel(False, True, True), -4), ['ואם אצרף לבקשה', 'קבנוס כביטחון?'])}[q]
    return '<svg class="jk8" viewBox="0 0 330 112" dir="ltr" aria-hidden="true">' + F + _side(224, 46, 204, L, 100, 62, 18) + '</svg>'

# comic pauses: a figure comes in only after a sorting board is complete, in the corner that is free by then.
# The rule (24.12.2026): after the effort and not during it, the joke is the concept, no data is covered, about one per question.
def _pause8(i):
    F, L = {'f1': (_g(56, 62, .66, _prof(), -2, True), ['נחתם חוזה, טרם סופק.', 'לא רושמים. גם לא בעיפרון']), 'f2': (_g(58, 64, .64, _kiss(True), -4), ['שילמו לי 8,000 מראש.', 'עכשיו אני חייבת פרקים']),
            'f3': (_g(58, 62, .64, _yoel(False, True, True), -4), ['0.07 הוא לא סוכן חשאי.', 'הוא יחס המזומן']), 'f4': (_g(60, 40, .62, _tall(300, True, -100)), ['מעל 90 יום זה לא חוב.', 'זו מערכת יחסים']),
            'f5b': (_g(58, 62, .66, _peace(False), -4), ['404 מקורות, 404 שימושים.', 'והדף דווקא נמצא'])}[i]
    return '<svg class="jp8" viewBox="0 0 352 92" dir="ltr" aria-hidden="true"><rect x="2" y="2" width="348" height="88" rx="14" fill="#fff6dc" stroke="#2a2140" stroke-width="2.4"/><svg x="3" y="3" width="346" height="86" viewBox="0 0 346 86">' + F + _side(230, 43, 222, L, 100, 52, 17.5) + '</svg></svg>'

# the empty middle panel of "from the board to the statements": a magnifying glass over one column (24.12.2026)
def _lens8():
    return ('<svg viewBox="0 0 300 374" preserveAspectRatio="xMidYMax slice" dir="ltr" aria-hidden="true">' + _bub(150, 62, 270, ['סכום אחד לא יעבור', 'כמו שהוא. איזה?'], 150, 150, 23)
            + _g(150, 226, 1.02, _yoel(False, False, True), -2) + _g(214, 268, 1, _p('M20 26L52 62', w=13) + _p('M20 26L52 62', s='#ff6a4d', w=7) + f'<circle cx="-4" cy="0" r="34" fill="#dff3ff" fill-opacity=".72" stroke="{_K}" stroke-width="6"/>' + _p('M-20 -13Q-10 -24 4 -22', s='#fff', w=5)) + _hand(258, 322, 1.25, -30)
            + _p('M-10 352H310V390H-10Z', '#ffd37a') + '</svg>')

# window dressing: a tidy shop window in front, an empty drawer behind it
def _window8():
    win = (f'<rect x="0" y="0" width="120" height="74" rx="5" fill="#dff3ff" stroke="{_K}" stroke-width="3"/>' + _p('M-6 -2H126L118 -16H2Z', '#ff6a4d', w=3) + ''.join(_p(f'M{8 + 28 * i} -2L{12 + 27 * i} -16', s='#fff', w=6) for i in range(5))
           + _p('M10 66V42L24 30L38 42V66Z', '#ffd37a', w=2.6) + _p('M50 66V34H74V66Z', '#c9efe8', w=2.6) + _p('M86 66V46H110V66Z', '#d3dcfa', w=2.6) + _p('M12 14L26 6M96 12L108 6', s='#fff', w=4))
    till = _p('M0 0H50V22H0Z', '#8a93a8', w=3) + _p('M-8 22H58V34H-8Z', '#fff', w=3) + _p('M6 28H44', s='#b9c1d2', w=2.4) + _p('M20 -14q6 -8 12 0q6 8 12 0', s='#8a93a8', w=2.4)
    return '<svg class="hw8" viewBox="0 0 158 250" dir="ltr" aria-hidden="true">' + _bub(79, 38, 152, ['חלון הראווה מסודר.', 'מאחוריו קופה ריקה'], 62, 92, 14.5) + _g(8, 112, 1.02, win) + _g(66, 212, .92, till) + '</svg>'

# the balance sheet is complete: the empty cells under the assets hold a sweater that balances too
def _stripe8():
    return '<svg class="hj8" viewBox="0 0 286 114" dir="ltr" aria-hidden="true">' + _g(48, 41, .43, _hila(), -5) + _side(188, 46, 192, ['פס לנכסים, פס למקורות.', 'גם הסוודר שלי מאוזן'], 88, 58, 16) + '</svg>'
