# Yoel's photo for meeting 6, slide 14 (s-col7): a kabanos drawn from the mouth, then a crop around the face.
# Usage: python3 yoel_photo.py <photo> mouth_x mouth_y end_x end_y width x0 y0 x1 y1  (original pixels)  ->  img/yoel.jpg
import sys, os, math, random
from PIL import Image, ImageDraw, ImageFilter
H = os.path.dirname(os.path.abspath(__file__))
src = Image.open(sys.argv[1])
im = Image.new('RGBA', src.size, (255, 255, 255, 255)); im.alpha_composite(src.convert('RGBA'))   # transparent background to white
mx, my, ex, ey, w = [float(v) for v in sys.argv[2:7]]
box = [int(float(v)) for v in sys.argv[7:11]]
SC = 4                                   # draw large, then shrink: smooth edges
lay = Image.new('RGBA', (im.width * SC, im.height * SC), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
dx, dy = mx - ex, my - ey; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
if ny > 0: nx, ny = -nx, -ny             # the normal that points up
cx, cy = (ex + mx) / 2 - nx * L * .08, (ey + my) / 2 - ny * L * .08   # a slight sag
P = lambda t: ((1 - t) ** 2 * ex + 2 * (1 - t) * t * cx + t * t * mx, (1 - t) ** 2 * ey + 2 * (1 - t) * t * cy + t * t * my)
N = 220
pts = [P(i / N) for i in range(N + 1)]
def tube(r, col, off=0.0):
    for x, y in pts:
        X, Y = (x + nx * off) * SC, (y + ny * off) * SC
        d.ellipse([X - r * SC, Y - r * SC, X + r * SC, Y + r * SC], fill=col)
tube(w / 2 + 1.6, (52, 14, 8, 255))           # dark casing edge
tube(w / 2, (124, 36, 22, 255))               # the sausage
tube(w / 4.2, (150, 52, 32, 255), w * .14)    # rounder light side
tube(w / 12, (196, 104, 78, 230), w * .26)    # shine
rnd = random.Random(7)
for _ in range(46):                           # small pale specks of fat, at random
    t = rnd.uniform(.04, .93); x, y = P(t); o = rnd.uniform(-.32, .32) * w; r = rnd.uniform(.05, .1) * w
    X, Y = (x + nx * o) * SC, (y + ny * o) * SC
    d.ellipse([X - r * SC, Y - r * SC, X + r * SC, Y + r * SC], fill=(232, 205, 180, 235))
for t in (.18, .37, .58, .79):                # the light creases of a dried sausage
    x, y = P(t); a = (x + nx * w * .45, y + ny * w * .45); b = (x - nx * w * .45, y - ny * w * .45)
    d.line([(a[0] * SC, a[1] * SC), (b[0] * SC, b[1] * SC)], fill=(80, 22, 12, 170), width=int(1.4 * SC))
lay = lay.resize(im.size, Image.LANCZOS)
im = Image.alpha_composite(im, lay).convert('RGB').crop(box)
im.thumbnail((360, 360), Image.LANCZOS)
out = os.path.join(H, 'img', 'yoel.jpg'); im.save(out, quality=86, optimize=True, progressive=True)
print(out, im.size, os.path.getsize(out))
