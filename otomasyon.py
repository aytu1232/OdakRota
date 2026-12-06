import argparse, csv, datetime, html, json, re, sys, urllib.request, webbrowser
from difflib import SequenceMatcher
from pathlib import Path
ROOT = Path(__file__).resolve().parent

def read(name): return json.loads((ROOT/name).read_text(encoding='utf-8'))
def save(path, data): path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
def prompt(brand, calendar, topic):
    schema={"blog":{"baslik":"<başlık>","anahtar_kelime":"<anahtar kelime>","meta":"<meta açıklaması>","metin":"<en az 250 kelimelik özgün blog>"},"sosyal":[{"id":i,"kanal":k,"metin":"<özgün gönderi>"} for i,k in [("S1","Instagram"),("S2","X"),("S3","X")]],"gorsel":[{"id":f"G{i}","baslik":"<kısa başlık>","alt":"<kısa alt başlık>","prompt":"<özgün görsel kompozisyonu>"} for i in range(1,4)],"video":{"sure":18,"sahneler":["0–4 sn: <sahne 1>","4–9 sn: <sahne 2>","9–14 sn: <sahne 3>","14–18 sn: <sahne 4>"],"ses":"<25–35 kelimelik Türkçe ses metni>"}}
    return f"""CO-STAR
Context: {json.dumps(brand,ensure_ascii=False)}
Objective: {topic} kampanyası için aşağıdaki haftalık takvime bağlı yeni içerikler üret.
Style: Sade, kısa paragraflar, özgün örnekler.
Tone: {brand['ton']}
Audience: {brand['hedef_kitle']}
Response: Yalnızca geçerli JSON. Yer tutucuların hepsini gerçek metinle değiştir. Blog metni 280–340 kelime; anahtar kelime başlıkta ve metinde aynen geçsin. 3 sosyal medya gönderisi, X en fazla 280 karakter. 3 görsel brief: G1/G2 4:5, G3 9:16; marka renkleri; özgün kompozisyon; metinsiz arka plan. Görsel başlık en fazla 45, alt başlık en fazla 80 karakter. Video 18 saniye, verilen dört zaman aralığını kullan; her sahne kısa, en fazla 65 karakterlik ekran yazısı içersin. Ses metni 25–35 kelime. Kurgusal marka; gerçek ürün, indirme, satış, istatistik veya garanti iddiası yok.
RTF (sosyal medya): Role: OdakRota Türkçe sosyal medya editörü. Task: Takvimdeki S1, S2, S3 hedeflerine uygun ayrı gönderiler yaz; samimi, özgün ve gerçekçi ol. Format: S1 Instagram, S2/S3 X; kısa CTA, en çok 3 hashtag; yalnızca JSON alanlarına yaz.
Takvim: {json.dumps(calendar,ensure_ascii=False)}
Yalnızca biçim şeması (örnek içerik verilmemiştir): {json.dumps(schema,ensure_ascii=False)}"""

