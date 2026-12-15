import glob, os
from PIL import Image, ImageDraw
P = 'previews/frames/'; import json; R = json.load(open('stats.json')); N = list(R); W = min(8, len(N)); H = -(-len(N) // 8)
fs = []
for f in range(24):
    S = Image.new('RGB', (W * 190, H * 190))
    for i, n in enumerate(N): S.paste(Image.open(P + '%s_%02d.png' % (n, f)).convert('RGB').resize((190, 190)), ((i % 8) * 190, (i // 8) * 190))
    fs.append(S)
pal = fs[0].quantize(128); fs = [f.quantize(palette=pal, dither=0) for f in fs]
fs[0].save('previews/animated.gif', save_all=True, append_images=fs[1:], duration=160, loop=0)
a = Image.open(P + N[0] + '_00.png')
# two-pose check sheet
S = Image.new('RGB', (W * 300, H * 150))
for i, n in enumerate(N):
    for j, f in enumerate((0, 4)): S.paste(Image.open(P + '%s_%02d.png' % (n, f)).convert('RGB').resize((150, 150)), (((i % 8) * 2 + j) * 150, (i // 8) * 150))
S.save('previews/poses.png'); print(os.path.getsize('previews/animated.gif') // 1024, 'KB')
