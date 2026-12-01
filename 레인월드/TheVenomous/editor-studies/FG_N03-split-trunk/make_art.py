"""Original N03 prop silhouettes in editor tile coordinates. No external image inputs."""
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
# Original drawings, measured in untrimmed N03 tile coordinates.
def ribbon(layer, points, widths):
    path = bez(*points)
    for i in range(len(path)-1):
        t=i/(len(path)-1)
        layer.line(path[i:i+2], widths[0]*(1-t)+widths[1]*t)

def wood(layer, curves):
    for points, widths in curves:
        ribbon(layer, points, widths)
        path=bez(*points)
        for offset in (-.24,.12,.30):
            grain=[]
            for i,(x,y) in enumerate(path):
                t=i/(len(path)-1)
                grain.append((x+offset*((1-t)*widths[0]+t*widths[1])+.13*sin(t*14+offset),y))
            layer.line(grain[5:38],.13,True)

# The pallid inner rings bend towards a single cleft, never into a doorway.
a=Layer('FGN03 Heartwood',(6,4,64,66),25,2)
for k in range(7):
    x=10+k*2.0
    a.line(bez((x,73),(x+22,52),(x+25,37),(x+17,26)),.27+k*.047)
    a.line(bez((x+17,26),(x+9,15),(x+12,10),(x+15,3)),.25+k*.04)
for k in range(4):
    a.line(bez((68+k,43),(49+k,35),(40+k,23),(48+2*k,5)),.62)
# Broken glints confined to the right-hand wall near the greenhouse route.
for x,y in [(54,13),(57,12.4),(60,11.8)]:
    a.line([(x,y),(x+1.9,y-.45),(x+2.5,y+2.1)],.20)
    a.line([(x+.45,y+.38),(x+1.55,y+.12)],.10)
a.save()
# Forked sapwood rises up the west wall, then leans toward the high shelf.
a=Layer('FGN03 Cleft Bark',(5,2,62,66),15,4)
wood(a,[
    (((9,70),(14,53),(36,42),(29,28)),(10,4.4)),
    (((29,29),(28,22),(16,16),(19,4)),(5,1.8)),
    (((29,29),(33,22),(34,15),(38,4)),(4,.48)),
    (((11,58),(20,47),(23,39),(21,32)),(3,.35)),
    (((62,36),(61,28),(59,26),(53,22)),(2.2,.28))])
for k in range(8):
    x=51+.47*k
    a.line(bez((x,45+k%3),(x+.6,49),(x-.8,51),(x-1.2,55+k%4)),.13)
a.save()
# Near bark scutes hug the edges. Keep the pole, mouths and landing pads clear.
a=Layer('FGN03 Outer Husk',(4,2,68,70),4,4)
wood(a,[
    (((5,3),(10,13),(10,23),(17,28)),(10,.7)),
    (((4,7),(14,14),(14,17),(19,18.5)),(5,.24)),
    (((69,70),(65,63),(64,52),(58,49)),(8,.48)),
    (((69,68),(64,64),(55,63),(51,59.8)),(5,.28)),
    (((70,56),(67,53),(67,46),(63,42)),(4,.22))])
a.save()
(root/'layers.lua').write_text('return {\n'+',\n'.join(layouts)+'\n}\n',encoding='utf8')
(assets/'catalog.txt').write_text('-["FG N03 Split Trunk", color(102,133,110)]\n'+'\n'.join(entries)+'\n',encoding='utf8')

