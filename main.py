"""Shiba barista pouring latte art — original PIL illustration, 1024x1024."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter
S=2; W=1024; INK=(66,42,30)
class C:
    def __init__(self):
        self.im=Image.new("RGB",(W*S,W*S),(250,236,214)); self.d=ImageDraw.Draw(self.im,"RGBA")
    def p(self,pts): return [(x*S,y*S) for x,y in pts]
    def box(self,b): return [v*S for v in b]
    def ell(self,b,fill,outline=None,w=5): self.d.ellipse(self.box(b),fill=fill,outline=outline,width=int(w*S) if outline else 1)
    def poly(self,pts,fill,outline=None,w=5):
        self.d.polygon(self.p(pts),fill=fill)
        if outline: self.d.line(self.p(pts+[pts[0]]),fill=outline,width=int(w*S),joint="curve")
    def line(self,pts,fill,w=6):
        self.d.line(self.p(pts),fill=fill,width=int(w*S),joint="curve")
        for x,y in (pts[0],pts[-1]): self.ell([x-w/2,y-w/2,x+w/2,y+w/2],fill)
    def rrect(self,b,r,fill,outline=None,w=5): self.d.rounded_rectangle(self.box(b),radius=r*S,fill=fill,outline=outline,width=int(w*S) if outline else 1)
    def arc(self,b,a0,a1,fill,w=6): self.d.arc(self.box(b),a0,a1,fill=fill,width=int(w*S))
    def shadow(self,b,alpha=70):
        sh=Image.new("RGBA",self.im.size,(0,0,0,0)); ImageDraw.Draw(sh).ellipse(self.box(b),fill=(90,55,30,alpha))
        sh=sh.filter(ImageFilter.GaussianBlur(9*S))
        self.im=Image.alpha_composite(self.im.convert("RGBA"),sh).convert("RGB"); self.d=ImageDraw.Draw(self.im,"RGBA")

def bean(c,x,y,ang=0.7,s=1.0):
    pts=[]
    for i in range(25):
        t=i/24*2*math.pi; rx,ry=math.cos(t)*20*s,math.sin(t)*27*s
        pts.append((x+rx*math.cos(ang)-ry*math.sin(ang), y+rx*math.sin(ang)+ry*math.cos(ang)))
    c.poly(pts,(122,72,40),INK,4)
    c.line([(x-math.sin(ang)*22*s,y+math.cos(ang)*22*s),(x+math.sin(ang)*22*s,y-math.cos(ang)*22*s)],(80,45,25),5)

def steam(c,x,y,s=1.0):
    pts=[(x+22*s*math.sin(t*2.4), y-t*95*s) for t in [i/20 for i in range(21)]]
    c.line(pts,(198,216,224,200),int(9*s))

def heart(c,cx,cy,s,col=(255,244,220)):
    pts=[]
    for i in range(61):
        t=i/60*2*math.pi
        hx=16*math.sin(t)**3; hy=13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
        pts.append((cx+hx*s, cy-hy*s))
    c.poly(pts,col)

def main():
    random.seed(5); c=C(); d=c.d
    for y in range(W):
        t=y/W; d.line([(0,y*S),(W*S,y*S)],fill=(int(252-20*t),int(238-30*t),int(216-38*t)),width=S)
    # cafe wall: shelves with cups/jars, menu board shapes only (no lettering)
    c.rrect([60,70,360,300],18,(74,92,86),INK,8)
    for i,yy in enumerate([120,175,230]):
        c.rrect([95,yy,325-40*(i%2),yy+16],8,(255,244,220))
    c.ell([250,92,300,142],(255,205,80),INK,4); heart(c,275,120,1.15,(208,90,70))
    c.rrect([690,80,970,105],10,(150,96,58),INK,5)
    for x,col in [(720,(214,90,80)),(800,(96,160,180)),(880,(240,190,90))]:
        c.rrect([x,28,x+52,82],10,col,INK,5); c.arc([x+42,38,x+78,72],270,90,INK,6)
    c.rrect([700,150,965,175],10,(150,96,58),INK,5)
    for x in [725,805,885]:
        c.rrect([x,95,x+55,152],12,(196,140,90,220),INK,5); bean(c,x+27,124,0.6,0.55)
    # pendant lamps
    for x in [180,512,845]:
        c.line([(x,0),(x,105)],INK,6); c.poly([(x-62,165),(x+62,165),(x+28,100),(x-28,100)],(64,110,105),INK,6)
        c.ell([x-20,152,x+20,190],(255,214,110),INK,4)
        c.poly([(x-70,185),(x+70,185),(x+150,430),(x-150,430)],(255,226,150,55))
    # counter
    c.poly([(0,760),(1024,760),(1024,1024),(0,1024)],(146,92,58))
    c.rrect([-10,728,1034,792],16,(196,138,88),INK,7)
    for x in range(60,1024,120): c.line([(x,800),(x,1024)],(122,74,44),6)
    c.shadow([300,900,800,985],70)

    # ===== SHIBA behind counter, leaning in, laser-focused =====
    fur=(226,140,70); dark=(178,96,44); cream=(255,240,218)
    # curled tail peeking right
    c.arc([700,470,860,640],300,190,fur,52); c.arc([700,470,860,640],300,190,INK,4)
    c.ell([742,452,822,532],cream,INK,6)
    # body + apron
    c.ell([300,520,700,830],fur,INK,8)
    c.poly([(385,585),(620,585),(665,830),(345,830)],(64,110,105),INK,7)
    c.rrect([445,690,565,790],16,(52,92,88),INK,5)
    heart(c,505,738,1.5,(255,205,80))
    c.line([(400,590),(455,520)],(64,110,105),20); c.line([(610,590),(555,520)],(64,110,105),20)
    # neckerchief
    c.poly([(420,545),(590,545),(505,640)],(208,72,70),INK,6)
    # ears (pointy shiba)
    c.poly([(345,345),(330,170),(475,270)],fur,INK,8)
    c.poly([(660,345),(680,170),(535,270)],fur,INK,8)
    c.poly([(368,315),(362,225),(440,275)],(248,178,160))
    c.poly([(640,315),(648,225),(570,275)],(248,178,160))
    # head
    c.ell([325,255,685,600],fur,INK,8)
    # cream cheeks/muzzle (shiba urajiro)
    c.ell([360,400,650,600],cream)
    c.ell([420,300,590,455],(240,175,105))
    # barista cap
    c.poly([(350,300),(505,205),(665,300),(620,345),(395,345)],(64,110,105),INK,7)
    c.rrect([335,325,680,372],22,(52,92,88),INK,6)
    c.ell([478,238,535,292],(255,244,220),INK,4); bean(c,506,265,0.5,0.62)
    # focused eyes looking down at cup + determined brows
    for cx in [435,575]:
        c.ell([cx-46,392,cx+46,486],(255,255,255),INK,6)
        c.ell([cx-24,428,cx+24,486],(70,42,26),INK,4)
        c.ell([cx-13,440,cx+13,478],(28,20,18)); c.ell([cx-8,444,cx+4,458],(255,255,255))
        c.line([(cx-48,378),(cx+42,398)],INK,10)
    # nose, tiny tongue of concentration, mouth
    c.ell([472,492,538,540],(52,36,34),INK,5); c.ell([488,500,512,516],(255,255,255,220))
    c.arc([455,528,505,568],15,145,INK,6); c.arc([505,528,555,568],35,165,INK,6)
    c.ell([540,540,582,592],(240,130,145),INK,5); c.line([(561,548),(561,580)],(200,90,105),4)
    # cheek blush + whisker dots
    c.ell([368,492,428,528],(244,160,130,170)); c.ell([585,492,645,528],(244,160,130,170))

    # left paw steadying saucer, right paw pouring
    c.line([(360,680),(285,790),(300,855)],fur,52)
    c.ell([258,822,348,902],cream,INK,7)
    c.line([(640,660),(745,600),(800,520)],fur,52)
    c.ell([762,478,852,568],cream,INK,7)

    # milk pitcher tilted in right paw
    c.poly([(700,360),(845,300),(890,445),(750,510)],(196,208,216),INK,8)
    c.poly([(700,360),(845,300),(862,355),(718,420)],(228,238,244))
    c.poly([(700,360),(655,395),(705,435)],(196,208,216),INK,7)  # spout
    c.arc([835,330,935,475],270,95,INK,13)                        # handle
    c.ell([712,352,838,408],(255,250,240),INK,5)                  # milk surface

    # ===== THE CUP: huge foreground, latte heart forming =====
    c.ell([330,838,760,965],(240,248,250),INK,7)   # saucer
    c.ell([385,855,705,940],(214,228,236))
    c.poly([(395,700),(700,700),(665,905),(430,905)],(214,90,80),INK,8)
    c.poly([(395,700),(700,700),(692,765),(404,765)],(232,116,102))
    handle=[(688+88*math.sin(t), 795-62*math.cos(t)) for t in [i/16*math.pi for i in range(17)]]
    c.line(handle,(196,72,64),26); c.line(handle,INK,3)  # handle, attached both ends
    c.ell([395,655,700,750],(255,250,240),INK,8)    # rim
    c.ell([420,672,675,735],(150,92,52))            # coffee
    heart(c,548,706,3.1)                            # latte heart
    c.arc([452,682,645,730],200,330,(255,244,220),7)
    # milk stream pitcher -> heart, with splash ripples
    c.line([(688,405),(640,540),(575,672)],(255,250,240),13)
    c.line([(688,405),(640,540),(575,672)],(230,215,195),4)
    for r in [16,30,46]: c.ell([548-r,700-r//3,548+r,700+r//3],None,(255,244,220,200),4)
    steam(c,445,655,0.75); steam(c,650,650,0.6)
    # scattered beans + spoon + croissant plate left
    bean(c,205,905,0.6); bean(c,265,945,1.4,0.85); bean(c,835,920,0.9); bean(c,895,875,0.2,0.8)
    c.ell([70,845,270,935],(240,248,250),INK,6)
    c.arc([95,838,245,945],180,360,(222,158,84),44); c.arc([95,838,245,945],180,360,INK,4)
    for x in [125,170,215]: c.line([(x,862),(x-8,905)],(178,110,52),8)
    c.line([(790,955),(905,925)],(170,182,192),13); c.ell([885,905,945,945],(196,208,216),INK,5)
    # sparkles of craft
    for x,y in [(300,600),(760,640),(905,560)]:
        c.poly([(x,y-24),(x+7,y-7),(x+24,y),(x+7,y+7),(x,y+24),(x-7,y+7),(x-24,y),(x-7,y-7)],(255,205,80),INK,3)

    out=c.im.resize((W,W),Image.LANCZOS)
    os.makedirs("/output",exist_ok=True); out.save("/output/entry.png",optimize=True)

if __name__=="__main__": main()
