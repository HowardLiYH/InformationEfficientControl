"""Compile every equation, inspect text geometry and export review frames."""
import json,hashlib,textwrap,sys,importlib.util,shutil,itertools
from pathlib import Path
import render
from manim import config,Scene,Text
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parent
config.pixel_width=1920;config.pixel_height=1080;config.frame_rate=30
config.media_dir=str(ROOT/'output/equation-cache')
data=json.loads((ROOT/'output/iec-timing.json').read_text())
assert sum('duration' in s for c in data['chapters'] for s in c['scenes'])==46, 'Narration incomplete'
assert sum(len(s['steps']) for c in data['chapters'] for s in c['scenes'])==122
OUT=ROOT/'output/review';OUT.mkdir(exist_ok=True)
(OUT/'frames').mkdir(exist_ok=True);(OUT/'sheets').mkdir(exist_ok=True)
(ROOT/'output/iec/equations').mkdir(exist_ok=True)
def bounds(o):return [float(o.get_left()[0]),float(o.get_bottom()[1]),float(o.get_right()[0]),float(o.get_top()[1])]
def overlap(a,b):return min(a[2],b[2])>max(a[0],b[0])+.005 and min(a[3],b[3])>max(a[1],b[1])+.005
issues=[];frames=[];eqs=[];caps=0;visuals=[]
for ci,ch in enumerate(data['chapters'],1):
 for sc in ch['scenes']:
  objects=[render.txt(f'INFORMATION EFFICIENT CONTROL   /   {ci:02}  {ch["title"]}',16,render.MUTED,width=12.8).move_to([0,3.65,0]),render.txt(sc['title'],34,width=12.6).move_to([0,2.98,0]),render.txt(ch['source'],13,render.MUTED,width=12.8).move_to([0,-3.76,0]),render.txt(sc['note'],14,render.MUTED,width=12.5).move_to([0,-2.63,0])]
  scene=render.Walkthrough();scene.project='iec';scene.sc=sc
  v,fn=scene.make_visual(sc)
  if v:
   v.move_to([-3.65,0,0])
   if v.width>5.6:v.scale_to_fit_width(5.6)
   if v.height>4.6:v.scale_to_fit_height(4.6)
   objects.append(v)
   labels=[o for o in v.get_family() if isinstance(o,Text)]
   for a,b in itertools.combinations(labels,2):
    if overlap(bounds(a),bounds(b)):issues.append([sc['id'],'diagram labels overlap',a.text,b.text])
  static=objects[:4]
  for cap in sc['captions']:
   caps+=1;t=render.txt(textwrap.fill(cap['text'],width=72),22,width=12.4).move_to([0,-3.13,0])
   if t.height>.64:t.scale_to_fit_height(.64)
   for j,o in enumerate(static):
    if overlap(bounds(t),bounds(o)):issues.append([sc['id'],'caption/static',j])
   if cap['end']<=cap['start'] or cap['end']>sc['duration']+.04:issues.append([sc['id'],'caption timing'])
  cap=render.txt(textwrap.fill(max(sc['captions'],key=lambda c:len(c['text']))['text'],width=72),22,width=12.4).move_to([0,-3.13,0])
  if cap.height>.64:cap.scale_to_fit_height(.64)
  for j,st in enumerate(sc['steps']):
   eq=render.equation(st['eq'],12.3 if sc['visual']=='math' else 6.2,3.0 if sc['visual']=='math' else 3.3)
   eq.move_to([0 if sc['visual']=='math' else 3.3,.15 if sc['visual']=='math' else .25,0])
   b=bounds(eq)
   for oi,o in enumerate(static+[cap]+([v] if v else [])):
    if overlap(b,bounds(o)):issues.append([sc['id'],j,'equation collision',oi])
   if b[0]<-6.9 or b[2]>6.9 or b[1]<-2.45 or b[3]>2.5:issues.append([sc['id'],j,'equation outside safe area'])
   key=hashlib.sha256(st['eq'].encode()).hexdigest()[:16]
   shutil.copyfile(eq.file_name,ROOT/'output/iec/equations'/f'{key}.svg')
   eqs.append(dict(scene=sc['id'],step=j,equation=st['eq'],bounds=b,svg=key+'.svg'))
   scene.camera.reset();scene.camera.capture_mobjects(objects+[eq,cap])
   dest=OUT/'frames'/f'{sc["id"]}-{j:02}.jpg';scene.camera.get_image().convert("RGB").save(dest,quality=90)
   frames.append(dict(scene=sc['id'],step=j,path=str(dest),title=sc['title']))
  print('PREFLIGHT',sc['id'],sc['title'],flush=True)
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',21)
for offset in range(0,len(frames),6):
 sheet=Image.new('RGB',(1920,1704),'#ffffff');d=ImageDraw.Draw(sheet)
 for k,row in enumerate(frames[offset:offset+6]):
  x=k%2*960;y=k//2*568
  with Image.open(row['path']) as im:sheet.paste(im.resize((960,540)),(x,y+28))
  d.text((x+6,y+2),f'{row["scene"]} · step {row["step"]+1} · {row["title"]}',font=font,fill='black')
 sheet.save(OUT/'sheets'/f'{offset//6+1:02}.jpg',quality=90)
report=dict(scenes=sum(len(c['scenes']) for c in data['chapters']),equations=len(eqs),captions=caps,issues=issues,checks='Static equation/caption/header/footer/diagram separation and diagram-label rectangles. Animation states are verified separately.')
(OUT/'preflight.json').write_text(json.dumps(report,indent=2));(OUT/'equations.json').write_text(json.dumps(eqs,indent=2));(OUT/'frames.json').write_text(json.dumps(frames,indent=2))
print(json.dumps(report,indent=2))
assert not issues,issues
