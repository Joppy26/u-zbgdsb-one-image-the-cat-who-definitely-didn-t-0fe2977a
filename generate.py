#!/usr/bin/env python3
"""Procedurally draw entry.png (run locally; grader only copies the PNG)."""
from PIL import Image, ImageDraw, ImageFont
import math, os, random

S = 2  # supersample
W = 1024 * S
img = Image.new("RGB", (W, W), (246, 231, 205))
d = ImageDraw.Draw(img, "RGBA")
def sc(v): return int(v * S)
def box(x0,y0,x1,y1): return [sc(x0),sc(y0),sc(x1),sc(y1)]
def rr(x0,y0,x1,y1,r,fill,outline=None,width=1):
    d.rounded_rectangle(box(x0,y0,x1,y1), radius=sc(r), fill=fill,
                        outline=outline, width=sc(width) if outline else 1)
def ell(x0,y0,x1,y1,fill,outline=None,width=1):
    d.ellipse(box(x0,y0,x1,y1), fill=fill, outline=outline,
              width=sc(width) if outline else 1)
def poly(pts,fill,outline=None,width=1):
    d.polygon([(sc(x),sc(y)) for x,y in pts], fill=fill, outline=outline)
    if outline:
        d.line([(sc(x),sc(y)) for x,y in pts]+[(sc(pts[0][0]),sc(pts[0][1]))],
               fill=outline, width=sc(width), joint="curve")
def line(pts,fill,width=4):
    d.line([(sc(x),sc(y)) for x,y in pts], fill=fill, width=sc(width), joint="curve")
def arc(x0,y0,x1,y1,a0,a1,fill,width=4):
    d.arc(box(x0,y0,x1,y1), a0, a1, fill=fill, width=sc(width))

INK=(62,44,38)
# wall + floor
d.rectangle(box(0,0,1024,700), fill=(246,231,205))
d.rectangle(box(0,700,1024,1024), fill=(178,116,72))
for y in range(740,1024,58):
    line([(0,y),(1024,y)],(150,92,54),3)
for x,y in [(150,760),(520,820),(880,760),(300,930),(760,950)]:
    line([(x,y),(x,y+52)],(150,92,54),3)
line([(0,700),(1024,700)],(214,178,132),10)
# rug
ell(70,790,960,990,(214,96,84))
ell(115,815,915,968,(232,140,112))
ell(170,842,860,942,(245,190,145))

# crooked picture (someone bumped it)
for dx,dy in [(0,0)]:
    poly([(92,92),(330,70),(342,250),(104,272)],(255,250,238),INK,5)
    poly([(112,112),(312,94),(320,232),(122,250)],(168,205,220))
    ell(235,118,292,175,(250,205,92))
    poly([(122,250),(205,168),(262,222),(292,196),(320,232)],(96,150,110))

# ---- SOFA (left / centre) ----
# shadow
ell(60,760,740,845,(0,0,0,55))
# legs
for x in (130,610):
    rr(x,742,x+34,800,8,(92,58,40))
# back
rr(78,330,700,640,58,(38,128,128),INK,6)
rr(104,356,674,560,44,(52,150,148))
# back cushions
rr(126,378,392,585,36,(72,170,164),INK,5)
rr(404,378,652,585,36,(72,170,164),INK,5)
# seat cushions
rr(126,568,398,690,30,(92,188,180),INK,5)
rr(404,568,652,690,30,(92,188,180),INK,5)
# arms
rr(58,500,168,745,48,(32,112,114),INK,6)
rr(618,500,726,745,48,(32,112,114),INK,6)
ell(66,492,160,565,(52,150,148),INK,5)
ell(626,492,718,565,(52,150,148),INK,5)
rr(150,672,640,750,24,(38,128,128),INK,5)

# ---- THE EVIDENCE: shredded right cushion ----
# dark tear hole
poly([(452,420),(540,398),(612,442),(598,540),(520,575),(455,532),(438,470)],
     (44,52,54),INK,5)
# stuffing bursting out
for cx,cy,r in [(480,455,42),(535,440,50),(575,485,44),(505,515,48),(555,530,38),(462,505,32)]:
    ell(cx-r,cy-r*0.8,cx+r,cy+r*0.8,(255,248,228),INK,4)
for cx,cy,r in [(512,468,26),(560,500,24),(488,528,20)]:
    ell(cx-r,cy-r*0.75,cx+r,cy+r*0.75,(255,255,246))
# torn flaps
poly([(452,420),(505,462),(458,505),(438,462)],(72,170,164),INK,5)
poly([(612,442),(560,478),(600,535),(598,540)],(72,170,164),INK,5)
poly([(455,532),(520,512),(545,572),(500,578)],(60,155,150),INK,5)
# claw-scratch groups: 3 short curved parallel gouges each (bright, readable)
def claw_group(x,y,ang=0.85,length=120,gap=26):
    for k in (-1,0,1):
        ox,oy = math.cos(ang+math.pi/2)*gap*k, math.sin(ang+math.pi/2)*gap*k
        pts=[]
        for t in range(11):
            f=t/10
            bend=math.sin(f*math.pi)*16
            pts.append((x+ox+math.cos(ang)*length*f+math.cos(ang+math.pi/2)*bend,
                        y+oy+math.sin(ang)*length*f+math.sin(ang+math.pi/2)*bend))
        line(pts,(38,90,92),13)
        line(pts,(255,244,214),7)
