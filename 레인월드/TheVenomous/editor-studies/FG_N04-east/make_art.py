"""Original N04 prop silhouettes in editor tile coordinates. No external image inputs."""
from pathlib import Path
from math import sin, cos, pi, hypot
import random, shutil
from PIL import Image, ImageDraw
root=Path(__file__).resolve().parent
assets=root/'assets'
assets.mkdir(exist_ok=True)
rng=random.Random(4013)
entries=[]
layouts=[]
class Layer:
    def __init__(self,name,box,depth,repeat):
        self.name=name
        self.x,self.y,self.w,self.h=box
        self.im=Image.new('RGB',(self.w*10,self.h*10),'white')
        self.d=ImageDraw.Draw(self.im)
        self.depth=depth
        self.repeat=repeat
    def xy(self,p):return (round((p[0]-self.x)*10),round((p[1]-self.y)*10))
    def poly(self,points,cut=False):self.d.polygon([self.xy(p) for p in points],fill='white' if cut else 'black')
    def line(self,points,t=.20,cut=False):self.d.line([self.xy(p) for p in points],fill='white' if cut else 'black',width=max(1,round(t*10)),joint='curve')
    def oval(self,x,y,w,h,cut=False):
        self.d.ellipse((self.xy((x-w,y-h)),self.xy((x+w,y+h))),fill='white' if cut else 'black')
    def save(self):
        target=assets/(self.name+'.png');self.im.save(target)
        entries.append(f'[#nm:"{self.name}", #tp:"standard", #colorTreatment:"bevel", #bevel:2, #sz:point({self.w//2},{self.h//2}), #repeatL:[{self.repeat}], #tags:[], #layerExceptions:[], #notes:[]]')
        layouts.append(f" {{'{self.name}',{self.x+self.w/2},{self.y+self.h/2},{self.w},{self.h},{self.depth}}}")
def bez(a,b,c,d,n=45):
    return [((1-t)**3*a[0]+3*(1-t)**2*t*b[0]+3*(1-t)*t*t*c[0]+t**3*d[0],(1-t)**3*a[1]+3*(1-t)**2*t*b[1]+3*(1-t)*t*t*c[1]+t**3*d[1]) for t in (i/n for i in range(n+1))]
def leaf(l,x,y,dx,dy,wide):
    length=hypot(dx,dy);nx=-dy/length;ny=dx/length
    outer=bez((x,y),(x+dx*.32+nx*wide,y+dy*.32+ny*wide),(x+dx*.68+nx*wide*.42,y+dy*.68+ny*wide*.42),(x+dx,y+dy),12)
    inner=bez((x+dx,y+dy),(x+dx*.52-nx*wide*.65,y+dy*.52-ny*wide*.65),(x+dx*.24-nx*wide*.43,y+dy*.24-ny*wide*.43),(x,y),12)
    l.poly(outer+inner)
def stem(l,x,y,dx,dy,width,pairs):
    path=bez((x,y),(x+dx*.02,y+dy*.42),(x+dx*.8,y+dy*.61),(x+dx,y+dy))
    l.line(path,width)
    for i in range(pairs):
        t=(i+1)/(pairs+1);xx,yy=path[int(t*(len(path)-1))]
        size=(1-t*.64)*abs(dy)*.4
        for sign in [-1,1]:
            leaf(l,xx,yy,sign*size*rng.uniform(.70,1.25)+dx*.15,-size*rng.uniform(.48,1.05),size*.22)
def tray(l,left,right,cy,depth,drop,plants=True):
    cx=(left+right)/2;rx=(right-left)/2
    # Three-quarter view. The upper edge is curved and broken by growth.
    rim=[(cx+rx*cos(i*pi/35),cy+depth*sin(i*pi/35)) for i in range(71)]
    l.poly([(left,cy)]+[(x,cy+(y-cy)*1.12+drop*(1-abs(x-cx)/rx)**.65) for x,y in rim[:36][::-1]]+[(right,cy)])
    l.poly(rim)
    l.oval(cx,cy,rx*.82,depth*.62,True)
    l.line([(x,cy+drop*.53+(y-cy)*.94) for x,y in rim[:36]],.18,True)
    for i in range(1,10):
        t=i/10;xx=left+t*(right-left);h=sin(t*pi)
        l.oval(xx,cy+h*(depth+drop*.69),.10,.10,True)
    if plants:
        for i in range(round(rx*1.5)):
            xx=rng.uniform(left+1,right-1);yy=cy+rng.uniform(-depth*.5,depth*.3)
            leaf(l,xx,yy,rng.uniform(-1.2,1.2),-rng.uniform(.45,1.6),.22)
