import cv2, numpy as np, sys, os
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'
logo=Image.open('/home/claude/iron-week-cativa/public/assets/img/brand/logo-h-white.png').convert('RGBA')
tpl0=np.array(logo.split()[-1])  # alpha como máscara branca
def find(img):
    g=cv2.cvtColor(np.array(img.convert('RGB')),cv2.COLOR_RGB2GRAY)
    _,g2=cv2.threshold(g,200,255,cv2.THRESH_BINARY)
    best=(0,None)
    W=g.shape[1]
    for wpx in range(int(W*0.08),int(W*0.6),max(2,int(W*0.006))):
        t=cv2.resize(tpl0,(wpx,max(4,int(wpx*tpl0.shape[0]/tpl0.shape[1]))))
        if t.shape[0]>=g.shape[0] or t.shape[1]>=g.shape[1]: continue
        r=cv2.matchTemplate(g2,t,cv2.TM_CCOEFF_NORMED); _,mv,_,ml=cv2.minMaxLoc(r)
        if mv>best[0]: best=(mv,(ml[0],ml[1],t.shape[1],t.shape[0]))
    return best
def process(src,dst):
    im=Image.open(src).convert('RGB'); score,box=find(im)
    if not box or score<0.45: print('SEM LOGO',os.path.basename(src),round(score,2)); return None
    x,y,w,h=box; size=int(h*0.62); font=ImageFont.truetype(F,size); bb=font.getbbox('®')
    d=ImageDraw.Draw(im); d.text((x+w+int(h*0.12)-bb[0],y-bb[1]),'®',font=font,fill=(255,255,255))
    im.save(dst,quality=92); print('OK',os.path.basename(src),round(score,2),box); return box
if __name__=='__main__':
    for s in sys.argv[2:]: process(s,os.path.join(sys.argv[1],os.path.basename(s).rsplit('.',1)[0].replace(' ','_')+'-r.jpg'))
