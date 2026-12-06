"""İnsan onayı: yalnızca yerel durum kaydı, dışarıya yayın yapmaz."""
from otomasyon import ROOT, save, preview, read
import json, datetime, sys
from pathlib import Path
runs=sorted((ROOT/'ciktilar').glob('*/kontrol.json'))
if not runs: sys.exit('Önce otomasyon.py çalıştır.')
p=runs[-1].parent; r=json.loads((p/'kontrol.json').read_text(encoding='utf-8')); d=json.loads((p/'icerik.json').read_text(encoding='utf-8'))
print('İncelenen klasör:',p)
required=['G1.png','G2.png','G3.png','A1_seslendirme.mp3','V1_tanitim.mp4','medya_raporu.json']
if not all((p/'medya'/name).is_file() and (p/'medya'/name).stat().st_size>0 for name in required):
    sys.exit('Önce bu üretimin medya dosyalarını medya_v2.py ile tamamla.')
if not all(r['otomatik'].values()): sys.exit('Otomatik kontroller tamamlanmadı; önce içerikleri düzelt.')
print('Önizlemeyi, gerçek medya dosyalarını ve kaynakları kontrol ettikten sonra yanıtla.')
for k,s in [('marka_sesi','Marka tonu ve içerik takvimi tutarlı mı?'),('telif_etik','Telif ve etik kontrolü tamam mı?'),('iddia_dogrulama','İddialar ve kaynaklar kontrol edildi mi?'),('medya_kontrolu','3 görsel, video, ses ve ilgili promptlar tek tek incelendi mi?')]:
    r['manuel'][k]=input(s+' (e/h): ').strip().lower()=='e'
r['durum']='İNSAN ONAYLI / YAYINLANMADI' if all(r['manuel'].values()) and all(r['otomatik'].values()) else 'DÜZELTME VEYA ONAY BEKLİYOR'
r['onay_tarihi']=datetime.datetime.now().isoformat(timespec='seconds'); save(p/'kontrol.json',r)
# İlk önizlemedeki üretim modu kaybolmasın.
h=p/'onizleme.html'; text=h.read_text(encoding='utf-8'); import re
text=re.sub(r'(<strong class="status">).*?(</strong>)',lambda m:m[1]+r['durum']+m[2],text,count=1); h.write_text(text,encoding='utf-8')
print(r['durum'])
