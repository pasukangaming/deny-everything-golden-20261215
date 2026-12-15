#!/usr/bin/env python3
"""Deny Everything: golden retriever in exploded sofa cushion. Pillow, 2x render."""
import math, random
from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024 * S
random.seed(42)
img = Image.new("RGB", (W, H), (247, 232, 205))
d = ImageDraw.Draw(img, "RGBA")

def sc(v): return int(v * S)
def box(x0,y0,x1,y1): return [sc(x0),sc(y0),sc(x1),sc(y1)]
def ell(x0,y0,x1,y1,**k): d.ellipse(box(x0,y0,x1,y1), **k)
def rrect(x0,y0,x1,y1,r,**k): d.rounded_rectangle(box(x0,y0,x1,y1), radius=sc(r), **k)
def poly(pts,**k): d.polygon([(sc(x),sc(y)) for x,y in pts], **k)
def line(pts,w=6,**k): d.line([(sc(x),sc(y)) for x,y in pts], width=sc(w), joint="curve", **k)
def arc(x0,y0,x1,y1,a0,a1,w=6,**k): d.arc(box(x0,y0,x1,y1), a0,a1, width=sc(w), **k)

INK=(58,38,28)
# wall + floor
d.rectangle(box(0,0,1024,760), fill=(247,232,205))
d.rectangle(box(0,760,1024,1024), fill=(196,145,102))
for x in range(-100,1100,140):
    line([(x,1024),(x+180,760)],3,fill=(170,118,78,120))
line([(0,760),(1024,760)],5,fill=(150,102,66))
# picture frame tilted (collateral damage)
# draw rotated via polygon approx
poly([(92,92),(300,70),(312,238),(104,262)], fill=(255,250,235), outline=INK, width=sc(7))
poly([(118,116),(278,98),(286,216),(128,236)], fill=(174,214,222))
ell(150,130,205,185, fill=(250,205,90))  # sun in picture
poly([(128,236),(200,170),(250,220),(286,190),(286,216)], fill=(120,170,120))
line([(92,92),(150,30)],4,fill=INK)  # hanging crooked wire
# wall clock knocked crooked (collateral), hands at chaos o'clock
ell(838,78,958,198, fill=(255,250,235), outline=INK, width=sc(7))
for ang in range(0,360,30):
    x1=898+42*math.cos(math.radians(ang)); y1=138+42*math.sin(math.radians(ang))
    x2=898+50*math.cos(math.radians(ang)); y2=138+50*math.sin(math.radians(ang))
    line([(x1,y1),(x2,y2)],4,fill=INK)
line([(898,138),(870,108)],7,fill=INK)
line([(898,138),(935,150)],5,fill=(190,55,55))
ell(890,130,906,146, fill=INK)

# rug
ell(70,820,954,1005, fill=(178,84,74), outline=(130,55,50), width=sc(5))
ell(150,855,874,975, outline=(240,205,160), width=sc(4))

# SOFA (teal) back + arms + base
rrect(95,365,929,720,55, fill=(47,128,128), outline=INK, width=sc(7))
# back cushions seams
line([(375,385),(375,610)],5,fill=(32,95,98))
line([(650,385),(650,610)],5,fill=(32,95,98))
for cx in (235,512,790):
    ell(cx-10,485,cx+10,505, fill=(32,95,98))
# seat base
rrect(95,610,929,800,40, fill=(58,145,143), outline=INK, width=sc(7))
# arms
rrect(70,500,205,800,55, fill=(40,115,118), outline=INK, width=sc(7))
rrect(819,500,954,800,55, fill=(40,115,118), outline=INK, width=sc(7))
# legs
for x in (140,850):
    poly([(x,795),(x+38,795),(x+30,855),(x+6,855)], fill=(90,58,38), outline=INK, width=sc(4))

# exploded center cushion: burst shell flaps kicked UP behind dog, jagged torn edges
# left flap standing up, white stuffing side out
poly([(330,720),(285,545),(330,495),(368,560),(402,505),(432,575),(455,720)],
     fill=(232,120,95), outline=INK, width=sc(7))
poly([(345,700),(318,565),(352,540),(382,590),(408,550),(430,700)],
     fill=(252,240,220), outline=(190,150,120), width=sc(3))
