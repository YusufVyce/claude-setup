import sys,json
from PIL import Image,ImageDraw
N=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2] else list(json.load(open('animdata.json'))); c=6
for q in range(0,len(N),24):
    S=Image.new('RGB',(c*340,4*252)); d=ImageDraw.Draw(S)
    for i,n in enumerate(N[q:q+24]): S.paste(Image.open('previews/rails/%s.png'%n).convert('RGB').resize((340,252)),(i%c*340,i//c*252)); d.text((i%c*340+5,i//c*252+4),n)
    S.save('previews/%s_%d.png'%(sys.argv[1],q//24+1))
