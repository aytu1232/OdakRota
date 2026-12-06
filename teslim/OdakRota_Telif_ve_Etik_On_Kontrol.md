# CONTENTFLOW / OdakRota — Telif, etik ve doğruluk ön kontrolü
**Tarih:** 4 Aralık 2026  
**Sürüm:** V5 / ChatGPT editoryal düzeltme (Ollama V4 kaynak arşivi)  
**Durum:** Metin ön incelemesi tamamlandı; medya, ses kullanım hakları ve marka adı doğrulaması açık. Yayın onayı verilmedi.

## İnceleme kapsamı
V5 güncellemesindeki `editor_icerik.json`, `editor_onar.py`, `marka.json`, `medya_v2.py` ve kullanıcının V5 terminal/önizleme kanıtı incelendi. Kullanıcının son üretim klasöründeki nihai PNG, MP3 ve MP4 dosyaları henüz incelenmedi. 10/10 sonucu kural tabanlı kontrollerdir; telif izni ya da intihal raporu değildir.

| İçerik | Bulgular | Sonuç |
|---|---|---|
| B1 — Blog | ChatGPT editoryal metni; genel planlama önerileri, kurgusal öğrenci örneği. Doğrudan alıntı, kaynak gerektiren istatistik veya performans garantisi görülmedi. Seçili ifadeler web aramasında birebir eşleşmedi; konu bakımından benzer genel rehberler mevcut. | Düşük görünen risk; kapsamlı intihal taraması yapılmadı. |
| S1–S3 — Sosyal medya | Marka adına hazırlanmış kısa metinler; belirli kişi veya rakip taklidi yok. S1 için seçili ifade araması yapıldı. | Ön inceleme uygun; kesin özgünlük garantisi yok. |
| G1–G3 — Görseller | Promptlarda logo, filigran, gerçek ürün arayüzü veya marka taklidi istenmiyor. Şablon kodu harici stok görsel indirmiyor; isteğe bağlı dış arka plan kabul ediyor. | Nihai üç PNG ve varsa AI arka planlarının kaynağı incelenecek. |
| A1 — Seslendirme | 28 kelimelik özgün taslak, tanınmış kişi taklidi istenmiyor. Edge TTS kodu varsayılan olarak tr-TR-EmelNeural sesini kullanıyor. | Ses dosyası ve kullanılan servisin çıktı kullanım hakkı bekliyor. |
| V1 — Video | Kod dört sahneyi görseller ve TTS ile birleştiriyor; arka plan müziği eklemiyor. | Nihai video ve kaynak medya incelenecek. |
| Marka adı ve logo | OdakRota kurgusal konsept. Web'de aynı adlı bir Telegram botu üçüncü taraf dizininde görülüyor; bu kayıt tescil veya ihlal kanıtı değil. | TÜRKPATENT'te ad ve benzer ad araştırması; kamuya açık/ticari kullanım öncesinde karışıklık riski değerlendirmesi. |
| Etik / halüsinasyon | V5 metninde marka açıkça kurgusal olarak tanımlanıyor. Uydurma kullanıcı sayısı, garanti veya mevcut ürün özelliği görülmedi. | Metin ön incelemesi uygun. Nihai görsel ve video kontrolü bekliyor. |

## İnsan onayı öncesinde yapılacaklar
- [ ] G1, G2, G3: üçüncü taraf logo/filigranı, korunan karakter veya belirgin tasarım kopyası bulunmadığını kontrol et. Kullanılan her dış görselin kaynağı ve iznini kaydet.
- [ ] A1: ses modeli, araç, üretim tarihi ve izin kapsamını kaydet; tanınmış kişi taklidi olmadığını kontrol et. Edge Read Aloud/edge-tts için genel ticari çıktı izni doğrulanmadı; izin net değilse yayımlama ve uygun lisanslı TTS ile değiştir.
- [ ] V1: ses ve görsellerin kaynağını, müzik olmadığını (veya varsa lisansını), 15–20 saniye şartını kontrol et.
- [ ] Marka adı için TÜRKPATENT araştırmasını belgeye ekle; marka tescili yapılmış gibi sunma.
- [ ] Rakip analizi: rakiplerin resmi bağlantılarını kaynak olarak göster; logo ve tanıtım metinlerini izin olmadan kopyalama.
- [ ] Yapay zekâ kullanımı ve kurgusal marka niteliğini sunumda belirt. Kullanılan üçüncü taraf kod/kütüphane ve fontların lisanslarına, özellikle dağıtım yapılacaksa, uy.
- [ ] Kontroller tamamlandıktan sonra onay.py ile gerçek değerlendirmeyi kaydet. Tamamlanmamış bir kontrol için 'e' yanıtı verme.

## Başvurulan kaynaklar (4 Aralık 2026)
- Kültür ve Turizm Bakanlığı, Telif Hakları Genel Müdürlüğü: https://telifhaklari.ktb.gov.tr/TR-332374/telif-hakki-nasil-korunur.html
- TÜRKPATENT marka araştırma: https://www.turkpatent.gov.tr/research
- Aynı adın web'de görünümü (üçüncü taraf dizini, tescil kanıtı değildir): https://gramdar.com/en/base/odakrota_bot
- OpenAI kullanım koşulları (çıktıların benzersizliği garanti edilmez): https://openai.com/policies/terms-of-use/
- edge-tts projesi (Microsoft Edge çevrimiçi ses servisini kullanır): https://github.com/rany2/edge-tts
- Microsoft Azure ürün koşulları (ücretli Azure TTS hakları, Edge kullanım hakkı yerine geçmez): https://www.microsoft.com/licensing/terms/product/MicrosoftAzure/all
- Microsoft Q&A, Edge sesleri hakkında kullanım hakkı belirsizliği: https://learn.microsoft.com/en-us/answers/questions/5925556/commercial-use-of-edge-read-aloud-voices-via-edge
- Metin karşılaştırmasında görülen genel planlama rehberi (metnin üretim kaynağı değildir): https://www.canva.com/tr_tr/docs/gunluk-program/

**Sonuç:** İncelenen V5 metinlerinde belirgin doğrudan kopyalama veya yanıltıcı ürün iddiası saptanmadı. Bu ön inceleme hukuki görüş, kapsamlı intihal testi, marka tescil araştırması sonucu veya telif garantisi değildir. Nihai medya ve kullanım izinleri tamamlanmadan yayın onayı verilmemelidir.
