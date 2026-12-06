# AI kullanım ve kontrol raporu | OdakRota

- ChatGPT: marka tasarımı, metinler, RTF/CO-STAR promptları, otomasyon ve görsel şablon kodu oluşturuldu.
- Python: JSON, CSV, Markdown, TXT ve HTML çıktıları otomatik kaydedildi. 7 günlük takvim sabit plan şablonundan geliyor; yeni metin üretimi model moduna bağlıdır.
- Pillow: üç özgün geometrik tasarım koddan üretildi. Görsel üretim modelinin çıktısı değildir.
- eSpeak: Türkçe klasik sentetik ses; nöral TTS değil. FFmpeg: 18 saniyelik video, ses montajı.
- Ollama: gerçek yerel LLM üretim bağlantısı hazır; gerçek model çalıştırma bu ortamda doğrulanmadı. Demo modu ChatGPT ile hazırlanmış örneği okur, model çağrısı yapmaz.
- Puanlama için promptlar, örnek dosyalar ve kullanıcı bilgisayarında alınacak ekran görüntüleri saklanmalıdır.

## Yapılan kontroller
Demo çalıştırması: 5/5 otomatik ön kontrol. Blog 268 kelime (boşlukla ayırma), ses metni 25 kelime, üç sosyal gönderi, üç görsel brief, dört video sahnesi. MP4 süre ölçümü: 18.000 saniye. MP3: yaklaşık 15.57 saniye. Otomatik kontroller gerçek telif ve doğruluk incelemesinin yerini tutmaz.

## Yayın öncesi manuel kontrol (öğrenci)
- B1: başlık/anahtar kelime, marka tonu, uydurma istatistik veya garanti yok mu?
- S1–S3: Türkçe ton, CTA ve platform uzunluğu uygun mu?
- G1–G3: renk ve okunabilirlik, özgün tasarım, üçüncü taraf logosu/telif riski var mı?
- V1: 15–20 saniye, marka sesi ve video/ses eşleşmesi, müzik/telif riski var mı?
- A1: telaffuz ve ses kullanım koşulları uygun mu?
- Kurgusal marka notu görünür mü? Gerçek bir hizmet varmış gibi yanıltıcı ifade var mı?
- Rakip karşılaştırması resmi ürün sayfalarıyla uyumlu mu?

Durum: insan onayı bekliyor; gerçek yayın yapılmadı. ONAY.bat ile kontrol sonucunu kaydet. Ekran görüntülerini kendi çalıştırmandan al; hazır dosyalar gerçek çalıştırma kanıtının yerine geçmez.
