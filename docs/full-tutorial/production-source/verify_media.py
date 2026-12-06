"""Validate published encodings and export actual frames for human review."""
from pathlib import Path
import json,subprocess,hashlib,re,sys
ROOT=Path(__file__).resolve().parent; (ROOT/'audit').mkdir(exist_ok=True);P=ROOT;OUT=P/'output/iec';FF='/opt/homebrew/bin/ffmpeg';FP='/opt/homebrew/bin/ffprobe'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for c in iter(lambda:f.read(1048576),b''):h.update(c)
 return h.hexdigest()
def main():
 manifest=json.loads((OUT/'production.json').read_text());timing=json.loads((P/'output/iec-timing.json').read_text());scenes=[s for c in timing['chapters'] for s in c['scenes']]
 assert len(scenes)==46
 rows=[]
 for slug,duration,nch in [('full-tutorial',manifest['duration'],10)]+[(f'chapter-{c["number"]:02}',c['end']-c['start'],1) for c in manifest['chapters']]:
  file=OUT/(slug+'.mp4');probe=json.loads(subprocess.check_output([FP,'-v','error','-show_streams','-show_format','-show_chapters','-of','json',str(file)]))
  streams={s['codec_type']:s for s in probe['streams']}
  v,a=streams['video'],streams['audio']
  assert v['width']==1920 and v['height']==1080 and v['r_frame_rate']=='30/1'
  assert v['codec_name']=='h264' and a['codec_name']=='aac' and int(a['sample_rate'])==48000
  assert streams['subtitle']['codec_name']=='mov_text'
  assert len(probe['chapters'])==nch
  assert abs(float(probe['format']['duration'])-duration)<.12
  assert abs(float(v['duration'])-float(a['duration']))<.12
  cues=re.findall(r'(\d+:\d+:\d+\.\d+) --> (\d+:\d+:\d+\.\d+)',(OUT/(slug+'.vtt')).read_text())
  def seconds(t):h,m,s=t.split(':');return int(h)*3600+int(m)*60+float(s)
  last=0
  for start,end in cues:
   start,end=seconds(start),seconds(end);assert start>=last-.001 and end>start and end<=duration+.05;last=end
  log=OUT/'logs'/(slug+'-decode.log')
  with log.open('w') as f:subprocess.run([FF,'-v','error','-threads','1','-i',str(file),'-map','0:v:0','-map','0:a:0','-threads','1','-f','null','-'],stdout=f,stderr=subprocess.STDOUT,check=True)
  assert not log.read_text().strip(),log.read_text()
  rows.append(dict(file=file.name,duration=float(probe['format']['duration']),bytes=file.stat().st_size,sha256=sha(file),chapters=nch,captions=len(cues),decode='all video and audio frames decoded without error'))
  print('VERIFIED',file.name,flush=True)
 assert sum(s['duration'] for s in scenes)==manifest['duration']
 # Rendered holds plus transition/animation states, kept outside Git.
 frames=P/'output/review/actual';frames.mkdir(exist_ok=True);offset=0;index=[]
 for s in scenes:
  times=[('first',min(s['steps'][0]['start']+4,s['steps'][0]['end']-.3)),('last',s['steps'][-1]['end']-.5)]
  if s['visual'] in {'pusht','cem','graph','effects','interval'}:times.append(('motion',s['steps'][0]['start']+1.6))
  for label,t in times:
   dest=frames/f'{s["id"]}-{label}.jpg'
   subprocess.run([FF,'-v','error','-y','-threads','1','-ss',f'{offset+t:.4f}','-i',str(OUT/'full-tutorial.mp4'),'-frames:v','1','-threads','1','-update','1',str(dest)],check=True)
   index.append(dict(scene=s['id'],state=label,time=offset+t,path=str(dest)))
  offset+=s['duration']
 (P/'output/review/actual-frames.json').write_text(json.dumps(index,indent=2))
 report=dict(videos=rows,complete_decode=True,actual_frames_exported=len(index),manual_visual_review='pending',scientific_experiments_run=False)
 (ROOT/'audit/media-verification.json').write_text(json.dumps(report,indent=2))
 print('Media checks passed; exported',len(index),'frames for visual inspection.')
if __name__=='__main__':main()
