import sys
from PIL import Image
N=sys.argv[2].split(','); c=int(sys.argv[3]); P='previews/frames/'
S=Image.new('RGB',(c*400,((len(N)+c-1)//c)*400))
for i,n in enumerate(N): S.paste(Image.open(P+n+'_05.png').convert('RGB').resize((400,400)),((i%c)*400,(i//c)*400))
S.save(sys.argv[1])
