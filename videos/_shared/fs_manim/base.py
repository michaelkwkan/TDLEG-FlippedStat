import csv, json, pathlib
from manim import *
from .style import *

class FSVideo(MovingCameraScene):
    """Beat-timed base scene. Subclass sets VIDEO_DIR; beats.csv durations drive timing."""
    VIDEO_DIR=None
    TIME_SCALES={}  # beat_id -> run_time multiplier; stretch motion to fill beat, avoid frozen tails
    CANVAS=PAPER    # scene may override, e.g. SLATE dark canvas
    def setup(self):
        self.camera.background_color=self.CANVAS
        d=pathlib.Path(self.VIDEO_DIR)
        self.values=json.loads((d/"values.json").read_text())
        with open(d/"beats.csv") as f: self.beats=list(csv.DictReader(f))
        self._beat_i=-1; self._elapsed=0.0
    # --- timing ---
    def start_beat(self,i):
        self._beat_i=i; self._elapsed=0.0; self._beat_start_time=self.time
        self._scale=self.TIME_SCALES.get(self.beats[i]["beat_id"],1.0)
    def play_t(self,*anims,run_time=1.0,**kw):
        run_time=run_time*getattr(self,"_scale",1.0)
        self.play(*anims,run_time=run_time,**kw); self._elapsed+=run_time
    def wait_t(self,t):
        if t>0: self.wait(t); self._elapsed+=t
    def end_beat(self):
        dur=float(self.beats[self._beat_i]["duration_s"])
        print(f"beat elapsed {self.beats[self._beat_i]['beat_id']}: animation {self._elapsed:.1f}s / beat {dur:.1f}s")
        actual=self.time-self._beat_start_time  # frame rounding makes actual > accounted
        print(f"beat actual {self.beats[self._beat_i]['beat_id']}: {actual:.2f}s / beat {dur:.1f}s")
        rem=dur-actual
        if rem>0.05: self.wait(rem)
        self._elapsed=dur
    def clear_all(self,run_time=0.6):
        if self.mobjects: self.play_t(*[FadeOut(m) for m in list(self.mobjects)],run_time=run_time)
    # --- common elements (bottom 15% kept clear for captions) ---
    def heading(self,text,color=NAVY,size=40):
        h=Text(text,font=FONT,color=color,weight=BOLD).scale(size/48)
        if h.width>12.5: h.scale(12.5/h.width)
        h.to_edge(UP,buff=0.45); return h
    def body(self,text,size=32,color=INK,width=12.0):
        t=Text(text,font=FONT,color=color,line_spacing=1.15).scale(size/48)
        if t.width>width: t.scale(width/t.width)
        return t
    def predict_card(self,question):
        box=RoundedRectangle(corner_radius=0.25,width=11.5,height=3.4,fill_color=LIGHT,fill_opacity=1,stroke_color=NAVY,stroke_width=4)
        q=self.body(question,size=36,color=NAVY,width=10.5)
        pause=Text("Pause and make a guess.",font=FONT,color=AMBER,weight=BOLD).scale(0.62)
        g=VGroup(box,q,pause); q.move_to(box.get_center()+UP*0.45); pause.move_to(box.get_center()+DOWN*1.05)
        return g
    def takeaway_card(self,text,pointer):
        box=RoundedRectangle(corner_radius=0.25,width=12.0,height=3.6,fill_color=NAVY,fill_opacity=1,stroke_color=NAVY)
        t=Text(text,font=FONT,color=WHITE,weight=BOLD,line_spacing=1.2).scale(0.72)
        if t.width>11: t.scale(11/t.width)
        p=Text(pointer,font=FONT,color=LIGHT).scale(0.5)
        if p.width>11: p.scale(11/p.width)
        g=VGroup(box,t,p); t.move_to(box.get_center()+UP*0.55); p.move_to(box.get_center()+DOWN*1.15)
        return g
    def curve(self,axes,xs,ys,color=BLUE,width=6):
        pts=[axes.c2p(x,y) for x,y in zip(xs,ys)]
        vm=VMobject(color=color,stroke_width=width); vm.set_points_smoothly(pts); return vm
    def label(self,text,color=INK,size=28,weight=NORMAL):
        return Text(text,font=FONT,color=color,weight=weight).scale(size/48)

    def axis_tick_labels(self, ax, xs, ys):
        g=VGroup()
        for x in xs:
            g.add(self.label(str(x),size=22,color=INK).move_to(ax.c2p(x,ax.y_range[0])+DOWN*0.28))
        for y in ys:
            g.add(self.label(str(y),size=22,color=INK).move_to(ax.c2p(ax.x_range[0],y)+LEFT*0.38))
        return g

    def bullets(self, lines, size=34, color=INK, buff=0.42):
        items=VGroup()
        for ln in lines:
            dot=Dot(radius=0.07,color=BLUE)
            tx=self.body(ln,size=size,color=color,width=11.0)
            row=VGroup(dot,tx); dot.next_to(tx,LEFT,buff=0.25)
            items.add(row)
        items.arrange(DOWN,buff=buff,aligned_edge=LEFT)
        return items
    def flow(self, labels, colors=None, box_w=3.4, box_h=1.5, size=30):
        colors=colors or [BLUE]*len(labels)
        g=VGroup(); boxes=[]
        for lab,col in zip(labels,colors):
            box=RoundedRectangle(corner_radius=0.18,width=box_w,height=box_h,fill_color=LIGHT,fill_opacity=1,stroke_color=col,stroke_width=4)
            tx=self.body(lab,size=size,color=NAVY,width=box_w-0.35)
            tx.move_to(box.get_center()); grp=VGroup(box,tx); boxes.append(grp); g.add(grp)
        g.arrange(RIGHT,buff=0.85)
        arrows=VGroup()
        for a,b in zip(boxes,boxes[1:]):
            arrows.add(Arrow(a.get_right(),b.get_left(),buff=0.12,color=NAVY,stroke_width=5))
        return VGroup(g,arrows)
    def bars(self, labels, heights, colors=None, max_h=3.6, width=1.1, fmt="{:.2f}"):
        colors=colors or [BLUE]*len(labels)
        mx=max(heights) if heights else 1
        g=VGroup(); xs=[]
        for i,(lab,h,col) in enumerate(zip(labels,heights,colors)):
            bh=max_h*h/mx if mx else 0.1
            rect=Rectangle(width=width,height=max(bh,0.06),fill_color=col,fill_opacity=0.9,stroke_color=col)
            rect.move_to([i*(width+0.7),max(bh,0.06)/2,0])
            val=self.label(fmt.format(h),size=26,color=NAVY,weight=BOLD).next_to(rect,UP,buff=0.12)
            name=self.label(lab,size=25,color=INK).next_to(rect,DOWN,buff=0.15)
            g.add(VGroup(rect,val,name))
        g.center(); return g