# Far ribs get smaller and closer together as the nursery curves away.
a=Layer('FGN04 Vault Ribs',(8,0,86,44),27,2)
for x,w,top,bottom in [(19,31,-7,38),(40,25,-3,36),(56,19,2,33),(69,13,7,30),(79,9,11,28)]:
    curve=bez((x-w*.32,top),(x+w*.88,top-.5),(x+w*.78,top+10),(x+w*.52,bottom))
    a.line(curve,.75 if w>20 else .42);a.line([(xx+.68,yy) for xx,yy in curve],.18)
    a.poly([(x+w*.52-1,bottom),(x+w*.52+.8,bottom),(x+w*.52+.6,bottom+3),(x+w*.52-1.3,bottom+3)])
# The far piers disappear into a continuous, curved masonry plinth.
edge=bez((9,40),(36,37),(69,31.7),(93,27.6))
a.poly(edge+[(96,45),(8,45)])
a.line([(x,y+1.1) for x,y in edge],.18,True)
for row in range(3):
    a.line([(x,y+2.4+row*2.1) for x,y in edge],.13,True)
    for j in range(8):
        x=14+j*10+(row%2)*4
        y=39-(x-14)*.14+2.4+row*2.1
        a.line([(x,y),(x+.4,y+2.0)],.13,True)
a.line(bez((15,36),(37,33),(65,30),(91,27.5)),.33)
for x in (62,68,74,81,86):
    xx=x+1; yy=29+(85-x)*.11
    a.line([(xx,yy),(xx,yy+4.6)],.45)
    tray(a,x-2.6,x+2.6,yy,.38,.6,False)
# Mist sits behind the racks. Break the far rib silhouette with fine, slanted
# gaps; the shared west side retains the original artwork, pixel for pixel.
eastern_rain=random.Random(854)
for i in range(52):
    x=eastern_rain.uniform(74.7,88.8); y=eastern_rain.uniform(13.0,25.8)
    a.line([(x,y),(x-.14,y+.62)],.10)
px=a.im.load()
for yy in range(112,264):
    for xx in range(668,a.im.width):
        if px[xx,yy]!=(0,0,0): continue
        wx=xx/10+a.x
        blend=min(1,max(0,(wx-75)/4))
        fade=min(1,(264-yy)/44);veil=(.30+.28*(.5+.5*sin(yy*.072+xx*.013)))*blend*fade
        if eastern_rain.random()<veil: px[xx,yy]=(255,255,255)
a.save()
# Rear nursery rests on braced brackets, on a diagonal behind the suspended bed.
a=Layer('FGN04 Rear Racks',(24,4,66,34),23,3)
for left,right,cy,drop in [(64,83,16.8,1.5),(48,69,22,1.9),(35,55,28.8,1.6)]:
    c=(left+right)/2
    a.line([(c+4,cy),(c+4,cy+drop+5)],.56);a.line([(left+2,cy+.1),(c+4,cy+drop+3.5)],.50)
    tray(a,left,right,cy,1.2,drop)
    stem(a,c,cy-.4,1.6,-3.0,.21,3)
a.save()
# The shared bed is a single world-space prop. Two cables meet at one yoke.
a=Layer('FGN04 Mother Bed',(20,0,56,40),15,4)
a.line([(44,-1),(43.5,6.1)],.54);a.line([(47,-1),(45.4,6.1)],.34)
a.oval(44.5,6.7,1.6,1.2);a.oval(44.5,6.7,.66,.54,True)
for x in (28.5,61.5):
    a.line([(44.4,7.2),(x,23.1)],.34)
    a.oval(x,23.2,.72,.43)
tray(a,27,63,23.5,2.2,3.35)
for x,z in [(33,3.0),(37,4.3),(47,6.3),(50,4.3),(54,2.8)]:
    stem(a,x,23+rng.uniform(-.45,.45),rng.uniform(-2,2),-z,.20,4)
