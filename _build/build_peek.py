# The earlier slides that a review meeting (8, 9) opens on demand, as pictures with every reveal shown. Run: python3 build_peek.py [9]  (after build_deck.py)
import glob, os, re, shutil, subprocess, sys, tempfile, concurrent.futures as cf
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); L8 = os.path.join(H, '..', 'lectures', 'lecture-' + next((a for a in sys.argv[1:] if a.isdigit()), '8')); OUT = os.path.join(L8, 'peek')
need = sorted(set(re.findall(r'data-l="(\d)" data-n="\d+" data-id="([^"]+)"', open(os.path.join(L8, 'presentation.html'), encoding='utf8').read()))
              | set((a, b) for a, b in re.findall(r'\[(\d), \d+, &quot;([\w-]+)&quot;, &quot;', open(os.path.join(L8, 'presentation.html'), encoding='utf8').read())))
os.makedirs(OUT, exist_ok=True)
want = {f'{l}-{i}.webp' for l, i in need}
for f in os.listdir(OUT):
    if f not in want: os.remove(os.path.join(OUT, f))
todo = {}
for l, i in need:
    if '--all' in sys.argv or not os.path.exists(os.path.join(OUT, f'{l}-{i}.webp')): todo.setdefault(l, []).append(i)
def run(l):
    d = tempfile.mkdtemp(dir=os.environ.get('TMPDIR'))
    subprocess.run(['node', os.path.join(H, 'shots_fast.mjs'), 'file://' + os.path.abspath(os.path.join(H, '..', 'lectures', f'lecture-{l}', 'presentation.html')), d] + todo[l], env={**os.environ, 'SOLVE': '1'}, check=True, capture_output=True)
    for i in todo[l]:
        f = glob.glob(os.path.join(d, f'???-{i}.png'))[0]; im = Image.open(f).convert('RGB'); w, h = im.size
        im.crop((0, 0, w, round(w * 720 / 1280))).save(os.path.join(OUT, f'{l}-{i}.webp'), quality=82)
    shutil.rmtree(d, True)
with cf.ThreadPoolExecutor(2) as ex: list(ex.map(run, todo))
print('peek slides', len(need), 'made now', sum(map(len, todo.values())), 'bytes', sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT)))
