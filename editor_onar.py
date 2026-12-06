"""V5: ChatGPT editoryal düzeltmesini ayrı bir üretim olarak kaydet; Ollama çağrısı yapmaz."""
import argparse, datetime, json, re, shutil, sys, webbrowser
from pathlib import Path
import otomasyon as core

def main():
    p=argparse.ArgumentParser(); p.add_argument('--run',required=True); p.add_argument('--open',action='store_true'); a=p.parse_args()
    src=Path(a.run); src=src if src.is_absolute() else core.ROOT/src
    original=json.loads((src/'icerik.json').read_text(encoding='utf-8-sig')); core.validate(original)
    d=core.read('editor_icerik.json'); core.validate(d)
    old=core.read('ornek_icerik.json'); novelty=core.originality(d,old)
    checks=core.checks(d); checks['Demo benzerlik kontrolü']=novelty['gecti']
    public=' '.join([d['blog']['baslik'],d['blog']['meta'],d['blog']['metin']]+[x['metin'] for x in d['sosyal']]+[x['baslik']+' '+x['alt'] for x in d['gorsel']]+d['video']['sahneler']+[d['video']['ses']])
    checks['Prompt terimi ve yanlış marka adı taraması']=not bool(re.search(r'CO[ -]?STAR|OdakPoint|RTF|sen dili',public,re.I))
    checks['Seslendirmede hashtag yok']= '#' not in d['video']['ses']
    checks['Video ekran yazısı en fazla 65 karakter']=all(len(s.split(':',1)[-1].strip())<=65 for s in d['video']['sahneler'])
    checks['Görsel başlık ve alt metin sınırı']=all(len(g['baslik'])<=45 and len(g['alt'])<=80 for g in d['gorsel'])
    ok=all(checks.values()); report={'durum':'İNSAN ONAYI BEKLİYOR' if ok else 'DÜZELTME VEYA ONAY BEKLİYOR','otomatik':checks,'manuel':dict.fromkeys(['marka_sesi','telif_etik','iddia_dogrulama','medya_kontrolu'],False),'not':'Basit otomatik kontroller; anlamsal doğruluk veya telif garantisi değildir. ChatGPT editoryal düzeltmesi, insan onayı bekliyor.'}
    out=core.ROOT/'ciktilar'/datetime.datetime.now().strftime('%Y%m%d_%H%M%S_%f'); out.mkdir(parents=True)
    # Kaynak kanıtları değiştirilmez; yeni klasörde ayrı arşivlenir.
    archive=out/'kaynak_ollama'; archive.mkdir()
    for f in src.iterdir():
        if f.is_file(): shutil.copy2(f,archive/f.name)
    for n in ['takvim.csv','ana_prompt.txt']:
        if (src/n).exists(): shutil.copy2(src/n,out/n)
    (out/'editor_notu.txt').write_text('Kaynak: '+str(src.name)+'\nYöntem: ChatGPT ile editoryal yeniden yazım. Yeni Ollama üretimi değildir.\nCO-STAR ürün yanılgısı, tekrarlar, ton, ses metni, görsel briefleri ve video metinleri düzeltildi.\nAna prompt ve kaynak_ollama klasörü önceki yerel üretimin kanıtıdır; editoryal içeriklere ait üretim promptu değildir.\n',encoding='utf-8')
    core.save(out/'icerik.json',d); core.save(out/'kontrol.json',report); core.save(out/'uretim_raporu.json',{'kaynak':src.name,'yontem':'ChatGPT editoryal yeniden yazım; yeni Ollama çağrısı yok','degisen_alanlar':[k for k in d if d[k]!=original[k]],'blog_kelime':len(d['blog']['metin'].split()),'ses_kelime':len(d['video']['ses'].split()),'sonuc':novelty})
    (out/'blog.md').write_text('# '+d['blog']['baslik']+'\n\nMeta: '+d['blog']['meta']+'\n\n'+d['blog']['metin'],encoding='utf-8')
    for s in d['sosyal']: (out/(s['id']+'.txt')).write_text(s['metin'],encoding='utf-8')
    for g in d['gorsel']: (out/(g['id']+'_prompt.txt')).write_text(g['prompt'],encoding='utf-8')
    (out/'ses_metni.txt').write_text(d['video']['ses'],encoding='utf-8'); (out/'video_senaryosu.txt').write_text('\n'.join(d['video']['sahneler']),encoding='utf-8')
    core.preview(out/'onizleme.html',d,report,core.read('takvim.json'),'V5 / ChatGPT editoryal düzeltme / kaynak Ollama V4')
    print('Blog:',len(d['blog']['metin'].split()),'kelime. Ses:',len(d['video']['ses'].split()),'kelime.')
    print('Çıktı klasörü:',out); print('Durum:',report['durum']); print('Otomatik kontroller:',str(sum(checks.values()))+'/'+str(len(checks)))
    for k,v in checks.items():
        if not v: print('İNCELE:',k)
    if a.open: webbrowser.open((out/'onizleme.html').as_uri())
    return 0 if ok else 2
if __name__=='__main__': sys.exit(main())
