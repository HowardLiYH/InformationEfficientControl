"""Original Manim explanatory schematics, never simulator or research rollouts."""
from manim import *
import numpy as np
BLUE='#67C7F5';GOLD='#F1BF70';MINT='#83E5C4';RED='#F18B98';WHITE='#F3F5FA';MUTED='#94A3B8';DIM='#39475D'
KINDS={'pusht','angle','worldmodel','graph','cem','hits','branch','valuebars','banks','coins','cohort','effects','interval','broad'}
def text(s,size=21,color=WHITE,width=5.2):
 t=Text(s,font='Avenir Next',font_size=size,color=color)
 if t.width>width:t.scale_to_fit_width(width)
 return t
def box(label,center,w=4.8,h=.65,color=BLUE):
 r=RoundedRectangle(width=w,height=h,corner_radius=.09,stroke_color=color,fill_color='#172235',fill_opacity=1).move_to(center)
 return VGroup(r,text(label,20,width=w-.3).move_to(r))
def make(scene,sc):
 kind=sc['visual'];g=VGroup();highlight=[]
 def animate(i,vis):
  if highlight:scene.play(Indicate(highlight[min(i,len(highlight)-1)],color=MINT,scale_factor=1.025),run_time=.7)
 if kind=='pusht':
  def tee(color):return Polygon(np.array([-1.,.5,0]),np.array([1.,.5,0]),np.array([1.,0,0]),np.array([.3,0,0]),np.array([.3,-1.,0]),np.array([-.3,-1.,0]),np.array([-.3,0,0]),np.array([-1.,0,0]),color=color,stroke_width=2).set_fill(color,opacity=.16)
  boundary=RoundedRectangle(width=5.3,height=4.2,corner_radius=.15,color=DIM)
  goal=tee(MINT).scale(.7).move_to([1,1,0]);block=tee(BLUE).scale(.7).rotate(-.25).move_to([-.7,-.25,0]);pusher=Circle(radius=.17,color=GOLD,fill_color=GOLD,fill_opacity=1).move_to([-1.4,-1.5,0])
  route=DashedVMobject(CubicBezier(pusher.get_center(),np.array([-.1,-1.3,0]),np.array([-.4,.1,0]),np.array([.4,.6,0])),num_dashes=14,color=GOLD)
  g.add(boundary,goal,block,pusher,route,text('goal',18,MINT).next_to(goal,UP,buff=.12),text('pusher',17,GOLD).next_to(pusher,LEFT,buff=.1),text('Schematic contact geometry',17,MUTED).move_to([0,-2.4,0]))
  def animate(i,vis):
   if i==0:scene.play(pusher.animate.shift(.25*UP+.25*RIGHT),run_time=1.2)
   elif i==1:scene.play(block.animate.shift(.3*RIGHT+.25*UP).rotate(.10),run_time=1.2)
   else:scene.play(Indicate(goal,color=MINT,scale_factor=1.03),run_time=.8)
 elif kind=='angle':
  c=Circle(radius=1.65,color=DIM);origin=np.array([0,.15,0]);c.move_to(origin)
  a=Arrow(origin,origin+1.65*np.array([np.cos(np.deg2rad(179)),np.sin(np.deg2rad(179)),0]),buff=0,color=BLUE)
  b=Arrow(origin,origin+1.65*np.array([np.cos(np.deg2rad(-179)),np.sin(np.deg2rad(-179)),0]),buff=0,color=MINT)
  g.add(c,a,b,text('+179°',22,BLUE).move_to([-1.7,.85,0]),text('−179°',22,MINT).move_to([-1.7,-.65,0]),text('Short wrapped gap: 2°',22,GOLD).move_to([0,-2.25,0]));highlight=[a,b]
 elif kind=='worldmodel':
  labels=['Observed history + goal','Frozen encoder','Action-conditioned rollout','Score → act → observe']
  if sc['title']=='A representation must preserve the right distinctions':labels=['Physical state x','Projection z = Lx','Transition x⁺ = Ax + Bu','Projected future z⁺']
  bs=[box(l,[0,1.65-j*1.05,0],color=[BLUE,MINT,GOLD,BLUE][j]) for j,l in enumerate(labels)]
  g.add(*bs)
  for a,b in zip(bs,bs[1:]):g.add(Arrow(a.get_bottom(),b.get_top(),buff=.08,color=DIM,max_tip_length_to_length_ratio=.4))
  highlight=bs
 elif kind=='graph':
  pts=[[-2,1.5,0],[-1.7,.5,0],[-1.5,-.8,0],[-.6,-1.4,0],[.7,-1.4,0],[1.6,-.5,0],[1.85,.8,0],[2,1.5,0]]
  nodes=[Dot(p,radius=.075,color=BLUE) for p in pts];edges=[Line(a,b,color=BLUE,stroke_width=3) for a,b in zip(pts,pts[1:])]
  direct=DashedLine(pts[0],pts[-1],color=RED,dash_length=.12)
  g.add(*edges,*nodes,direct,text('q',24,GOLD).next_to(nodes[0],UP),text('g',24,MINT).next_to(nodes[-1],UP),text('straight shortcut',17,RED).move_to([0,1.8,0]),text('follow local graph edges',19,BLUE).move_to([0,-2.1,0]))
  def animate(i,vis):scene.play(LaggedStart(*[ShowPassingFlash(e.copy().set_color(GOLD),time_width=.8) for e in edges],lag_ratio=.13),run_time=1.7)
 elif kind=='cem':
  ax=Axes(x_range=[-3,3,1],y_range=[0,1.4,.5],x_length=5,y_length=3,tips=False,axis_config={'color':DIM,'stroke_width':1.5}).move_to([0,0,0])
  curve=ax.plot(lambda x:np.exp(-x*x/2)/np.sqrt(2*np.pi),x_range=[-3,3],color=BLUE)
  g.add(ax,curve,text('One action coordinate',20,MUTED).move_to([0,-2.2,0]),text('Sample → score → refit',22,GOLD).move_to([0,2,0]))
  dots=VGroup(*[Dot(ax.c2p(x,0),color=GOLD,radius=.065) for x in [-1.7,-.9,-.2,.15,.4,.7,1.3,1.9]])
  g.add(dots)
  def animate(i,vis):
   if i==0:scene.play(LaggedStart(*[Indicate(d,color=GOLD,scale_factor=1.5) for d in dots],lag_ratio=.08),run_time=1)
   elif i==1:
    target=ax.plot(lambda x:np.exp(-((x-.4)/.6)**2/2)/(.6*np.sqrt(2*np.pi)),x_range=[-3,3],color=MINT)
    scene.play(Transform(curve,target),run_time=1.4)
   else:scene.play(Indicate(curve,color=MINT,scale_factor=1.02),run_time=.8)
 elif kind in ('hits','cohort'):
  n=20 if kind=='cohort' else 16;cols=5 if n==20 else 4;cells=[]
  for j in range(n):
   x=(j%cols-(cols-1)/2)*.72;y=1.1-(j//cols)*.72
   color=GOLD if kind=='cohort' and j>=16 else (MINT if kind=='hits' and j<5 and 'Zero hits' not in sc['title'] else BLUE if kind=='cohort' else DIM)
   r=RoundedRectangle(width=.55,height=.55,corner_radius=.06,color=color,fill_color=color,fill_opacity=.18).move_to([x,y,0]);cells.append(r);g.add(r)
  label='16 unchanged · 4 changed' if kind=='cohort' else ('0 observed hits / 16 trials' if 'Zero hits' in sc['title'] else 'Illustrative seed outcomes')
  g.add(text(label,21,GOLD if kind=='cohort' else MUTED).move_to([0,-2.2,0]))
  highlight=[VGroup(*cells[:len(cells)//2]),VGroup(*cells[len(cells)//2:])]
 elif kind=='branch':
  root=box('Execute fixed prefix',[0,1.65,0],w=4.8,color=BLUE)
  left=box('Hit: value 1',[-1.4,-.1,0],w=2.5,color=MINT);right=box('Still active',[1.4,-.1,0],w=2.5,color=GOLD)
  bottom=box('Replan under the fixed policy',[0,-1.8,0],w=4.8,color=GOLD)
  g.add(root,left,right,bottom,Arrow(root.get_bottom(),left.get_top(),buff=.12,color=MINT),Arrow(root.get_bottom(),right.get_top(),buff=.12,color=GOLD),Arrow(right.get_bottom(),bottom.get_top()+RIGHT,buff=.12,color=GOLD));highlight=[root,left,right]
 elif kind=='valuebars':
  ax=Axes(x_range=[0,1,.2],y_range=[0,3,1],x_length=4.1,y_length=2.5,tips=False,axis_config={'color':DIM}).move_to([.3,0,0])
  g.add(ax,text('Continuation probability',20,MUTED).move_to([0,2,0]))
  for label,y,v,color in [('a',2,.2,BLUE),('b',1,.8,MINT)]:
   bar=Line(ax.c2p(0,y),ax.c2p(v,y),stroke_width=23,color=color);g.add(bar,text(label,25,color).next_to(bar,LEFT),text(str(v),21,color).next_to(bar,RIGHT));highlight.append(bar)
  g.add(text('Illustrative values',18,MUTED).move_to([0,-2.1,0]))
 elif kind=='banks':
  bs=[box(l,[0,y,0],color=c) for l,y,c in [('Estimation: 9000–9015',1.55,BLUE),('Freeze selected prefix',.2,GOLD),('Assessment: 10000–10015',-1.15,MINT)]]
  g.add(*bs)
  for a,b in zip(bs,bs[1:]):g.add(Arrow(a.get_bottom(),b.get_top(),buff=.15,color=DIM))
  g.add(text('Same suffix policy in both arms',18,MUTED).move_to([0,-2.25,0]));highlight=bs
 elif kind=='coins':
  for j,(a,b) in enumerate([(0,0),(0,1),(1,0),(1,1)]):
   y=1.5-j*.95;r=box(f'({a}, {b})     maximum = {max(a,b)}',[0,y,0],color=MINT if max(a,b) else DIM);g.add(r);highlight.append(r)
  g.add(text('Four equally likely toy outcomes',17,MUTED).move_to([0,-2.35,0]))
 elif kind=='effects':
  ax=Axes(x_range=[-10,70,20],y_range=[0,5,1],x_length=4.2,y_length=3.2,tips=False,axis_config={'color':DIM}).move_to([.55,0,0]);g.add(ax)
  for label,y,v in [('10422',4,62.5),('12224',3,43.75),('12529',2,-6.25),('13660',1,31.25)]:
   color=MINT if v>0 else RED;bar=Line(ax.c2p(0,y),ax.c2p(v,y),color=color,stroke_width=16);g.add(bar,text(label,16,MUTED).move_to(ax.c2p(-23,y)),text(f'{v:+.2f}',17,color).next_to(bar,RIGHT,buff=.1));highlight.append(bar)
  g.add(text('Fresh source differences (points)',17,MUTED).move_to([0,-2.35,0]))
 elif kind=='interval':
  ax=NumberLine(x_range=[-10,20,10],length=5,color=DIM,include_numbers=True,font_size=18).move_to([0,-.2,0]);g.add(ax)
  lo,hi=-6.262345,14.362366
  ci=Line(ax.n2p(lo),ax.n2p(hi),color=MINT,stroke_width=5);dot=Dot(ax.n2p(6.5625),color=GOLD,radius=.1)
  g.add(ci,dot,Line(ax.n2p(0)+UP*1.1,ax.n2p(0)+DOWN*.7,color=RED,stroke_width=2),text('20 active contexts: 95% interval',22,MINT).move_to([0,1.6,0]),text('−6.26         +6.56         +14.36',18,MUTED).move_to([0,.8,0]),text('Percentage-point effect',19,MUTED).move_to([0,-1.5,0]));highlight=[dot,ci]
 elif kind=='broad':
  ax=Axes(x_range=[0,40,10],y_range=[0,3,1],x_length=4.4,y_length=2.7,tips=False,axis_config={'color':DIM}).move_to([.2,0,0]);g.add(ax)
  for lab,y,v,color in [('U',2,20,BLUE),('G',1,77/240*100,MINT)]:
   b=Line(ax.c2p(0,y),ax.c2p(v,y),color=color,stroke_width=28);g.add(b,text(lab,22,color).next_to(b,LEFT),text(f'{v:.1f}%',20,color).next_to(b,RIGHT));highlight.append(b)
  g.add(text('240 runs per controller',21,MUTED).move_to([0,2,0]),text('120 sources × 2 paired seeds',18,MUTED).move_to([0,-2.2,0]))
 return g,animate
