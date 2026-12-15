# py qasheet.py out.png tags N1,N2.. cols
import sys
from PIL import Image, ImageDraw
o, tags, N, c = sys.argv[1], sys.argv[2], sys.argv[3].split(','), int(sys.argv[4]); s = 460; I = [(n, t) for n in N for t in tags]
S = Image.new('RGB', (c * s, -(-len(I) // c) * s)); d = ImageDraw.Draw(S)
for i, (n, t) in enumerate(I): S.paste(Image.open('previews/qa/%s_%s.png' % (n, t)).convert('RGB').resize((s, s)), ((i % c) * s, i // c * s)); d.text(((i % c) * s + 6, i // c * s + 6), n, fill=(255, 255, 255))
S.save(o)
