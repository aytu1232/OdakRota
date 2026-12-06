"""V4: bağımsız düz metin parçaları, Python ile birleştirme ve dürüst kontrol."""
import argparse, copy, datetime, json, shutil, sys, webbrowser, urllib.request, urllib.error, re
from pathlib import Path
import otomasyon as core

BLOG_RULES=('Blog en az 250 kelime','SEO anahtar kelimesi başlıkta ve metinde')
VOICE_RULE='Ses metni 25–35 kelime'
RISK_RULE='Yüzde / garanti / indirme çağrısı taraması'
KEYWORD='günlük plan'
TOPICS=[('Giriş','Günlük plan kavramını açıkla; yoğun bir günün başında yapılabilecek hazırlığı anlat.'),('Öncelik','Bir öncelik seçme ve görevleri küçük parçalara ayırma yöntemini somut örnekle açıkla.'),('Zaman','Zaman blokları, molalar ve beklenmedik işler için boşluk bırakmayı anlat.'),('Örnek','Bir öğrencinin veya genç çalışanın sabah, öğle ve akşamını içeren somut bir günlük plan örneği ver.'),('Kapanış','Akşam planı gözden geçirme, tamamlanmayan işi yeniden planlama ve ertesi güne hazırlığı anlat.')]
VOICE_TOPICS=['Dinleyiciye günün başında tek öncelik seçmesini öner.','Küçük görevlerle ilerlemeyi ve molaya yer ayırmayı anlat.','OdakRota adını geçirerek sakin ve gerçekçi bir kapanış yap.']

def generate_text(model,prompt,limit):
    req=urllib.request.Request('http://127.0.0.1:11434/api/generate',data=json.dumps({'model':model,'prompt':prompt,'stream':False,'options':{'temperature':0.4,'num_ctx':8192,'num_predict':limit}}).encode(),headers={'Content-Type':'application/json'})
    try:
        with urllib.request.urlopen(req,timeout=180) as r: result=json.load(r)
    except urllib.error.HTTPError as exc:
        detail=exc.read(4096).decode('utf-8',errors='replace')
        raise RuntimeError(f'HTTP {exc.code}: {detail}') from exc
    meta={k:result.get(k) for k in ('model','done_reason','prompt_eval_count','eval_count','total_duration')}
    return result['response'].strip(),meta

def wc(s): return len(s.split())
def repair_sections(d,brand,old,model):
    d=copy.deepcopy(d); records=[]
    context=f"CO-STAR | OdakRota kurgusal markası. Hedef kitle: {brand['hedef_kitle']}. Türkçe, sakin, sade, doğal, sen dili. Kurallar: {brand['kurallar']}"
    def allowed(candidate, key):
        core.validate(candidate); c=core.checks(candidate); n=core.originality(candidate,old)
        return c[RISK_RULE] and n['benzerlik'][key]<n['esik']
    def request_piece(kind,topic,lo,hi,prior,limit):
        best=None; feedback=''
        for attempt in range(1,4):
            print(f'{kind}: {topic[:36]} ({attempt}/3)...',flush=True)
            prompt=context+'\nGörev: '+topic+f'\n{lo}–{hi} kelime. '+('Dört açıklayıcı cümle içeren tek paragraf yaz.' if kind=='BLOG' else 'Tek bir doğal, tamamlanmış cümle yaz.')+' Sadece düz metin döndür. Başlık, liste, hashtag, JSON, açıklama veya kelime sayısı yazma.\nÖnceden üretilen bölümleri tekrarlama: '+prior[-1200:]+feedback
            rec={'alan':kind,'konu':topic,'deneme':attempt,'prompt':prompt}
            try:
                s,meta=generate_text(model,prompt,limit); s=' '.join(s.split()); count=wc(s)
                # Eksik biten cümle, hashtag, JSON, liste/başlık ve tekrarları kabul etme.
                valid=bool(s) and s[-1] in '.!?' and not re.search(r'[#{}<>]|^\s*(?:[-*]|\d+[.)])',s) and not re.search(r'%\s*\d|\d\s*%|garanti|kesin sonuç|hemen indir|şimdi satın al',s,re.I) and s.casefold() not in prior.casefold()
                if kind=='SES' and re.search(r'[.!?]\s+\S',s): valid=False
                rec.update({'model':meta,'yanit':s,'kelime':count,'bicim_uygun':valid,'kabul':valid and lo<=count<=hi})
                if valid and (best is None or abs(count-(lo+hi)/2)<abs(wc(best)-(lo+hi)/2)): best=s
                records.append(rec)
                if rec['kabul']: return s
                feedback=f'\nÖnceki cevap {count} kelimeydi. Önceki cevap: {s[:650]}\n' + (f'{lo}–{hi} kelimeye ulaşmak için '+('somut açıklama ve örnek ekle.' if count<lo else 'gereksiz sözleri çıkar.') if valid else 'Biçimi düzelt ve tek, tamamlanmış düz metin üret.')
            except (OSError,RuntimeError,KeyError,ValueError,TypeError) as e:
                rec.update({'kabul':False,'hata':str(e)}); records.append(rec); feedback='\nÖnceki istek başarısız oldu; yeniden dene.'
        # Kısa ama kullanılabilir bir bölüm, toplam uzunluk denetiminden önce saklanır.
        return best if best and ((kind=='BLOG' and 25<=wc(best)<=130) or (kind=='SES' and 7<=wc(best)<=13)) else None
    c=core.checks(d); n=core.originality(d,old)
    if not all(c[r] for r in BLOG_RULES) or n['benzerlik']['blog']>=n['esik']:
        parts=[]
        for label,topic in TOPICS:
            p=request_piece('BLOG',topic,50,90,'\n'.join(parts),600)
            if p: parts.append(p)
        # Yalnızca ayrı konular üzerinde ilave paragraflar üret; metni kopyalayarak şişirme yok.
        for topic in ['Plan çok yoğun olduğunda görevleri ertelemeye ve sadeleştirmeye dair somut örnek ver.','Ders ve iş arasında geçiş yaparken planı nasıl güncelleyeceğini örnekle açıkla.']:
            if sum(wc(x) for x in parts)>=275: break
            p=request_piece('BLOG',topic,50,90,'\n'.join(parts),600)
            if p: parts.append(p)
        if parts:
            candidate=copy.deepcopy(d); body='\n\n'.join(parts)
            # Anahtar kelimeyi içeren sabit editoryal başlık ve ara başlık; model çıktısı olarak sunulmaz.
            if KEYWORD not in body.lower(): body='Günlük plan oluşturmak için öneriler\n\n'+body
            candidate['blog']={'baslik':'Günlük plan nasıl yapılır? Küçük adımlarla ilerle','anahtar_kelime':KEYWORD,'meta':'Günlük plan hazırlamak, öncelik belirlemek ve haftanı değerlendirmek için uygulanabilir öneriler.','metin':body}
            if allowed(candidate,'blog') and (sum(wc(x) for x in parts)>=250 or (wc(body)<250 and wc(body)>wc(d['blog']['metin']))):
                d=candidate; print(f'BLOG birleştirildi: {wc(body)} kelime.',flush=True)
            records.append({'alan':'blog_birlestirme','paragraf_sayisi':len(parts),'kelime':wc(body),'editoryal_baslik_meta':True,'kurallar':{r:core.checks(d)[r] for r in BLOG_RULES}})
    c=core.checks(d); n=core.originality(d,old)
    if not c[VOICE_RULE] or n['benzerlik']['ses']>=n['esik']:
        parts=[]
        for topic in VOICE_TOPICS:
            p=request_piece('SES',topic,9,11,' '.join(parts),120)
            if p: parts.append(p)
        if len(parts)==3:
            candidate=copy.deepcopy(d); candidate['video']['ses']=' '.join(parts)
            if core.checks(candidate)[VOICE_RULE] and allowed(candidate,'ses'):
                d=candidate; print(f'SES birleştirildi: {wc(d["video"]["ses"])} kelime.',flush=True)
        records.append({'alan':'ses_birlestirme','cumle_sayisi':len(parts),'kelime':wc(d['video']['ses']),'gecti':core.checks(d)[VOICE_RULE]})
    return d,records

