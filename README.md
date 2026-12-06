# OdakRota

OdakRota, bir markanın 7 günlük içerik takviminden yola çıkarak blog yazısı, sosyal medya gönderileri ve video senaryosu hazırlayan Python tabanlı bir içerik otomasyonudur. Projeyi, aynı konuyu farklı kanallar için işlerken marka dilini tutarlı tutmak ve üretilen içerikleri yayımlamadan önce tek yerde incelemek için geliştirdim.

## Nasıl çalışır?

1. Otomasyon, marka bilgilerini `marka.json` dosyasından, 7 günlük içerik planını ise `takvim.json` dosyasından okur.
2. Demo modunda örnek içerik kullanır. Yapay zekâ modunda Ollama üzerinden bilgisayarda çalışan `qwen2.5:7b` modeliyle taslak üretir.
3. İçerik yapısını ve metin uzunluklarını kontrol eder. Sonuçları tarayıcıda açılabilen bir HTML önizlemesinde gösterir.
4. Metinler gerektiğinde düzeltilir. Görsel, ses ve video çıktıları hazırlanır. Son kararı içeriği inceleyen kişi verir.

## Windows’ta hızlı başlangıç

Python 3 kuruluysa önce `DEMO_BASLAT.bat` dosyasına çift tıkla. Demo, Ollama kurulumu gerektirmeden örnek içerikle çalışır ve önizlemeyi tarayıcıda açar.

Kendi bilgisayarında modelle içerik üretmek için Ollama’yı başlat, `ollama pull qwen2.5:7b` komutuyla modeli indir ve ardından `AI_BASLAT.bat` dosyasını çalıştır. Her çalıştırmanın sonuçları `ciktilar/` altında ayrı bir klasöre kaydedilir.

## Örnek çıktılar

- [Örnek görsel](ornek_icerikler/G1.png)
- [Türkçe seslendirme](ornek_icerikler/A1_seslendirme.mp3)
- [Kısa tanıtım videosu](ornek_icerikler/V1_tanitim.mp4)
- [Proje sunumu](teslim/OdakRota_Final_Sunumu.pptx)

**Geliştiren:** Aytuğ
