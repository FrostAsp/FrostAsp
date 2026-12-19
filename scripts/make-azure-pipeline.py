"""Generate an illustrative, looping Azure DevOps CI/CD visual for the profile."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math
ROOT=Path(__file__).resolve().parents[1]
W,H=1000,338
F=Path('/usr/share/fonts/truetype/dejavu')
def font(n,s): return ImageFont.truetype(str(F/n),s)
font_title=font('DejaVuSans-Bold.ttf',24)
font_head=font('DejaVuSans-Bold.ttf',16)
font_body=font('DejaVuSans.ttf',13)
font_small=font('DejaVuSans.ttf',11)
font_mono=font('DejaVuSansMono.ttf',13)
font_mono_small=font('DejaVuSansMono.ttf',11)
font_stage=font('DejaVuSans-Bold.ttf',14)
bg=(9,15,29); panel=(17,29,49); border=(49,68,105); white=(238,243,255)
muted=(152,174,210); cyan=(90,226,245); violet=(174,137,255); blue=(70,161,245)
green=(104,221,172); soft=(39,55,85)
base=Image.new('RGB',(W,H))
p=base.load()
for y in range(H):
  for x in range(W):
    q=math.exp(-((x-900)**2/170000 +(y-125)**2/70000))
    r=math.exp(-((x-100)**2/85000 +(y-120)**2/90000))
    p[x,y]=(int(bg[0]+6*q+1*r),int(bg[1]+3*q+6*r),int(bg[2]+20*q+12*r))
d=ImageDraw.Draw(base)
d.rounded_rectangle((1,1,W-2,H-2),radius=16,outline=border,width=1)
d.line((24,21,98,21),fill=blue,width=3)
d.text((24,29),'Azure DevOps',font=font_title,fill=white)
d.text((236,37),'YAML-driven CI/CD pipeline',font=font_body,fill=(171,194,234))
d.text((976,38),'ILLUSTRATIVE WORKFLOW',font=font_mono_small,fill=muted,anchor='ra')
# Stage panels
panels=[(24,70,190,263),(214,70,434,263),(458,70,702,263),(726,70,976,263)]
for box in panels:
  d.rounded_rectangle(box,radius=12,fill=panel,outline=border,width=1)
# Azure Repos card: Azure-blue branch symbol
d.rounded_rectangle((74,93,140,159),radius=13,fill=(16,49,85),outline=(36,101,170),width=1)
d.line((95,110,95,141),fill=cyan,width=3)
d.line((95,132,112,132,121,117),fill=cyan,width=3)
for x,y in [(95,109),(95,143),(121,116)]:
  d.ellipse((x-5,y-5,x+5,y+5),fill=panel,outline=cyan,width=2)
d.text((107,178),'Azure Repos',font=font_head,fill=white,anchor='ma')
d.text((107,203),'Commit / pull request',font=font_small,fill=muted,anchor='ma')
d.rounded_rectangle((42,225,172,247),radius=6,fill=(20,46,75))
d.text((107,230),'main  →  trigger',font=font_mono_small,fill=cyan,anchor='ma')
# YAML card
d.text((228,83),'azure-pipelines.yml',font=font_mono,fill=white)
d.line((228,104,420,104),fill=(47,65,94))
d.rounded_rectangle((227,116,421,246),radius=7,fill=(8,17,31))
lines=[('1','trigger:',violet),('2','  - main',cyan),('3','stages:',violet),('4','  - stage: CI',cyan),('5','  - stage: CD',cyan)]
for idx,(num,line,col) in enumerate(lines):
  y=126+idx*22
  d.text((239,y),num,font=font_mono_small,fill=(97,118,155))
  d.text((258,y),line,font=font_mono,fill=col)
# CI/CD sections
d.text((477,83),'CI',font=font_head,fill=cyan)
d.text((506,86),'Continuous integration',font=font_small,fill=muted)
d.text((745,83),'CD',font=font_head,fill=violet)
d.text((775,86),'Continuous delivery',font=font_small,fill=muted)
rows_ci=[('Build','Compile .NET'),('Test','Run Playwright tests'),('Artifact','Publish package')]
rows_cd=[('Approval','Optional review gate'),('Deploy','Azure VM / App Service'),('Verify','Smoke tests')]
stage_boxes=[]
for gx,rows,col in [(471,rows_ci,cyan),(739,rows_cd,violet)]:
  for i,(head,sub) in enumerate(rows):
    y=111+i*46
    box=(gx,y,gx+218,y+39)
    stage_boxes.append((box,col))
    d.rounded_rectangle(box,radius=7,fill=(21,37,61),outline=(45,65,98),width=1)
    x=gx+10
    d.ellipse((x+1,y+12,x+15,y+26),outline=col,width=1)
    # action-specific small symbols
    if i==0:
      d.line((x+5,y+19,x+8,y+22,x+12,y+15),fill=col,width=2)
    elif i==1:
      d.line((x+5,y+19,x+11,y+19),fill=col,width=2)
      d.line((x+8,y+16,x+8,y+22),fill=col,width=2)
    else:
      d.rectangle((x+5,y+16,x+11,y+22),outline=col,width=1)
    d.text((gx+34,y+4),head,font=font_stage,fill=white)
    d.text((gx+34,y+21),sub,font=font_small,fill=muted)
# connectors centered at panel midline
connectors=[(190,214,161),(434,458,161),(702,726,161)]
for a,b,y in connectors:
  d.line((a+2,y,b-4,y),fill=(70,99,146),width=2)
  d.polygon([(b-2,y),(b-8,y-4),(b-8,y+4)],fill=(87,135,180))
# Footer progress bar with stage label
d.line((24,280,976,280),fill=(44,61,91),width=1)
d.text((24,297),'EXAMPLE RUN',font=font_mono_small,fill=blue)
d.rounded_rectangle((24,319,976,326),radius=4,fill=(25,42,67))
# Animated sequence shows transitions; no live build status implied.
steps=[('Source','Push code to Azure Repos'),('YAML','Trigger the pipeline and define its stages'),('CI / Build','Compile the application'),('CI / Test','Execute automated tests'),('CI / Artifact','Publish the versioned build artifact'),('CD / Approval','Apply an optional release approval gate'),('CD / Deploy','Deploy to the selected Azure environment'),('CD / Verify','Validate the release with smoke tests')]
frames=[]; N=80
# Palette generated from the actual base plus controlled accent colors.
sample=Image.new('RGB',(W,H+12));sample.paste(base,(0,0));sd=ImageDraw.Draw(sample)
colors=[blue,cyan,violet,white,green,soft,border,(136,226,255),(200,187,255),(65,115,180)]
for idx,col in enumerate(colors):sd.rectangle((idx*90,H,idx*90+89,H+11),fill=col)
palette=sample.quantize(colors=192)
for i in range(N):
  t=i/N; idx=min(7,int(t*8)); local=t*8-idx
  im=base.copy(); g=ImageDraw.Draw(im)
  active_color=blue if idx<2 else cyan if idx<5 else violet
  # Highlight active panel and stage with a glowing border and a moving accent indicator.
  box=panels[0 if idx==0 else 1 if idx==1 else 2 if idx<5 else 3]
  g.rounded_rectangle(box,radius=12,outline=active_color,width=2)
  if idx>=2:
    sb,sc=stage_boxes[idx-2]
    g.rounded_rectangle(sb,radius=7,outline=sc,width=2)
    # animated light across the selected stage's bottom rail
    x0,y0,x1,y1=sb
    px=x0+5+(x1-x0-15)*local
    g.line((max(x0+5,px-18),y1-2,px,y1-2),fill=(164,241,247) if idx<5 else (201,179,255),width=2)
  elif idx==0:
    rr=5+2*math.sin(2*math.pi*local)**2
    g.ellipse((121-rr,116-rr,121+rr,116+rr),outline=cyan,width=2)
  else:
    y=126+int(local*5)*22
    g.line((230,y+7,233,y+7),fill=cyan,width=2)
  # Data packets travel over each connecting line. Highlight the active handoff.
  for j,(a,b,y) in enumerate(connectors):
    phase=(t*4-j*.24)%1
    x=a+3+(b-a-9)*phase
    color=cyan if j<2 else violet
    g.ellipse((x-2.6,y-2.6,x+2.6,y+2.6),fill=color)
  # Draw footer as an instructional run simulation and progress meter.
  label,detail=steps[idx]
  g.text((156,295),label,font=font_stage,fill=active_color)
  text_x=166+g.textlength(label,font=font_stage)
  g.text((text_x,297),'·  '+detail,font=font_body,fill=white)
  right=170+g.textlength(f'{idx+1}/8',font=font_mono_small)
  g.text((950,297),f'{idx+1}/8',font=font_mono_small,fill=muted,anchor='ra')
  g.rounded_rectangle((24,319,24+952*(i+1)/N,326),radius=4,fill=active_color)
  frames.append(im.quantize(palette=palette,dither=Image.Dither.NONE))
frames[0].save(ROOT/'assets'/'azure-devops-pipeline.gif',save_all=True,append_images=frames[1:],duration=100,loop=0,optimize=True,disposal=1)
for k in (0,18,39,62):
  frames[k].convert('RGB').save(Path('/tmp')/f'azure-pipeline-{k}.png')