# right flap
poly([(570,720),(592,575),(622,505),(656,560),(694,495),(740,545),(695,720)],
     fill=(232,120,95), outline=INK, width=sc(7))
poly([(595,700),(615,550),(642,590),(672,540),(706,565),(680,700)],
     fill=(252,240,220), outline=(190,150,120), width=sc(3))
# burst seam stitches dangling from flaps
for x0,y0 in [(355,500),(410,515),(625,510),(675,500)]:
    line([(x0,y0),(x0-14,y0+34)],4,fill=(160,60,45))
    line([(x0-14,y0+34),(x0+2,y0+52)],4,fill=(160,60,45))
# intact side cushions peeking (contrast: only HIS cushion exploded)
rrect(205,605,330,715,28, fill=(240,145,105), outline=INK, width=sc(5))
rrect(695,605,820,715,28, fill=(240,145,105), outline=INK, width=sc(5))
# torn fabric scraps in air / on floor
for pts in [[(248,392),(288,368),(302,398),(272,420),(250,412)],[(752,338),(798,330),(810,368),(772,382),(750,365)],
            [(172,648),(218,632),(232,662),(196,682),(175,670)],[(808,648),(852,640),(862,672),(826,688),(806,672)],
            [(415,862),(462,848),(475,878),(438,892),(418,882)],[(598,908),(645,895),(655,922),(618,935),(600,925)]]:
    poly(pts, fill=(232,120,95), outline=INK, width=sc(4))
    cx=sum(p[0] for p in pts)/len(pts); cy=sum(p[1] for p in pts)/len(pts)
    line([(cx-14,cy),(cx+14,cy-4)],3,fill=(160,60,45))

def fluff(cx,cy,r,alpha=255):
    # irregular stuffing clump: many small overlapping lobes, not bubbles
    rng = random.Random(int(cx*7+cy*13+r))
    lobes=[(0,0,0.85)]
    for _ in range(9):
        a=rng.uniform(0,6.28); dist=rng.uniform(0.35,0.95)
        lobes.append((math.cos(a)*dist, math.sin(a)*dist*0.72, rng.uniform(0.38,0.62)))
    # soft lobes: fill pass first so internal outlines don't scribble
    for dx,dy,rr in lobes:
        ell(cx+dx*r-rr*r, cy+dy*r-rr*r*0.82, cx+dx*r+rr*r, cy+dy*r+rr*r*0.82,
            fill=(255,252,244,alpha))
    for dx,dy,rr in lobes[1:5]:
        arc(cx+dx*r-rr*r, cy+dy*r-rr*r*0.82, cx+dx*r+rr*r, cy+dy*r+rr*r*0.82,
            rng.uniform(0,180), rng.uniform(200,300), 2, fill=(218,203,182,alpha))

# fluff drifts on sofa + floor (behind dog some)
for cx,cy,r in [(250,730,55),(780,735,60),(360,760,48),(670,765,50),(180,850,52),(850,860,58),(512,880,70),(330,905,55),(700,915,60)]:
    fluff(cx,cy,r)

# ===== GOLDEN RETRIEVER sitting proudly center =====
GOLD=(232,170,82); GOLD_D=(198,128,52); CREAM=(252,224,170)
# tail: curved feather plume sweeping up-right, tapered point
poly([(620,740),(665,665),(730,615),(800,600),(835,625),(790,665),(715,715),(650,755)],
     fill=GOLD, outline=INK, width=sc(6))
for i in range(5):
    line([(650+i*30,725-i*18),(705+i*26,675-i*14)],4,fill=GOLD_D)
# haunches wide
ell(335,585,525,780, fill=GOLD, outline=INK, width=sc(7))
ell(500,585,690,780, fill=GOLD, outline=INK, width=sc(7))
# body chest upright proud, tapered (not a rectangle)
poly([(395,765),(405,540),(440,440),(475,400),(550,400),(585,440),(620,540),(630,765)], fill=GOLD, outline=INK, width=sc(7))
# cream chest bib
poly([(455,765),(462,520),(512,450),(562,520),(570,765)], fill=CREAM)
for i in range(6):
    yy=525+i*38
    line([(478,yy),(512,yy+22),(546,yy)],4,fill=(225,185,120))