claw_group(452,398,0.95,150)
claw_group(540,540,0.35,110)
claw_group(438,596,0.30,130)
claw_group(196,418,0.95,130)
claw_group(150,600,0.30,105)
# loose threads
for pts in [[(470,560),(455,600),(472,632)],[(560,565),(575,605),(558,638)],
            [(610,500),(642,520),(638,552)]]:
    line(pts,(255,244,214),5)
# orange fur tufts on sofa + a trail across floor to the cat
random.seed(26)
def tuft(cx,cy,s=16,col=(244,145,52)):
    for a in (-0.9,-0.45,0,0.45,0.9):
        line([(cx,cy),(cx+math.sin(a)*s,cy-math.cos(a)*s)],col,5)
for cx,cy in [(455,600),(590,615),(640,575),(205,600),(350,640)]:
    tuft(cx,cy,18)
for cx,cy in [(665,800),(705,838),(742,812),(690,880),(760,885)]:
    tuft(cx,cy,15)
# fallen stuffing on floor
for cx,cy,r in [(610,790,26),(655,822,20),(560,830,18)]:
    ell(cx-r,cy-r*0.7,cx+r,cy+r*0.7,(255,248,228),INK,4)

# ---- CAT (right, sitting beside sofa, total innocence) ----
# shadow + tail curling round front
ell(700,880,985,965,(0,0,0,55))
arc(690,800,960,965,300,140,(244,145,52),46)
arc(690,800,960,965,300,140,INK,3)
for a in range(0,5):
    x=735+a*48; line([(x,918-a*4),(x+12,950-a*4)],(196,96,34),10)
# body
ell(712,585,962,935,(248,158,62),INK,6)
ell(772,665,902,920,(255,238,214))          # cream chest/belly
# haunches
ell(700,770,800,930,(240,140,48),INK,5)
ell(880,770,975,930,(240,140,48),INK,5)
# front legs + paws
rr(782,745,832,918,24,(248,158,62),INK,5)
rr(845,745,895,918,24,(248,158,62),INK,5)
ell(768,892,845,940,(255,238,214),INK,5)
ell(832,892,910,940,(255,238,214),INK,5)
for x in (792,816,856,880):
    line([(x,908),(x,928)],INK,4)
# raised paw: the "wasn't me" shrug (left paw up, stuffing stuck to it!)
line([(742,690),(672,600)],(248,158,62),52)
line([(742,690),(672,600)],INK,3)
ell(618,520,706,612,(255,238,214),INK,6)
for x in (640,662,684):
    line([(x,536),(x,562)],INK,5)
for cx,cy,r in [(642,600,20),(666,612,24),(690,598,18)]:  # stuffing stuck to raised paw
    ell(cx-r,cy-r*0.8,cx+r,cy+r*0.8,(255,248,228),INK,4)
# body stripes
for pts in [[(726,660),(772,678)],[(722,712),(766,728)],[(948,660),(904,678)],[(952,712),(910,728)]]:
    line(pts,(196,96,34),11)
# ears
poly([(742,430),(728,322),(828,378)],(248,158,62),INK,6)
poly([(932,430),(946,322),(846,378)],(248,158,62),INK,6)
poly([(756,408),(750,352),(806,384)],(250,170,180))
poly([(918,408),(924,352),(868,384)],(250,170,180))
# head
ell(718,368,956,640,(252,168,72),INK,6)
ell(772,500,902,632,(255,238,214))          # muzzle
for pts in [[(800,388),(800,428)],[(837,380),(837,424)],[(874,388),(874,428)]]:
    line(pts,(196,96,34),11)
# HUGE innocent eyes, glancing sideways at the cushion
for cx in (788,886):
    ell(cx-44,448,cx+44,548,(255,255,255),INK,6)
    ell(cx-34,472,cx+14,534,(52,38,34))     # pupil shifted left, toward sofa
    ell(cx-26,478,cx-4,502,(255,255,255))
    ell(cx-8,512,cx+6,528,(255,255,255))
# raised brows (high, worried-innocent)
arc(742,404,834,462,205,335,INK,7)
arc(840,404,932,462,205,335,INK,7)
# nose + tiny 'o' mouth + cheeks + whiskers
poly([(824,540),(850,540),(837,558)],(232,110,130),INK,4)
ell(824,566,850,592,(120,62,52),INK,4)
ell(726,528,782,570,(250,150,140,170))
ell(892,528,948,570,(250,150,140,170))
for pts in [[(770,545),(690,528)],[(770,562),(694,566)],[(904,545),(982,528)],[(904,562),(980,566)]]:
    line(pts,(120,96,84),4)
# tilted halo, because obviously an angel
arc(768,272,906,336,0,360,(250,196,64),16)
arc(768,272,906,336,0,360,(196,140,30),3)

# speech bubble
rr(548,86,978,196,44,(255,255,255),INK,6)
poly([(820,192),(872,192),(848,248)],(255,255,255),INK,5)
d.rectangle(box(824,182,868,200), fill=(255,255,255))
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sc(64))
except Exception:
    font = ImageFont.load_default()
d.text((sc(763),sc(141)), "wasn't me.", font=font, fill=INK, anchor="mm")

img = img.resize((1024,1024), Image.LANCZOS)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, os.path.getsize(out))