def main():
    a=argparse.ArgumentParser(); a.add_argument('--run',required=True); a.add_argument('--model',default='qwen2.5:7b'); a.add_argument('--open',action='store_true'); args=a.parse_args()
    src=Path(args.run); src=src if src.is_absolute() else core.ROOT/src
    d=json.loads((src/'icerik.json').read_text(encoding='utf-8')); core.validate(d)
    report=json.loads((src/'kontrol.json').read_text(encoding='utf-8'))
    old=core.read('ornek_icerik.json'); brand=core.read('marka.json'); calendar=core.read('takvim.json')
    d,records=repair_sections(d,brand,old,args.model)
    out=core.ROOT/'ciktilar'/datetime.datetime.now().strftime('%Y%m%d_%H%M%S_%f'); out.mkdir(parents=True)
    for name in ('ana_prompt.txt','takvim.csv'):
        if (src/name).exists(): shutil.copy2(src/name,out/name)
    if (src/'uretim_raporu.json').exists(): shutil.copy2(src/'uretim_raporu.json',out/'onceki_uretim_raporu.json')
    report['otomatik']=core.checks(d); n=core.originality(d,old); report['otomatik']['Demo benzerlik kontrolü']=n['gecti']
    report['manuel']={k:False for k in report['manuel']}; report.pop('onay_tarihi',None)
    ok=all(report['otomatik'].values()); report['durum']='İNSAN ONAYI BEKLİYOR' if ok else 'DÜZELTME VEYA ONAY BEKLİYOR'
    core.save(out/'icerik.json',d); core.save(out/'kontrol.json',report); core.save(out/'uretim_raporu.json',{'kaynak':src.name,'onarimlar':records,'sonuc':n})
    (out/'blog.md').write_text('# '+d['blog']['baslik']+'\n\nMeta: '+d['blog']['meta']+'\n\n'+d['blog']['metin'],encoding='utf-8')
    for x in d['sosyal']: (out/(x['id']+'.txt')).write_text(x['metin'],encoding='utf-8')
    for x in d['gorsel']: (out/(x['id']+'_prompt.txt')).write_text(x['prompt'],encoding='utf-8')
    (out/'ses_metni.txt').write_text(d['video']['ses'],encoding='utf-8'); (out/'video_senaryosu.txt').write_text('\n'.join(d['video']['sahneler']),encoding='utf-8')
    core.preview(out/'onizleme.html',d,report,calendar,'ollama / '+args.model+' / V4 parçalı onarım')
    print(f'Çıktı klasörü: {out}\nDurum: {report["durum"]}\nOtomatik kontroller: {sum(report["otomatik"].values())}/{len(report["otomatik"])}')
    if args.open: webbrowser.open((out/'onizleme.html').as_uri())
    return 0 if ok else 2
if __name__=='__main__': sys.exit(main())
