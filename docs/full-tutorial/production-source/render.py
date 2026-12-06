"""Manim scene renderer for timed, narrated paper tutorials.

Set TUTORIAL=iec, SCENE_ID=01-01. Sources never fit a learner.
"""
import os,json,math,textwrap
from pathlib import Path
from manim import *
import numpy as np
from queue import Queue as BoundedQueue
import manim.scene.scene_file_writer as file_writer_module

# Limit queued 1080p frames to three (~25 MiB), instead of an unbounded queue.
# This affects presentation encoding only, not the research implementations.
file_writer_module.Queue=lambda:BoundedQueue(maxsize=3)
_open_stream=file_writer_module.SceneFileWriter.open_partial_movie_stream
def _bounded_open(self,*args,**kwargs):
    _open_stream(self,*args,**kwargs)
    self.video_stream.codec_context.thread_count=1
    self.video_stream.codec_context.options={**self.video_stream.codec_context.options,"preset":"veryfast"}
file_writer_module.SceneFileWriter.open_partial_movie_stream=_bounded_open

ROOT=Path(__file__).resolve().parent
config.background_color='#0D1320'
WHITE_='#F3F5FA'; MUTED='#94A3B8'; DIM='#39475D'; BLUE_='#67C7F5'; GOLD='#F1BF70'; MINT='#83E5C4'; RED_='#F18B98'

def txt(s,size=25,color=WHITE_,width=None):
    t=Text(s,font='Avenir Next',font_size=size,color=color)
    if width and t.width>width:t.scale_to_fit_width(width)
    return t

def format_equation(s):
    if len(s)>68 and (r'\quad' in s or r'\qquad' in s):
        s=r'\begin{gathered}'+s.replace(r'\qquad',r'\\').replace(r'\quad',r'\\')+r'\end{gathered}'
    return s

def equation(s,maxwidth=12,maxheight=2.7):
    s=format_equation(s)
    t=MathTex(s,font_size=36,color=WHITE_)
    if t.width>maxwidth:t.scale_to_fit_width(maxwidth)
    if t.height>maxheight:t.scale_to_fit_height(maxheight)
    return t

def edge(a,b,color=DIM):return Line(a,b,color=color,stroke_width=2)

