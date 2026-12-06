"""Seçilen üretimin JSON verisinden PNG, TTS ve 18 sn MP4 üretir.
Şablon görselleri üretken görsel modeli değildir; --gorsel-klasoru ile AI arka planları kullanılabilir.
"""
import argparse, asyncio, html, json, re, shutil, subprocess, tempfile, webbrowser, wave, datetime
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import imageio_ffmpeg
ROOT=Path(__file__).resolve().parent
DARK='#102D29'; MINT='#A7F3D0'; CREAM='#F5F3EB'
FF=imageio_ffmpeg.get_ffmpeg_exe()
def ff(*args): subprocess.run([FF,'-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)
def font(size,bold=False):
    for p in [Path('C:/Windows/Fonts')/('arialbd.ttf' if bold else 'arial.ttf'),Path('/usr/share/fonts/truetype/dejavu')/('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')]:
        if p.exists(): return ImageFont.truetype(str(p),size)
    return ImageFont.truetype('DejaVuSans.ttf',size)
def wrap(draw,text,f,maxw):
    lines=[]; line=''
    for word in text.split():
        test=(line+' '+word).strip()
        if line and draw.textlength(test,font=f)>maxw: lines.append(line); line=word
        else: line=test
    if line: lines.append(line)
    return lines
def block(draw,text,xy,maxw,maxh,size,color,bold=False):
    x,y=xy
    for sz in range(size,15,-2):
        f=font(sz,bold); lines=wrap(draw,text,f,maxw); step=int(sz*1.22)
        if len(lines)*step<=maxh and all(draw.textlength(l,font=f)<=maxw for l in lines):
            for i,l in enumerate(lines): draw.text((x,y+i*step),l,font=f,fill=color,anchor='lt')
            return len(lines)*step
    raise ValueError('Görsel için metin fazla uzun: '+text[:80])
def poster(size,title,sub,kind,ident,background=None):
    w,h=size; dark=kind!=2; bg=DARK if dark else CREAM; fg=CREAM if dark else DARK
    im=Image.new('RGB',size,bg); d=ImageDraw.Draw(im)
    def rect(coords,r,fill): d.rounded_rectangle(coords,r,fill=fill)
    def T(x,y,t,s,c,b=False): d.text((x,y),t,font=font(s,b),fill=c,anchor='lt')
    m=int(w*.075); accent=MINT if dark else '#38665B'
    rect((m,m,m+int(w*.065),m+int(w*.065)),12,MINT)
    d.line([(m+int(w*.016),m+int(w*.032)),(m+int(w*.028),m+int(w*.046)),(m+int(w*.052),m+int(w*.019))],fill=DARK,width=max(3,w//150),joint='curve')
    T(m+int(w*.085),m+5,'OdakRota',int(w*.043),fg,True)
    T(m,int(h*.13),'GÜNLÜK PLANLAMA / '+ident,int(w*.023),accent,True)
    box=(m,int(h*.21),w-m,int(h*.55)); x0,y0,x1,y1=box; cx=w//2; cy=(y0+y1)//2
    if background:
        art=ImageOps.fit(Image.open(background).convert('RGB'),(x1-x0,y1-y0),method=Image.Resampling.LANCZOS)
        mask=Image.new('L',art.size); ImageDraw.Draw(mask).rounded_rectangle((0,0,art.width-1,art.height-1),radius=22,fill=255); im.paste(art,(x0,y0),mask)
    elif kind==1:
        for j in range(3):
            y=y0+int((y1-y0)*(.09+j*.29)); hh=int((y1-y0)*.22); x=m+int(w*(.075+j*.035)); xx=w-x
            rect((x,y,xx,y+hh),18,MINT if j==0 else '#24483F'); sq=hh//2
            rect((x+hh//4,y+hh//4,x+hh//4+sq,y+hh//4+sq),8,DARK if j==0 else '#52766B')
            if j==0: d.line([(x+hh//3,y+hh//2),(x+hh//2,y+hh*2//3),(x+hh*2//3,y+hh//3)],fill=MINT,width=max(4,w//140),joint='curve')
            rect((x+hh,y+hh//3,xx-int(w*.13),y+hh//2),5,DARK if j==0 else '#52766B')
    elif kind==2:
        r=min((x1-x0)//2,(y1-y0)//2)-8
        for frac,c in [(1,'#D8E8DB'),(.77,'#B5D8C3'),(.54,DARK),(.32,MINT)]:
            rr=int(r*frac); d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=c)
        d.line([(cx-r*.14,cy),(cx-r*.035,cy+r*.11),(cx+r*.16,cy-r*.13)],fill=DARK,width=max(6,w//85),joint='curve')
    elif kind==3:
        gap=int(w*.012); bw=(x1-x0-gap*6)//7; hh=int((y1-y0)*.55)
        for j,day in enumerate(['P','S','Ç','P','C','C','P']):
            x=x0+j*(bw+gap); y=cy-hh//2; rect((x,y,x+bw,y+hh),12,MINT if j<3 else '#24483F'); d.text((x+bw//2,y+hh//4),day,font=font(int(w*.03),True),fill=DARK if j<3 else CREAM,anchor='mm')
            if j<3: d.line([(x+bw*.22,y+hh*.61),(x+bw*.43,y+hh*.72),(x+bw*.78,y+hh*.49)],fill=DARK,width=max(3,w//180),joint='curve')
    else:
        rr=int(w*.19); d.ellipse((cx-rr,cy-rr,cx+rr,cy+rr),fill=MINT); d.line([(cx-rr*.55,cy),(cx-rr*.12,cy+rr*.42),(cx+rr*.58,cy-rr*.47)],fill=DARK,width=max(8,w//45),joint='curve')
    y=int(h*.60); used=block(d,title,(m,y),w-2*m,int(h*.18),int(w*.069),fg,True)
    block(d,sub,(m,y+used+int(h*.014)),w-2*m,max(25,int(h*.86)-y-used-int(h*.014)),int(w*.034),fg)
    d.line((m,int(h*.89),w-m,int(h*.89)),fill=accent,width=2)
    T(m,int(h*.915),'KURGUSAL MARKA KONSEPTİ',int(w*.022),accent,True)
    return im

def duration(audio,tmp):
    wav=tmp/'probe.wav'; ff('-i',audio,'-ac','1','-ar','16000',wav)
    with wave.open(str(wav),'rb') as f: return f.getnframes()/f.getframerate()

def main():
    a=argparse.ArgumentParser(); a.add_argument('--run',type=Path); a.add_argument('--tts',choices=['edge','espeak','dosya'],required=True); a.add_argument('--ses-dosyasi',type=Path); a.add_argument('--voice',default='tr-TR-EmelNeural'); a.add_argument('--gorsel-klasoru',type=Path); a.add_argument('--open',action='store_true'); args=a.parse_args()
    runs=sorted((ROOT/'ciktilar').glob('*/icerik.json'))
    if not args.run and not runs: a.error('Önce otomasyonu çalıştır.')
    run=(args.run or runs[-1].parent).resolve(); d=json.loads((run/'icerik.json').read_text(encoding='utf-8-sig'))
    from otomasyon import validate
    validate(d); v=d['video']; total=v['sure']; print('Medya kaynağı:',run,flush=True)
    # Şemadaki 4 sahne zamanları sabit 18 sn; farklı toplam varsa oranla ölçekle.
    times=[total*4/18,total*5/18,total*5/18,total*4/18]
    with tempfile.TemporaryDirectory() as td:
        tmp=Path(td); media=tmp/'medya'; media.mkdir(); sources=[]; arts=[]
        for i,g in enumerate(d['gorsel'],1):
            art=None
            if args.gorsel_klasoru:
                art=next((args.gorsel_klasoru/f'G{i}{ext}' for ext in ['.png','.jpg','.jpeg','.webp'] if (args.gorsel_klasoru/f'G{i}{ext}').is_file()),None)
                if art is None: raise FileNotFoundError(f'G{i} AI arka planı eksik.')
                shutil.copyfile(art,media/f'G{i}_kaynak{art.suffix.lower()}')
            arts.append(art)
            poster((1080,1920 if i==3 else 1350),g['baslik'],g['alt'],i,g['id'],art).save(media/f'G{i}.png')
            sources.append({'id':g['id'],'yontem':'Kullanıcı tarafından sağlanan arka plan + Python tipografi' if art else 'Python geometrik şablon + LLM başlık/alt başlık','prompt':g['prompt'],'prompt_gorsel_modeline_iletildi':False})
        print('3 görsel hazır.',flush=True)
        raw=tmp/'raw.mp3'
        if args.tts=='edge':
            import edge_tts
            print('Ses metni çevrimiçi TTS servisine gönderiliyor.',flush=True)
            asyncio.run(edge_tts.Communicate(v['ses'],args.voice).save(str(raw)))
        elif args.tts=='espeak':
            raw=tmp/'raw.wav'; subprocess.run(['espeak','-v','tr','-s','150','-w',str(raw),v['ses']],check=True)
        else:
            if not args.ses_dosyasi or not args.ses_dosyasi.is_file(): a.error('--ses-dosyasi gerekli')
            raw=args.ses_dosyasi.resolve()
        dur=duration(raw,tmp)
        if dur<=0: raise ValueError('Ses kaydı boş.')
        speed=max(1,dur/(total-.35)); filters=[]
        while speed>2: filters.append('atempo=2'); speed/=2
        if speed>1.001: filters.append(f'atempo={speed:.5f}')
        audio=media/'A1_seslendirme.mp3'; ff('-i',raw,*(['-af',','.join(filters)] if filters else []),'-c:a','libmp3lame','-b:a','128k',audio)
        finaldur=duration(audio,tmp)
        if finaldur>total+.05: raise ValueError('Ses videodan uzun; metni kısalt.')
        print('Ses hazır:',round(finaldur,2),'sn',flush=True)
        clips=[]
        for i,(scene,t) in enumerate(zip(v['sahneler'],times)):
            caption=re.sub(r'^\s*\d+\s*[–—-]\s*\d+\s*(?:sn|saniye)?\s*[:.]\s*','',scene,flags=re.I).strip()
            frame=tmp/f'frame{i}.png'; poster((720,1280),caption,'Gününü planla, hedefine odaklan.' if i==3 else '',i+1,'V'+str(i+1),arts[i] if i<3 else None).save(frame)
            clip=tmp/f'clip{i}.mp4'; clips.append(clip)
            ff('-loop','1','-i',frame,'-vf','fps=24,fade=t=in:st=0:d=0.25,format=yuv420p','-t',f'{t:.5f}','-c:v','libx264','-threads','2','-preset','fast',clip)
        concat=tmp/'concat.txt'; concat.write_text('\n'.join(f"file '{x.name}'" for x in clips),encoding='utf-8')
        ff('-f','concat','-safe','0','-i',concat,'-i',audio,'-c:v','copy','-af','apad','-c:a','aac','-t',total,'-movflags','+faststart',media/'V1_tanitim.mp4')
        report={'gorseller':sources,'tts':args.tts,'ses_modeli':args.voice if args.tts=='edge' else args.tts,'ses_suresi':round(finaldur,2),'video_suresi_hedef':total,'video_yontemi':'4 sahneli otomatik montaj; üretken video modeli değil','insan_kontrolu':'Bekliyor','kaynak_icerik':'../icerik.json','uretim_tarihi':datetime.datetime.now().isoformat(timespec='seconds')}
        (media/'medya_raporu.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        e=html.escape
        (media/'medya.html').write_text('<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>OdakRota | Medya merkezi</title><style>body{background:#F5F3EB;color:#102D29;font:16px system-ui;max-width:1050px;margin:30px auto;padding:20px}section{display:flex;flex-wrap:wrap;gap:16px}article{flex:1;min-width:210px}img{width:100%;max-width:320px}video{width:100%;max-width:360px}audio{max-width:100%}</style><h1>OdakRota medya merkezi</h1><p>Kurgusal marka · İnsan onayı bekliyor</p><p><a href="../onizleme.html">İçerik merkezine dön</a></p><section>'+''.join(f'<article><h2>{e(g["id"])} · {e(g["baslik"])}</h2><img src="{g["id"]}.png" alt="{e(g["alt"])}"><p>{e(sources[i]["yontem"])}</p></article>' for i,g in enumerate(d['gorsel']))+'</section><h2>Seslendirme</h2><audio controls src="A1_seslendirme.mp3"></audio><p>'+e(v['ses'])+'</p><h2>Tanıtım videosu</h2><video controls playsinline src="V1_tanitim.mp4"></video><p>Otomatik montaj · yayınlanmadı</p></html>',encoding='utf-8')
        out=run/'medya'; out.mkdir(exist_ok=True)
        for f in media.iterdir(): shutil.copy2(f,out/f.name)
    # Yeni medya eski insan onayını geçersiz kılar.
    review=run/'kontrol.json'; r=json.loads(review.read_text(encoding='utf-8-sig')); r['manuel']={k:False for k in r['manuel']}; r.pop('onay_tarihi',None); r['durum']='İNSAN ONAYI BEKLİYOR' if all(r['otomatik'].values()) else 'DÜZELTME VEYA ONAY BEKLİYOR'; review.write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding='utf-8')
    preview=run/'onizleme.html'; h=preview.read_text(encoding='utf-8-sig'); h=re.sub(r'(<strong class="status">).*?(</strong>)',lambda m:m[1]+html.escape(r['durum'])+m[2],h,count=1)
    h=h.replace('Görsel ve video üretimi bu metin akışının dışında; brief ve senaryo üretimi otomatik. Hiçbir içerik yayınlanmaz.','Multimedya dosyaları hazır; insan incelemesi gerekiyor. Hiçbir içerik yayınlanmaz.')
    if 'medya/medya.html' not in h: h=h.replace('</main>','<h2>Üretilen medya</h2><p><a href="medya/medya.html">3 görsel, seslendirme ve tanıtım videosunu aç</a></p></main>')
    preview.write_text(h,encoding='utf-8'); print('Medya klasörü:',out); print('3 PNG + 1 MP3 + 1 MP4 hazır. İnsan onayı bekliyor.')
    if args.open: webbrowser.open((out/'medya.html').as_uri())
if __name__=='__main__': main()
