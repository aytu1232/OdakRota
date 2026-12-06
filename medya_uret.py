"""AI yardımıyla yazılmış tasarım şablonu. Pillow, espeak ve ffmpeg gerektirir; isteğe bağlı."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import json, subprocess, tempfile, os
ROOT=Path(__file__).resolve().parent; OUT=ROOT/'ornek_icerikler'; OUT.mkdir(exist_ok=True)
D=json.loads((ROOT/'ornek_icerik.json').read_text(encoding='utf-8'))
DARK='#102D29'; MINT='#A7F3D0'; CREAM='#F5F3EB'; WHITE='#FFFFFF'
def font(n,bold=False):
    paths=[f'/usr/share/fonts/truetype/dejavu/DejaVuSans{"-Bold" if bold else ""}.ttf',f'C:/Windows/Fonts/{"arialbd" if bold else "arial"}.ttf']
    for p in paths:
        if Path(p).exists(): return ImageFont.truetype(p,n)
    raise RuntimeError('Arial veya DejaVu Sans gerekli')
def graphic(size,title,sub,kind,idx):
    w,h=size; scale=w/1080; dark=kind!=2; bg=DARK if dark else CREAM; fg=CREAM if dark else DARK
    im=Image.new('RGB',size,bg); g=ImageDraw.Draw(im)
    def pos(x,y):return (int(x*scale),int(y*h/1350))
    def text(x,y,s,n,color,b=False):g.text(pos(x,y),s,font=font(int(n*scale),b),fill=color,anchor='lt')
    def rect(x,y,x2,y2,r,c,outline=None):g.rounded_rectangle((*pos(x,y),*pos(x2,y2)),radius=int(r*scale),fill=c,outline=outline,width=max(1,int(3*scale)))
    def line(points,c,width):g.line([pos(*p) for p in points],fill=c,width=int(width*scale),joint='curve')
    rect(70,66,144,140,22,MINT); line([(88,103),(105,120),(129,86)],DARK,8)
    text(165,80,'OdakRota',40,fg,True); text(70,178,'GÜNLÜK PLANLAMA  /  '+idx,23,MINT if dark else '#38665B',True)
    if kind==1:
        for j in range(3):
            y=275+j*117; rect(145+j*38,y,925-j*38,y+89,18, MINT if j==0 else '#24483F'); rect(177+j*38,y+22,224+j*38,y+67,9,DARK if j==0 else '#52766B');
            if j==0:line([(185,y+43),(196,y+55),(216,y+31)],MINT,6)
            rect(256+j*38,y+32,690-j*38,y+51,6,DARK if j==0 else '#52766B')
    elif kind==2:
        for radius,c in [(245,'#D8E8DB'),(190,'#B5D8C3'),(133,DARK),(79,MINT)]:
            x,y=540,455;g.ellipse((*pos(x-radius,y-radius*.75),*pos(x+radius,y+radius*.75)),fill=c)
        line([(505,453),(532,480),(579,425)],DARK,13)
    elif kind==3:
        for j,day in enumerate(['P','S','Ç','P','C','C','P']):
            x=91+j*130; rect(x,340,x+108,510,14,MINT if j<4 else '#24483F'); text(x+36,360,day,32,DARK if j<4 else CREAM,True)
            if j<4:line([(x+27,440),(x+43,458),(x+79,418)],DARK,8)
        text(91,560,'Bir haftayı geride bırakırken…',30,MINT)
    else:
        rect(190,295,890,590,36,MINT); line([(380,443),(500,525),(705,359)],DARK,24)
    import textwrap
    lines=textwrap.wrap(title, width=22); y=745
    for s in lines: text(70,y,s,70,fg,True);y+=88
    for s in textwrap.wrap(sub,width=42): text(72,y+25,s,35,fg);y+=48
    line([(72,1170),(1008,1170)],'#52766B' if dark else '#A3B6A8',2)
    text(72,1202,'Gününü planla, hedefine odaklan.',28,fg)
    text(72,1250,'KURGUSAL MARKA KONSEPTİ',20,MINT if dark else '#38665B',True)
    return im
for i,x in enumerate(D['gorsel'],1):
    graphic((1080,1920 if i==3 else 1350),x['baslik'],x['alt'],i,'0'+str(i)).save(OUT/f'G{i}.png')
# Türkçe klasik TTS: yapay ses örneği, doğal sinir ağı sesi değil.
with tempfile.TemporaryDirectory() as tmp:
    tmp=Path(tmp); wav=tmp/'ses.wav'
    subprocess.run(['espeak','-v','tr','-s','150','-w',str(wav),D['video']['ses']],check=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(wav),str(OUT/'A1_seslendirme.mp3')],check=True)
    frames=[('Gününü doldurmak zorunda değilsin.','Önemli olana yer aç.',1),('Bir öncelik seç.','Bugün en önemli olan ne?',2),('Küçük bir adımla başla.','İşini parçalara ayır.',3),('OdakRota','Gününü planla, hedefine odaklan.',4)]
    clips=[]
    for i,(t,s,k) in enumerate(frames):
        p=tmp/f'{i}.png'; graphic((720,1280),t,s,k,'V'+str(i+1)).save(p)
        clip=tmp/f'{i}.mp4'; clips.append(clip)
        subprocess.run(['ffmpeg','-loglevel','error','-y','-loop','1','-i',str(p),'-vf','fps=24,fade=t=in:st=0:d=0.3,format=yuv420p','-t',str([4,5,5,4][i]),'-c:v','libx264','-threads','2','-preset','fast',str(clip)],check=True)
    concat=tmp/'concat.txt'; concat.write_text('\n'.join(f"file '{x.as_posix()}'" for x in clips))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',str(concat),'-i',str(OUT/'A1_seslendirme.mp3'),'-c:v','copy','-af','apad','-c:a','aac','-t','18','-movflags','+faststart',str(OUT/'V1_tanitim.mp4')],check=True)