# front legs straight, paws planted in fluff (very proper)
rrect(442,630,502,785,26, fill=GOLD, outline=INK, width=sc(6))
rrect(522,630,582,785,26, fill=GOLD, outline=INK, width=sc(6))
ell(430,760,515,805, fill=CREAM, outline=INK, width=sc(6))
ell(510,760,595,805, fill=CREAM, outline=INK, width=sc(6))
for x in (460,485,540,565):
    line([(x,772),(x,792)],4,fill=INK)
# one paw raised? No—both planted, denial is calmer. Collar red, tag
arc(440,405,585,490,15,165,16,fill=(190,55,55))
ell(495,462,530,497, fill=(250,205,80), outline=INK, width=sc(4))

# head
# ears long golden, slightly out
poly([(425,285),(370,300),(365,455),(410,500),(455,455),(450,330)], fill=GOLD_D, outline=INK, width=sc(7))
poly([(600,285),(655,300),(660,455),(615,500),(570,455),(575,330)], fill=GOLD_D, outline=INK, width=sc(7))
for i in range(4):
    line([(400+i*12,340),(395+i*12,450)],4,fill=(165,100,40))
    line([(625-i*12,340),(630-i*12,450)],4,fill=(165,100,40))
ell(405,225,620,475, fill=GOLD, outline=INK, width=sc(7))
# forehead cream blaze
poly([(485,235),(540,235),(530,330),(495,330)], fill=(246,200,125))
# muzzle
ell(450,360,575,475, fill=CREAM, outline=INK, width=sc(5))
# nose
ell(485,368,540,410, fill=(45,32,30), outline=INK, width=sc(4))
ell(498,376,518,390, fill=(255,255,255,200))
# mouth: tiny flat innocent line, slight downturn denial
line([(512,410),(512,432)],5,fill=INK)
arc(478,415,512,445,20,110,5,fill=INK)
arc(512,415,546,445,70,160,5,fill=INK)
# eyes: big, looking sideways up-left (who, me?) whites + pupils offset
for cx in (462,563):
    ell(cx-30,300,cx+30,350, fill=(255,255,255), outline=INK, width=sc(5))
    ell(cx-27,306,cx+1,340, fill=(45,32,30))  # pupils hard left: who, me?
    ell(cx-21,310,cx-11,322, fill=(255,255,255))
# raised innocent brows
arc(425,272,500,305,190,335,7,fill=INK)
arc(525,272,600,305,205,350,7,fill=INK)
# cheek blush faint
ell(420,375,465,400, fill=(240,150,120,110))
ell(560,375,605,400, fill=(240,150,120,110))

# fluff ON dog: on head, ear, nose, shoulder — evidence
fluff(512,222,30)
fluff(385,320,24)
fluff(640,430,26)
fluff(575,395,16)  # near muzzle
# airborne fluff everywhere
for cx,cy,r in [(210,300,34),(820,260,38),(300,180,28),(730,150,30),(150,520,36),(880,540,34),
                (250,430,24),(790,420,26),(640,300,20),(360,300,18),(120,700,30),(905,700,28),
                (450,130,22),(600,110,26)]:
    fluff(cx,cy,r)
# small bits
random.seed(7)
for _ in range(46):
    # bits concentrated around the blast radius, not polka-dotting the sofa
    x=512+random.gauss(0,250); y=560+random.gauss(0,230)
    x=max(50,min(974,x)); y=max(80,min(960,y))
    r=random.uniform(4,10)
    ell(x-r,y-r*0.7,x+r,y+r*0.7, fill=(255,252,244,230), outline=(215,200,180,200), width=sc(2))
# burst seam zigzag on cushion remnant under dog
pts=[]
for i in range(9):
    pts.append((400+i*28, 745 + (18 if i%2 else -6)))
line(pts,6,fill=(160,60,45))

# speech bubble small: "?" only — denial
# (keep minimal, editorial)
ell(680,95,790,185, fill=(255,255,255), outline=INK, width=sc(5))
poly([(700,175),(665,225),(725,180)], fill=(255,255,255), outline=INK, width=sc(5))
line([(700,175),(725,180)],8,fill=(255,255,255))
try:
    font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sc(58))
except Exception:
    font=ImageFont.load_default()
d.text((sc(718),sc(108)), "?", font=font, fill=INK)

img = img.resize((1024,1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved entry.png")
