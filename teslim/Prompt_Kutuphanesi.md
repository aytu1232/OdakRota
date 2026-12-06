# OdakRota | Prompt kütüphanesi

## Ortak marka bağlamı
OdakRota kurgusal bir planlama markasıdır. Türkçe konuşan 18–35 yaş öğrenciler ve genç çalışanlara seslen. Samimi, sakin, destekleyici ve kısa cümlelerle yaz. Renkler #102D29, #A7F3D0, #F5F3EB, #FFFFFF. Ürün yayında değildir; indirme çağrısı, ölçülmüş başarı veya kullanıcı sayısı iddia etme. İnsan onayı zorunlu.

## RTF sosyal medya promptları

### S1 — Instagram (Pazartesi)
Role: Türkçe dijital pazarlama metin yazarı.
Task: OdakRota'nın kurgusal marka konseptini, bir öncelik seçme alışkanlığı üzerinden tanıt. Ortak bağlamı uygula; kullanıcıya soru sor.
Format: 35–65 kelime, bir CTA, 3 ilgili hashtag.

### S2 — X (Perşembe)
Role: Topluluk yöneticisi.
Task: Hedef kitleyi bugün tek önceliğini düşünmeye ve yorumda paylaşmaya teşvik et. Ortak bağlamı uygula; performans iddiası kullanma.
Format: 280 karakteri aşmayan tek gönderi, açık uçlu soru, 2 hashtag.

### S3 — X (Pazar)
Role: Marka içerik editörü.
Task: Yeni haftaya bir hedef ve küçük bir adımla başlamayı öner. Ortak bağlamı uygula; suçlayıcı veya buyurgan dil kullanma.
Format: 280 karakteri aşmayan tek gönderi, soru biçimli CTA, 2 hashtag.

## CO-STAR — Blog
Context: Ortak marka bağlamı ve Salı günü takvim konusu.
Objective: Günlük plan nasıl yapılır sorusuna uygulanabilir bir cevap sun.
Style: H2 başlıklar, 5 somut adım, örnekler.
Tone: Destekleyici, gerçekçi, sen dili.
Audience: Öğrenci ve genç çalışanlar.
Response: SEO başlığı, anahtar kelime, meta açıklaması, en az 250 kelimelik blog. Kaynaksız nicel iddia veya klinik tavsiye yok.

## Görsel ve video
G1–G3 üretim briefleri ornek_icerik.json ve çalıştırma çıktısında ayrı dosyalarda bulunur. İlk örnekler, ChatGPT'nin oluşturduğu Python/Pillow tasarım koduyla üretildi; metinden görsel modeline gönderilmiş sonuçlar değildir.
Video promptu: Kurgusal markanın dört sahneli, 18 saniyelik 9:16 tanıtımı. Koyu yeşil, mint, krem; tipografik animasyon, özgün geometrik şekiller, rakip logosu yok. 25–35 kelime Türkçe ses. İlk video ffmpeg ile düzenlendi; klasik eSpeak TTS kullanıldı.

## Prompt geliştirme örneği
İlk taslak: «Bir planlama markası için sosyal medya gönderisi yaz.»
Geliştirilmiş taslak: Yukarıdaki S1; rol, marka bağlamı, hedef, kanal, çıktı boyutu ve yasak iddiaları açıkça sınırlar. İlk taslak çalıştırılmış bir deney değildir; karşılaştırma açıklama amaçlıdır.

## Canlı üretim
Otomasyon.py, çalıştırma başına CO-STAR ana promptunu `ana_prompt.txt` olarak kaydeder. Üç sosyal gönderinin ayrı RTF promptları, hazır örneklerin hazırlanmasında kullanılan yöntemlerin dokümantasyonudur; Ollama modu tek bir birleşik CO-STAR isteği gönderir.
