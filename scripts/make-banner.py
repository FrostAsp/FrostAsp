from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math, random
ROOT=Path(__file__).resolve().parents[1]
W,H=1000,300
fontroot=Path('/usr/share/fonts/truetype/dejavu')
def font(name,size):
    return ImageFont.truetype(str(fontroot/name),size)
bold=font('DejaVuSans-Bold.ttf',48)
medium=font('DejaVuSans.ttf',20)
small=font('DejaVuSansMono.ttf',14)
tiny=font('DejaVuSansMono.ttf',11)
rng=random.Random(37)
base=Image.new('RGB',(W,H))
p=base.load()
for y in range(H):
    for x in range(W):
        a=math.exp(-((x-820)**2/150000+(y-95)**2/60000))
        b=math.exp(-((x-30)**2/100000+(y-260)**2/60000))
        p[x,y]=(int(8+16*a+3*b),int(13+12*a+10*b),int(25+40*a+15*b))
d=ImageDraw.Draw(base)
for x in range(0,W,30):
    d.line((x,0,x,H),fill=(19,27,47))
for y in range(0,H,30):
    d.line((0,y,W,y),fill=(19,27,47))
d.rounded_rectangle((10,10,989,289),radius=18,outline=(47,67,103),width=1)
d.line((40,38,130,38),fill=(50,218,237),width=3)
d.text((40,52),'FROSTASP  /  COSTA RICA',font=small,fill=(82,222,236))
d.text((37,89),'Jasson Contreras',font=bold,fill=(244,247,255))
d.text((40,150),'AI Solutions Engineer  /  Automation Engineer',font=medium,fill=(194,210,240))
d.text((40,182),'AI agents · RAG · .NET · Cloud & DevOps',font=small,fill=(149,169,211))
d.line((40,216,560,216),fill=(45,66,100),width=1)
d.text((40,243),'BUILDING INTELLIGENT SYSTEMS',font=small,fill=(99,220,235))
d.text((814,41),'NEURAL GRAPH',font=tiny,fill=(153,177,219))
layers=[[(645,94),(645,145),(645,196)],[(750,75),(750,125),(750,175),(750,225)],[(862,96),(862,150),(862,204)],[(950,150)]]
edges=[(a,b) for i in range(len(layers)-1) for a in layers[i] for b in layers[i+1]]
nodes=[n for layer in layers for n in layer]
for a,b in edges:
    d.line((*a,*b),fill=(47,66,102),width=1)
for x,y in nodes:
    d.ellipse((x-7,y-7,x+7,y+7),fill=(16,26,48),outline=(94,138,190),width=1)
for i,(x,y) in enumerate(layers[-1]):
    d.ellipse((x-12,y-12,x+12,y+12),outline=(127,105,224),width=1)
palette_source = Image.new("RGB",(W,H+16))
palette_source.paste(base,(0,0))
palette_draw = ImageDraw.Draw(palette_source)
for j in range(128):
    k=j/127
    palette_draw.rectangle((j*7,H,j*7+6,H+15),fill=(int(61+100*k),int(155+81*k),int(205+45*k)))
for j,c in enumerate([(104,226,245),(171,128,247),(207,244,255),(106,228,238)]):
    palette_draw.rectangle((900+j*20,H,919+j*20,H+15),fill=c)
palette=palette_source.quantize(colors=128)
frames=[]
for i in range(64):
    t=i/64
    img=base.copy()
    dr=ImageDraw.Draw(img)
    for j,(a,b) in enumerate(edges):
        v=(t*2+j*.173)%1
        x=a[0]+(b[0]-a[0])*v;y=a[1]+(b[1]-a[1])*v
        color=(104,226,245) if j%3 else (171,128,247)
        dr.line((x-7,y-(b[1]-a[1])*.065,x,y),fill=color,width=2)
        dr.ellipse((x-2,y-2,x+2,y+2),fill=(207,244,255))
    for j,(x,y) in enumerate(nodes):
        k=(math.sin(2*math.pi*(t*2-j*.115))+1)/2
        r=3+k*2
        dr.ellipse((x-r,y-r,x+r,y+r),fill=(int(61+100*k),int(155+81*k),int(205+45*k)))
    # Animated cursor and progress cycle (no implied connection to a real system).
    if i%16<11:
        dr.rectangle((333,243,344,258),fill=(106,228,238))
    dr.text((645,260),'INPUT      HIDDEN       OUTPUT',font=tiny,fill=(129,153,195))
    frames.append(img.quantize(palette=palette,dither=Image.Dither.NONE))
frames[0].save(ROOT/'assets'/'neural-banner.gif',save_all=True,append_images=frames[1:],duration=85,loop=0,optimize=True,disposal=1)
base.save(ROOT/'assets'/'banner-preview.png')