class Walkthrough(Scene):
    def construct(self):
        name=os.environ.get('TUTORIAL','iec');ident=os.environ.get('SCENE_ID','01-01')
        self.project=name
        script=json.loads((ROOT/'output'/f'{name}-timing.json').read_text())
        ch=next(c for c in script['chapters'] if any(s['id']==ident for s in c['scenes']))
        sc=next(s for s in ch['scenes'] if s['id']==ident)
        ci=int(ident.split('-')[0]);self.sc=sc
        brand='INFORMATION EFFICIENT CONTROL'
        kicker=txt(f'{brand}   /   {ci:02}  {ch["title"]}',16,MUTED,width=12.8).move_to([0,3.65,0])
        title=txt(sc['title'],34,width=12.6).move_to([0,2.98,0])
        source=txt(ch['source'],13,MUTED,width=12.8).move_to([0,-3.76,0])
        note=txt(sc['note'],14,MUTED,width=12.5).move_to([0,-2.63,0])
        self.add(kicker,title,source,note)
        self.caption_index=None
        self.caption_group=VGroup()
        self.caption_cache=[]
        for cap in sc['captions']:
            t=txt(textwrap.fill(cap['text'],width=72),22,width=12.4).move_to([0,-3.13,0])
            if t.height>.64:t.scale_to_fit_height(.64)
            self.caption_cache.append(t)
        self.add(self.caption_group)
        self.layout_checks=[]
        visual,animator=self.make_visual(sc)
        ismath=sc['visual']=='math'
        if visual:
            visual.move_to([-3.65,0,0])
            if visual.width>5.6:visual.scale_to_fit_width(5.6)
            if visual.height>4.6:visual.scale_to_fit_height(4.6)
            self.play(FadeIn(visual),run_time=.45)
        else:self.wait(.45)
        # Burned captions are timed to measured narration sentences.
        # The final package also includes selectable subtitles and WebVTT.
        current=None;previous=None
        for i,step in enumerate(sc['steps']):
            self.wait_to(step['start'])
            eq=equation(step['eq'],12.3 if ismath else 6.2,3.0 if ismath else 3.3)
            eq.move_to([0 if ismath else 3.3,.15 if ismath else .25,0])
            if eq.get_left()[0]<-6.9 or eq.get_right()[0]>6.9 or eq.get_top()[1]>2.5 or eq.get_bottom()[1]<-2.45:
                raise ValueError(f'Equation outside safe area: {ident}/{i}')
            self.layout_checks.append(dict(step=i,eq_width=float(eq.width),eq_height=float(eq.height),max_y=float(eq.get_top()[1]),min_y=float(eq.get_bottom()[1])))
            if current is None:self.play(Write(eq),run_time=1.2)
            else:
                if previous:self.remove(previous)
                # Each step retains its needed premises explicitly; do not shrink a whole derivation into a faint ghost.
                # Clear the old formula before revealing the next; no double-exposure of equations.
                self.play(FadeOut(current),run_time=.30)
                self.play(FadeIn(eq),run_time=.55)
            current=eq
            # Motion illustrates an actual relationship, rather than decorative slide transitions.
            if animator:animator(i,visual)
            self.wait_to(step['end'])
        self.wait_to(sc['duration'])
        out=ROOT/'output'/'layout';out.mkdir(exist_ok=True)
        (out/f'{name}-{ident}.json').write_text(json.dumps(self.layout_checks))

    def wait_to(self,t):
        self.refresh_caption()
        while t-self.time>.001:
            boundaries=[v for c in self.sc['captions'] for v in (c['start'],c['end']) if v>self.time+.02]
            stop=min([t]+boundaries)
            frames=max(1,round((stop-self.time)*config.frame_rate))
            self.wait(frames/config.frame_rate)
            self.refresh_caption()

    def refresh_caption(self,*_):
        if not hasattr(self,'caption_group'):return
        index=next((i for i,c in enumerate(self.sc['captions']) if c['start']<=self.time<c['end']),None)
        if index!=self.caption_index:
            self.caption_group.remove(*list(self.caption_group))
            if index is not None:self.caption_group.add(self.caption_cache[index])
            self.caption_index=index

    def play(self,*args,**kwargs):
        if hasattr(self,'caption_group'):self.caption_group.add_updater(self.refresh_caption)
        super().play(*args,**kwargs)
        if hasattr(self,'caption_group'):
            self.caption_group.clear_updaters();self.refresh_caption()

    def make_visual(self,sc):
        from iec_visuals import KINDS,make
        kind=sc['visual']
        if kind in KINDS:return make(self,sc)
        if kind=='math':return None,None
        if kind not in ('cards','timeline'):raise ValueError(f'Unknown visual {kind}')
        g=VGroup();boxes=[]
        for j,label in enumerate(sc.get('labels',['Observe','Model','Evaluate','Interpret'])):
            box=RoundedRectangle(width=4.9,height=.67,corner_radius=.12,color=DIM,stroke_width=1.8).move_to([0,1.65-j*1.05,0])
            g.add(box,txt(label,21,WHITE_,width=4.5).move_to(box));boxes.append(box)
            if j:g.add(Arrow(boxes[j-1].get_bottom(),box.get_top(),buff=.06,color=DIM,stroke_width=2,max_tip_length_to_length_ratio=.3))
        def animate(i,vis):
            for j,box in enumerate(boxes):self.play(box.animate.set_stroke([BLUE_,GOLD,MINT,RED_][j%4],width=3),run_time=.28)
        return g,animate