LAST_META={}
def generate_local(model, p):
    request=urllib.request.Request('http://127.0.0.1:11434/api/generate',data=json.dumps({'model':model,'prompt':p,'stream':False,'format':'json','options':{'temperature':0.65,'num_ctx':8192,'num_predict':4096}}).encode(),headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(request, timeout=600) as response:
        result=json.load(response)
    LAST_META.update({k:result.get(k) for k in ['model','done_reason','total_duration','prompt_eval_count','eval_count','eval_duration']})
    return json.loads(result['response'])

def originality(d, old):
    def similarity(a,b): return round(SequenceMatcher(None,a.casefold(),b.casefold(),autojunk=False).ratio(),3)
    pairs={'blog':(d['blog']['metin'],old['blog']['metin']),'ses':(d['video']['ses'],old['video']['ses']),'video':(' '.join(d['video']['sahneler']),' '.join(old['video']['sahneler']))}
    for key,field in [('sosyal','metin'),('gorsel','prompt')]:
        for a,b in zip(d[key],old[key]): pairs[a['id']]=(a[field],b[field])
    scores={k:similarity(*v) for k,v in pairs.items()}
    return {'benzerlik':scores,'esik':0.85,'gecti':all(v<0.85 for v in scores.values()),'not':'Demo ile karakter dizisi benzerliği; genel özgünlük veya telif testi değildir.'}

def validate(d):
    assert isinstance(d,dict), 'JSON nesnesi gerekli'
    for key in ['baslik','anahtar_kelime','meta','metin']:
        assert isinstance(d['blog'][key],str) and d['blog'][key].strip(), f'Blog alanı eksik: {key}'
    assert len(d['sosyal'])==3 and [x['id'] for x in d['sosyal']]==['S1','S2','S3'], '3 sosyal gönderi gerekli'
    assert [x['kanal'] for x in d['sosyal']]==['Instagram','X','X'], 'Kanal sırası yanlış'
    assert len(d['gorsel'])==3 and [x['id'] for x in d['gorsel']]==['G1','G2','G3'], '3 görsel gerekli'
    for x in d['sosyal']: assert isinstance(x['metin'],str) and x['metin'].strip(), 'Boş gönderi'
    for x in d['gorsel']:
        for k in ['baslik','alt','prompt']: assert isinstance(x[k],str) and x[k].strip(), 'Boş görsel brief'
    v=d['video']; assert isinstance(v['sure'],int) and 15<=v['sure']<=20, 'Video 15–20 sn olmalı'
    assert len(v['sahneler'])==4 and all(isinstance(x,str) and x.strip() for x in v['sahneler']), '4 sahne gerekli'
    assert isinstance(v['ses'],str) and v['ses'].strip(), 'Ses metni eksik'

def checks(d):
    text=' '.join([d['blog']['baslik'],d['blog']['meta'],d['blog']['metin']]+[x['metin'] for x in d['sosyal']]+[x['baslik']+' '+x['alt'] for x in d['gorsel']]+d['video']['sahneler']+[d['video']['ses']])
    return {
      'Blog en az 250 kelime': len(d['blog']['metin'].split())>=250,
      'X gönderileri en çok 280 karakter': all(len(x['metin'])<=280 for x in d['sosyal'] if x['kanal']=='X'),
      'SEO anahtar kelimesi başlıkta ve metinde': all(d['blog']['anahtar_kelime'].lower() in x.lower() for x in [d['blog']['baslik'],d['blog']['metin']]),
      'Yüzde / garanti / indirme çağrısı taraması': not bool(re.search(r'%\s*\d|\d\s*%|garanti|kesin sonuç|hemen indir|şimdi satın al',text,re.I)),
      'Ses metni 25–35 kelime': 25<=len(d['video']['ses'].split())<=35,
    }

def preview(path, d, review, calendar, mode):
    e=html.escape
    table=''.join('<tr>'+''.join('<td>'+e(str(c))+'</td>' for c in row)+'</tr>' for row in calendar)
    blog=d['blog']; sections=f'<h2>Blog</h2><h3>{e(blog["baslik"])}</h3><p>{e(blog["meta"])}</p><pre>{e(blog["metin"])}</pre>'
    sections+='<h2>Sosyal medya</h2>'+''.join(f'<h3>{e(x["id"])} · {e(x["kanal"])}</h3><p>{e(x["metin"])}</p>' for x in d['sosyal'])
    sections+='<h2>Görsel briefleri</h2>'+''.join(f'<h3>{e(x["id"])} · {e(x["baslik"])}</h3><p>{e(x["prompt"])}</p>' for x in d['gorsel'])
    sections+='<h2>Video ve ses taslağı</h2><p>'+ '<br>'.join(e(x) for x in d['video']['sahneler'])+'</p><p>'+e(d['video']['ses'])+'</p>'
    tests=''.join(f'<li>{e(k)}: {"GEÇTİ" if v else "İNCELE"}</li>' for k,v in review['otomatik'].items())
    path.write_text(f'<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>OdakRota | İçerik merkezi</title><style>body{{font-family:system-ui;background:#F5F3EB;color:#102D29;margin:0}}main{{max-width:1050px;margin:auto;padding:24px}}header{{background:#102D29;color:#A7F3D0;padding:30px;border-radius:18px}}h2{{margin-top:36px;border-bottom:1px solid #a9b9ad;padding-bottom:8px}}pre{{white-space:pre-wrap;font-family:inherit;line-height:1.6}}p,li{{line-height:1.6}}table{{border-collapse:collapse;width:100%;font-size:14px}}td,th{{padding:10px;border-bottom:1px solid #cbd6ce;text-align:left}}th{{background:#102D29;color:white}}.scroll{{overflow:auto}}.status{{background:#A7F3D0;color:#102D29;padding:10px;border-radius:10px;display:inline-block}}</style><main><header><small>CONTENTFLOW / ODAKROTA</small><h1>Haftalık içerik merkezi</h1><p>Üretim modu: {e(mode)} · Kurgusal marka</p><strong class="status">{e(review["durum"])}</strong></header><h2>7 günlük takvim</h2><div class="scroll"><table><tr><th>Gün</th><th>Kanal</th><th>Format</th><th>Tema</th><th>Konu</th><th>Gerekçe</th><th>ID</th></tr>{table}</table></div><h2>Otomatik ön kontrol</h2><ul>{tests}</ul><p>Bu tarama telif veya doğruluk garantisi değildir. İnsan kontrolü zorunludur.</p>{sections}<hr><p>Görsel ve video üretimi bu metin akışının dışında; brief ve senaryo üretimi otomatik. Hiçbir içerik yayınlanmaz.</p></main></html>',encoding='utf-8')

def main():
    a=argparse.ArgumentParser(description='OdakRota içerik otomasyonu')
    a.add_argument('--mode', choices=['demo','ollama'],default='demo'); a.add_argument('--model',default='qwen2.5:7b'); a.add_argument('--topic',default='Küçük adımlarla haftalık planlama'); a.add_argument('--open',action='store_true'); args=a.parse_args()
    brand,calendar=read('marka.json'),read('takvim.json'); p=prompt(brand,calendar,args.topic)
    if args.mode=='demo' and args.topic!='Küçük adımlarla haftalık planlama': a.error('Demo sabit örneği kullanır. Yeni konu için --mode ollama seç.')
    print('Marka ve 7 günlük takvim yüklendi.',flush=True)
    attempts=[]; novelty=None; old=read('ornek_icerik.json')
    if args.mode=='demo': d=old
    else:
        for attempt in range(1,4):
            print(f'Ollama üretim denemesi {attempt}/3...',flush=True)
            try:
                sent_prompt=p; d=generate_local(args.model,p); validate(d)
                novelty=originality(d,old); failed=[k for k,v in checks(d).items() if not v]
                attempts.append({'deneme':attempt,'model':dict(LAST_META),'benzerlik':novelty,'basarisiz_kurallar':failed})
                from onar import repair_sections
                d, repairs=repair_sections(d,brand,old,args.model)
                novelty=originality(d,old)
                attempts[-1]['hedefli_onarimlar']=repairs
                attempts[-1]['onarim_sonrasi_basarisiz']=[k for k,v in checks(d).items() if not v]
                break
            except (ValueError,KeyError,TypeError,AssertionError) as exc:
                attempts.append({'deneme':attempt,'hata':str(exc),'model':dict(LAST_META)})
                if attempt==3: raise
                p=prompt(brand,calendar,args.topic)+'\nÖnceki yanıt biçim hatalıydı. Şemaya eksiksiz uy.'
    validate(d); print('İçerik yapısı doğrulandı.',flush=True)
    now=datetime.datetime.now(); out=ROOT/'ciktilar'/now.strftime('%Y%m%d_%H%M%S_%f'); out.mkdir(parents=True)
    review={'durum':'İNSAN ONAYI BEKLİYOR','otomatik':checks(d),'manuel':{'marka_sesi':False,'telif_etik':False,'iddia_dogrulama':False,'medya_kontrolu':False},'not':'Otomatik tarama yalnızca basit kuralları kontrol eder. Onay verilmeden yayın yok; yayın entegrasyonu bulunmuyor.'}
    if novelty is not None:
        review['otomatik']['Demo benzerlik kontrolü']=novelty['gecti']
        save(out/'uretim_raporu.json',{'denemeler':attempts,'sonuc':novelty})
    if not all(review['otomatik'].values()): review['durum']='DÜZELTME VEYA ONAY BEKLİYOR'
    save(out/'icerik.json',d); save(out/'kontrol.json',review)
    (out/'ana_prompt.txt').write_text(sent_prompt if args.mode=='ollama' else p,encoding='utf-8')
    (out/'blog.md').write_text('# '+d['blog']['baslik']+'\n\nMeta: '+d['blog']['meta']+'\n\n'+d['blog']['metin'],encoding='utf-8')
    for x in d['sosyal']: (out/(x['id']+'.txt')).write_text(x['metin'],encoding='utf-8')
    for x in d['gorsel']: (out/(x['id']+'_prompt.txt')).write_text(x['prompt'],encoding='utf-8')
    (out/'ses_metni.txt').write_text(d['video']['ses'],encoding='utf-8')
    (out/'video_senaryosu.txt').write_text('\n'.join(d['video']['sahneler']),encoding='utf-8')
    with (out/'takvim.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f,delimiter=';'); w.writerow(['Gün','Kanal','Format','Tema','Konu','Gerekçe','İçerik ID']); w.writerows(calendar)
    preview(out/'onizleme.html',d,review,calendar,args.mode+(' / '+args.model if args.mode=='ollama' else ' / ChatGPT ile hazırlanmış sabit örnek'))
    print(f'Çıktı klasörü: {out}\nDurum: {review["durum"]}\nOtomatik kontroller: {sum(review["otomatik"].values())}/{len(review["otomatik"])}')
    if args.open: webbrowser.open((out/'onizleme.html').as_uri())
    return 0 if all(review['otomatik'].values()) else 2
if __name__=='__main__':
    try: sys.exit(main())
    except Exception as exc:
        print(f'HATA: {exc}\nOllama modu için yerel sunucunun açık ve modelin indirilmiş olduğunu kontrol et.',file=sys.stderr); sys.exit(1)
