"""Four original looping technical illustrations for the GitHub profile."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math

ROOT = Path(__file__).resolve().parents[1]
W,H = 1000,350
N = 80
F = Path('/usr/share/fonts/truetype/dejavu')
def font(size, kind='regular'):
    return ImageFont.truetype(str(F / {'regular':'DejaVuSans.ttf','bold':'DejaVuSans-Bold.ttf','mono':'DejaVuSansMono.ttf'}[kind]),size)
TITLE=font(24,'bold'); HEAD=font(16,'bold'); LABEL=font(15,'bold'); BODY=font(13); SMALL=font(11); MONO=font(12,'mono'); TINY=font(10,'mono')
WHITE=(236,243,255); MUTED=(155,178,211); CYAN=(88,225,242); VIOLET=(173,140,255); BLUE=(77,165,255); GREEN=(94,224,166); AMBER=(247,191,108); PINK=(242,133,185)
BORDER=(49,69,102); CARD=(17,29,49); DARK=(9,17,32); LINE=(58,84,125); FAINT=(26,42,65)
def txt(d,xy,s,f=BODY,col=WHITE,anchor=None):
    d.text(xy,s,font=f,fill=col,anchor=anchor)
def rr(d,box,fill=CARD,outline=BORDER,r=10,width=1):
    d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)
def circle(d,x,y,r,fill=None,outline=None,width=1):
    d.ellipse((x-r,y-r,x+r,y+r),fill=fill,outline=outline,width=width)
def arrow(d,points,color=LINE,width=2):
    d.line(points,fill=color,width=width,joint='curve')
    a,b=points[-2],points[-1]
    ang=math.atan2(b[1]-a[1],b[0]-a[0]); ar=6
    d.polygon([b,(b[0]-ar*math.cos(ang-.56),b[1]-ar*math.sin(ang-.56)),(b[0]-ar*math.cos(ang+.56),b[1]-ar*math.sin(ang+.56))],fill=color)
def packet(d,path,t,color):
    lens=[math.dist(a,b) for a,b in zip(path,path[1:])]; p=(t%1)*sum(lens)
    for a,b,L in zip(path,path[1:],lens):
        if p<=L:
            x=a[0]+(b[0]-a[0])*p/L; y=a[1]+(b[1]-a[1])*p/L
            circle(d,x,y,6,outline=color); circle(d,x,y,3,fill=WHITE); return
        p-=L
def glow(d,box,c):
    d.rounded_rectangle(box,radius=10,outline=c,width=2)
def symbol(d,x,y,kind,c=CYAN):
    # Original line symbols, not company logos.
    if kind=='network':
        for dx,dy in [(-11,-8),(11,-8),(-11,8),(11,8)]:
            d.line((x,y,x+dx,y+dy),fill=c,width=2); circle(d,x+dx,y+dy,3,fill=CARD,outline=c,width=2)
        circle(d,x,y,4,fill=c)
    elif kind=='search':
        circle(d,x-3,y-3,8,outline=c,width=2); d.line((x+3,y+3,x+12,y+12),fill=c,width=3)
    elif kind=='plan':
        d.rounded_rectangle((x-11,y-12,x+11,y+12),radius=3,outline=c,width=2)
        for k in [-6,0,6]: d.line((x-5,y+k,x+6,y+k),fill=c,width=2)
    elif kind=='code':
        d.line((x-4,y-8,x-12,y,x-4,y+8),fill=c,width=2); d.line((x+4,y-8,x+12,y,x+4,y+8),fill=c,width=2)
        d.line((x+2,y-10,x-2,y+10),fill=c,width=2)
    elif kind=='check':
        d.polygon([(x,y-13),(x+11,y-8),(x+9,y+5),(x,y+13),(x-9,y+5),(x-11,y-8)],outline=c,width=2)
        d.line((x-5,y,x-1,y+4,x+6,y-5),fill=c,width=2)
    elif kind=='spark':
        d.polygon([(x,y-14),(x+4,y-4),(x+14,y),(x+4,y+4),(x,y+14),(x-4,y+4),(x-14,y),(x-4,y-4)],outline=c,width=2)
    elif kind=='cloud':
        d.arc((x-14,y-3,x+1,y+11),90,270,fill=c,width=2); d.arc((x-8,y-13,x+11,y+8),180,340,fill=c,width=2); d.arc((x+5,y-4,x+16,y+11),270,90,fill=c,width=2); d.line((x-7,y+11,x+10,y+11),fill=c,width=2)
    elif kind=='database':
        d.ellipse((x-12,y-11,x+12,y-2),outline=c,width=2); d.line((x-12,y-6,x-12,y+8),fill=c,width=2);d.line((x+12,y-6,x+12,y+8),fill=c,width=2)
        d.arc((x-12,y+2,x+12,y+12),0,180,fill=c,width=2);d.arc((x-12,y-5,x+12,y+5),0,180,fill=c,width=2)
    elif kind=='bolt':
        d.polygon([(x+2,y-13),(x-10,y+2),(x-1,y+2),(x-4,y+13),(x+11,y-3),(x+2,y-3)],outline=c,width=2)
    elif kind=='browser':
        d.rounded_rectangle((x-14,y-10,x+14,y+11),radius=3,outline=c,width=2);d.line((x-14,y-3,x+14,y-3),fill=c,width=2)
        for k in [-9,-5,-1]: circle(d,x+k,y-6,1,fill=c)
    else: circle(d,x,y,10,outline=c,width=2); circle(d,x,y,3,fill=c)
def canvas(title,sub,accent):
    im=Image.new('RGB',(W,H)); p=im.load()
    for y in range(H):
        for x in range(W):
            a=math.exp(-((x-900)**2/180000+(y-120)**2/75000))
            b=math.exp(-((x-90)**2/85000+(y-140)**2/90000))
            p[x,y]=(int(9+6*a+1*b),int(15+3*a+7*b),int(29+19*a+11*b))
    d=ImageDraw.Draw(im)
    rr(d,(1,1,W-2,H-2),None,BORDER,16)
    d.line((24,18,91,18),fill=accent,width=3)
    txt(d,(24,26),title,TITLE); x=24+d.textlength(title,font=TITLE)+19
    txt(d,(x,34),sub,BODY,MUTED)
    txt(d,(976,35),'ILLUSTRATIVE DEMO',TINY,MUTED,'ra')
    d.line((24,308,976,308),fill=BORDER)
    return im,d
def footer(d,i,tag,detail,color):
    txt(d,(24,320),tag,MONO,color)
    txt(d,(190,320),detail,BODY,WHITE)
    rr(d,(790,323,975,330),FAINT,None,4)
    rr(d,(790,323,790+185*(i+1)/N,330),color,None,4)
def save(name,base,render):
    sample=Image.new('RGB',(W,H+12)); sample.paste(base,(0,0)); sd=ImageDraw.Draw(sample)
    for i,c in enumerate([WHITE,MUTED,CYAN,VIOLET,BLUE,GREEN,AMBER,PINK,BORDER,CARD,DARK,LINE,FAINT]): sd.rectangle((i*72,H,i*72+71,H+11),fill=c)
    palette=sample.quantize(colors=224)
    frames=[]
    for i in range(N):
        im=base.copy(); render(ImageDraw.Draw(im),i)
        frames.append(im.quantize(palette=palette,dither=Image.Dither.NONE))
    out=ROOT/'assets'/f'{name}.gif'
    frames[0].save(out,save_all=True,append_images=frames[1:],duration=100,loop=0,optimize=True,disposal=1)
    frames[43].convert('RGB').save(Path('/tmp')/f'{name}-preview.png')
    check=Image.open(out); print(name,check.size,check.n_frames,check.info.get('loop'),out.stat().st_size,flush=True)

# 1. Multi-agent DAG: coordinator delegates, agents report back to a shared review.
im,d=canvas('AI Agent Lab','Multi-agent orchestration',CYAN)
orchestrator=(366,65,634,123); out=(367,262,633,298)
agents=[('Research','Retrieve knowledge','search',CYAN),('Planning','Define the steps','plan',VIOLET),('Coding','Implement tasks','code',BLUE),('Review','Validate results','check',GREEN)]
cards=[]; routes=[]; returns=[]
for j,(title,desc,ic,col) in enumerate(agents):
    x=24+j*240; box=(x,157,x+232,243); cx=x+116; cards.append(box)
    routes.append([(500,123),(500,140),(cx,140),(cx,157)] if cx!=500 else [(500,123),(500,157)])
    returns.append([(cx,243),(cx,253),(500,253),(500,262)])
    arrow(d,routes[-1]); arrow(d,returns[-1],LINE)
rr(d,orchestrator); symbol(d,397,94,'network',VIOLET);txt(d,(422,77),'Orchestrator Agent',HEAD);txt(d,(422,98),'Delegate tasks and coordinate',SMALL,MUTED)
for box,(title,desc,ic,col) in zip(cards,agents):
    x,y,_,_=box;rr(d,box);rr(d,(x+12,y+15,x+58,y+63),(18,42,65),BORDER,9);symbol(d,x+35,y+39,ic,col)
    txt(d,(x+69,y+21),title,HEAD);txt(d,(x+69,y+45),desc,SMALL,MUTED)
rr(d,out,(15,42,45),(53,124,112),8);txt(d,(500,271),'Validated solution',LABEL,GREEN,'ma')
def render(d,i):
    k=min(5,i//13); t=i/N
    for j,p in enumerate(routes): packet(d,p,t*3-j*.14,agents[j][3])
    for j,p in enumerate(returns): packet(d,p,t*2.7+j*.15,agents[j][3])
    if k==0:glow(d,orchestrator,VIOLET); tag='ORCHESTRATE'; desc='Receive the goal and delegate to specialists'; c=VIOLET
    elif k<=4:
        title,detail,_,c=agents[k-1];glow(d,cards[k-1],c);tag=title.upper();desc=detail
    else: glow(d,out,GREEN);tag='COMPLETE';desc='Combine results and validate the response';c=GREEN
    footer(d,i,tag,desc,c)
save('ai-agent-lab',im,render)

# 2. Radial ecosystem: model families are alternatives, not a claimed deployment.
im,d=canvas('AI Models Ecosystem','Explore multiple model families',VIOLET)
models=[('GPT','OpenAI',CYAN,(24,82,248,149),'network'),('Claude','Anthropic',AMBER,(24,196,248,263),'spark'),('Gemini','Google',BLUE,(752,82,976,149),'spark'),('Mistral','Mistral AI',PINK,(752,196,976,263),'bolt'),('Llama','Meta',VIOLET,(388,238,612,298),'network')]
cx,cy=500,166
# Dedicated paths from spokes to the hub; independently animated orbital particles.
paths=[[(248,115),(352,115),(430,151)],[(248,229),(352,229),(430,180)],[(752,115),(648,115),(570,151)],[(752,229),(648,229),(570,180)],[(500,238),(500,216)]]
for p in paths: arrow(d,p)
d.ellipse((364,78,636,254),outline=(34,58,95),width=1); d.ellipse((389,98,611,234),outline=(41,67,107),width=1)
for title,org,col,box,ic in models:
    rr(d,box);x,y,_,_=box;rr(d,(x+12,y+12,x+55,y+55),(17,38,61),BORDER,9);symbol(d,x+33,y+33,ic,col)
    txt(d,(x+68,y+12),title,HEAD);txt(d,(x+68,y+35),org,SMALL,MUTED)
rr(d,(430,124,570,210),(18,29,53),VIOLET,14,2)
symbol(d,500,146,'network',VIOLET);txt(d,(500,164),'MODEL ROUTER',LABEL,WHITE,'ma');txt(d,(500,188),'Task-based selection',SMALL,MUTED,'ma')
def render(d,i):
    t=i/N;k=(i//16)%5
    for j,p in enumerate(paths): packet(d,p,t*2.5+j*.22,models[j][2])
    for j in range(4):
        ang=2*math.pi*(t+j/4);x=cx+115*math.cos(ang);y=cy+72*math.sin(ang)
        if not (388<=x<=612 and y>=238):circle(d,x,y,3,fill=CYAN if j%2 else VIOLET)
    name,org,col,box,ic=models[k];glow(d,box,col)
    footer(d,i,'MODEL SELECTION',f'{name} / {org}  ·  example routing option',col)
save('ai-models-ecosystem',im,render)

# 3. Test runner visual with a synthetic browser and step-by-step checks.
im,d=canvas('Automation Testing','Playwright end-to-end testing',GREEN)
browser=(24,69,605,293);runner=(623,69,976,293);rr(d,browser);rr(d,runner)
d.rounded_rectangle((25,70,604,104),radius=9,fill=(24,39,63))
for j,c in enumerate([PINK,AMBER,GREEN]):circle(d,42+j*13,86,4,fill=c)
rr(d,(91,77,585,97),DARK,None,5);txt(d,(104,80),'demo.local / sign-in',MONO,MUTED)
d.rectangle((37,116,592,279),fill=DARK)
d.rectangle((37,116,192,279),fill=(14,26,43))
txt(d,(53,129),'TEST APPLICATION',TINY,CYAN)
for y,s in [(157,'Overview'),(181,'Users'),(205,'Settings')]:
    rr(d,(50,y,179,y+20),(22,38,60),None,4);txt(d,(61,y+3),s,SMALL,MUTED)
txt(d,(212,124),'Sign in',HEAD);txt(d,(212,149),'Email',SMALL,MUTED);rr(d,(212,166,571,192),CARD,BORDER,5)
txt(d,(212,199),'Password',SMALL,MUTED);rr(d,(212,216,571,242),CARD,BORDER,5)
rr(d,(212,250,337,272),(29,64,109),BLUE,5);txt(d,(275,255),'Sign in',LABEL,WHITE,'ma')
txt(d,(641,81),'PLAYWRIGHT RUNNER',LABEL,GREEN);txt(d,(641,103),'tests/e2e/login.spec.ts',MONO,MUTED)
steps=[('Navigate','Open sign-in page'),('Fill form','Enter test credentials'),('Submit','Click sign-in button'),('Assert','Verify expected result')]
rows=[]
for j,(label,desc) in enumerate(steps):
    y=124+j*38;box=(638,y,962,y+33);rows.append(box);rr(d,box,(20,35,55),BORDER,5)
    circle(d,653,y+16,5,outline=MUTED);txt(d,(667,y+3),label,LABEL);txt(d,(764,y+7),desc,SMALL,MUTED)
def render(d,i):
    k=min(4,i//16);t=i/N
    for j,box in enumerate(rows):
        x,y,_,_=box
        if j<k:
            circle(d,653,y+16,6,fill=GREEN);d.line((650,y+16,652,y+19,657,y+13),fill=DARK,width=2)
        elif j==k:
            glow(d,box,CYAN);circle(d,653,y+16,5,fill=CYAN)
    if k>=1:
        txt(d,(223,172),'demo@example.test',MONO,CYAN)
        if k>=2:txt(d,(223,223),'••••••••••',MONO,CYAN)
    target=[(170,86),(350,178),(275,260),(460,133),(460,133)][k]
    cx,cy=target; circle(d,cx,cy,8+3*math.sin(t*math.pi*16)**2,outline=CYAN,width=2)
    if k>=3:
        rr(d,(351,250,571,272),(15,52,48),GREEN,5);txt(d,(461,255),'✓ Signed in',BODY,GREEN,'ma')
    if k==4:txt(d,(953,81),'4 / 4 PASS',MONO,GREEN,'ra')
    tag=['NAVIGATE','FILL FORM','SUBMIT','ASSERT','PASS'][k]
    footer(d,i,tag,['Open the example page','Type synthetic test data','Submit the form','Check the displayed result','All demonstration checks passed'][k],GREEN if k==4 else CYAN)
save('automation-testing',im,render)

# 4. Conceptual Azure topology. The application orchestrates search and model calls.
im,d=canvas('Cloud Infrastructure','Azure reference architecture',BLUE)
client=(24,133,181,223);app=(218,109,430,247)
services=[('Azure AI Search','Retrieve relevant context','search',CYAN,(495,76,721,145)),('Azure OpenAI','Generate responses','spark',VIOLET,(495,163,721,232)),('Storage Account','Files and documents','database',BLUE,(751,76,976,145)),('Azure Functions','Background processing','bolt',AMBER,(751,249,976,298))]
routes=[[(181,178),(218,178)],[(430,155),(465,155),(465,110),(495,110)],[(430,198),(465,198),(465,198),(495,198)],[(751,110),(721,110)],[(430,230),(465,230),(465,273),(751,273)]]
for p in routes: arrow(d,p)
rr(d,client);symbol(d,102,156,'browser',CYAN);txt(d,(102,178),'Client / API',LABEL,WHITE,'ma');txt(d,(102,199),'HTTPS request',SMALL,MUTED,'ma')
rr(d,app);rr(d,(234,127,414,181),(17,43,74),BORDER,8);symbol(d,254,154,'cloud',BLUE);txt(d,(275,136),'App Service',HEAD);txt(d,(275,157),'Web API / .NET',SMALL,MUTED)
txt(d,(236,192),'Application orchestration',SMALL,WHITE);txt(d,(236,211),'Retrieval + model calls',SMALL,MUTED)
for title,desc,ic,col,box in services:
    rr(d,box);x,y,xx,yy=box;mid=(y+yy)//2;symbol(d,x+29,mid,ic,col)
    txt(d,(x+51,mid-17),title,LABEL);txt(d,(x+51,mid+4),desc,SMALL,MUTED)
def render(d,i):
    k=min(4,i//16);t=i/N
    for j,p in enumerate(routes):packet(d,p,t*2.1+j*.19,[BLUE,CYAN,VIOLET,BLUE,AMBER][j])
    boxes=[client,app,services[0][4],services[1][4],services[3][4]];colors=[CYAN,BLUE,CYAN,VIOLET,AMBER];c=colors[k];glow(d,boxes[k],c)
    tags=['REQUEST','APP SERVICE','RETRIEVE','GENERATE','BACKGROUND JOB']
    details=['Send a secure API request','Coordinate application services','Retrieve context from Azure AI Search','Generate with Azure OpenAI','Process background tasks using Functions']
    footer(d,i,tags[k],details[k],c)
save('cloud-infrastructure',im,render)