# Broken hatch panels, big seed bracts and two drooping fronds give the
# central bed a profile distinct from the finer trays across the glasshouse.
for x,y,dx,dy,w in [(38,23,-4,-3,1.1),(40,23,-3,-5,1.0),(42,22,1,-4,1.2),(46,22,3.2,-4,1.0),(48,22,4,-2,1.0),(51,22,4,-3,.9)]:
    leaf(a,x,y,dx,dy,w)
    a.line([(x,y),(x+dx*.79,y+dy*.79)],.11,True)
for x in (34,36.5,50.5):
    length=3.0 if x==36.5 else 2.2
    a.line(bez((x,23),(x-.8,24.5),(x+1,26.0),(x+.8,27)),.21)
    a.oval(x+.8,27.1,.54,length*.42)
    a.line([(x+.7,26.6),(x+.9,27.8)],.12,True)
for x,y,dx,dy in [(31.5,24.5,-2.4,5),(57.5,24.7,1.5,4)]:
    path=bez((x,y),(x+dx,y-.7),(x+dx*1.3,y+dy*.7),(x+dx,y+dy))
    a.line(path,.25)
    for j in (12,18,24,30,35):
        xx,yy=path[j];leaf(a,xx,yy,1.25,1.15,.45);leaf(a,xx,yy,-.8,1.3,.36)
for x,z in [(36,3.8),(39,5.7),(41,3.3),(54,2)]:
    a.line(bez((x,26),(x+1,27),(x-1.1,26+z),(x-1.6,27+z)),.19)
a.save()
# Near roots form an asymmetric portal and occlude the first sight line.
a=Layer('FGN04 Entrance Roots',(2,2,36,36),5,4)
for i in range(5):
    start=(1+i*.9,3+i*2)
    end=(24+i*.72,26.9-i*.75)
    path=bez(start,(7+i,20.5),(13+i,15+i),end)
    for j in range(len(path)-1):a.line(path[j:j+2],max(.24,2.9*(1-j/len(path))+.24-i*.11))
    xx,yy=path[29]
    a.line(bez((xx,yy),(xx+3,yy+1),(xx+3.1,yy+5),(xx+2,yy+6)),.38)
    if i in (1,3):
        a.line(bez(end,(end[0]+1.5,end[1]+.3),(end[0]+1,end[1]+1.8),(end[0]+.4,end[1]+3.2)),.20)
for i in range(21):
    x=rng.uniform(5,20);y=12+(x-5)*.44+rng.uniform(-1.2,1.3)
    a.line(bez((x,y),(x-.1,y+2),(x+1.8,y+3),(x+rng.uniform(-.8,1),y+rng.uniform(3.5,7))),.16)
a.save()
# Foreground growth hugs the lip of the descent; no silhouettes over exits.
a=Layer('FGN04 Bank Ferns',(13,20,26,24),6,3)
for x,y,dx,dy in [(18,31,-2,-3),(20,32,1.3,-4.5),(23,33,-1.7,-2.7),(26,35,.8,-2.5),(31,38,1.3,-1.9)]:
    stem(a,x,y,dx,dy,.22,4)
a.save()
# Two limbs enter from the dark eastern soffit. The longer one bends back
# towards the bay. Their tips stay well above the climb and shortcut mouth.
a=Layer('FGN04 East Root Fork',(62,2,30,28),3,4)
for j,(start,c1,c2,end,base) in enumerate([
    ((88,8),(85,16),(78.3,15.7),(75.3,20.1),2.0),
    ((89,9),(85,18),(80,17),(79.0,23.7),1.42),
    ((83,8),(82,13),(78,12.8),(76.4,16.3),1.18),
    ((80,4),(75,8),(68,6.7),(64.3,8.6),1.5)
]):
    path=bez(start,c1,c2,end)
    for k in range(len(path)-1):
        a.line(path[k:k+2],.13+base*(1-k/(len(path)-1))**.9)
    for k in (19,28,36):
        x,y=path[k];l=(1-k/60)*(1.7 if j<3 else 1)
        a.line(bez((x,y),(x-.5,y+.3),(x-.8,y+l),(x-.57,y+l+.55)),.14)
    if j<2:
        x,y=path[23]
        a.line(bez((x,y),(x-.7,y-.9),(x-2,y+.3),(x-2.6,y+1.0)),.26)
a.save()
(root/'layers.lua').write_text('return {\n'+',\n'.join(layouts)+'\n}\n',encoding='utf8')
fragment='-["FG N04 Nursery Study", color(95, 135, 116)]\n'+'\n'.join(entries)+'\n'
(assets/'catalog.txt').write_text(fragment,encoding='utf8')
