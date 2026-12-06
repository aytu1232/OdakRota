# CONTENTFLOW – OdakRota

Bağımsız eğitim projesi. OdakRota kurgusal dijital planlama markası; gerçek uygulama değildir. Otomasyon, içerik taslaklarını ve kontrol kayıtlarını oluşturur, paylaşım yapmaz.

## 1. Windows üzerinde demo
1. ZIP'i bir klasöre çıkar (ZIP içinden doğrudan çalıştırma).
2. Windows terminalinde `py -3 --version` çalıştır. Python 3 yoksa https://www.python.org/downloads/ adresinden yükle.
3. `DEMO_BASLAT.bat` dosyasına çift tıkla. Alternatif: `py -3 otomasyon.py --mode demo --open`.
4. Tarayıcı önizlemesi açılır. `ciktilar` altındaki yeni tarihli klasörde blog, sosyal gönderiler, promptlar, CSV takvim, senaryo ve kontrol JSON dosyalarını incele. Demo sabit ChatGPT örneğini işler; yeni AI çıktısı üretmez.

## 2. Gerçek AI üretim modu
1. https://ollama.com/download adresinden Windows sürümünü yükle; uygulamayı aç.
2. Terminalde `ollama pull qwen2.5:7b` çalıştır. Model indirme ve donanıma göre çalışma süresi değişebilir.
3. `AI_BASLAT.bat` dosyasını çalıştır. Alternatif: `py -3 otomasyon.py --mode ollama --model qwen2.5:7b --open`.
4. Model yeni içerik oluşturur; takvim şablonu sabittir. JSON hatası alırsan yeniden dene veya daha uygun bir model seç. GPU kullanımı garanti değildir; CPU'ya düşebilir. API anahtarı gerekmez. Yerel model çalıştırması teslim eden öğrenci tarafından doğrulanmalı.
5. Yeni konu için önce `takvim.json` içindeki konu ve gerekçeleri uyumlu düzenle, sonra `py -3 otomasyon.py --mode ollama --topic "Sınav haftası planlama" --open` gibi bir komut çalıştır.

## 3. Medya ve onay
- `ornek_icerikler` klasöründe 3 PNG, 18 saniye MP4 ve MP3 hazır. Bunlar ChatGPT yardımıyla kodlanan şablon görseller ve klasik Türkçe TTS örnekleridir. Yeni Ollama çıktıları medya dosyalarını otomatik render etmez; yeni briefleri görsel üretim aracında çalıştır ve video/sesi yenile.
- Görsel brieflerini bir metinden görsel AI aracında çalıştırarak 3 final görsel oluşturman, TTS'yi daha doğal bir sesle yeniden üretmen önerilir. Kurgusal marka etiketini ekle. Video sahnelerini düzenle, 15–20 sn tut.
- `medya_uret.py` örnek medyayı yeniden üretmek için isteğe bağlı; Pillow, ffmpeg ve espeak gerektirir (Windows'ta PATH kurulumu ayrıca gerekir). Demoyu çalıştırmak için bunlar gerekmez.
- Son çalıştırmanın çıktısını kontrol et, medya dosyalarıyla uyumunu denetle; ardından `ONAY.bat` dosyasını çalıştır. Her kontrolü gerçekten yaptıysan e yaz. Herhangi bir otomatik/manuel kontrol başarısızsa onay durumu bekler. Yayın entegrasyonu yoktur.

## 4. Teslim
`teslim` içindeki marka stratejisi, takvim, prompt ve kontrol raporu; `ornek_icerikler` ve gerçek çalıştırma ekran görüntüleri. PDF'in 12. sayfasında önerilen Canva sunumu içinde birleştir. Ekran görüntüsü: terminal başarı çıktısı, tarayıcı önizlemesi, 3 görsel, video zaman çizgisi/oynatıcı, ses dosyası. Canva'da paylaşılabilir bağlantı ayarla ve erişimi kontrol et.

## Kaynaklar
- Gönderilen CONTENTFLOW proje PDF'i, s. 4–7, 12–14.
- https://www.todoist.com/tr/project-management
- https://ticktick.com/features
- https://www.microsoft.com/en-us/microsoft-365/microsoft-to-do-list-app
- https://docs.ollama.com/api/generate
