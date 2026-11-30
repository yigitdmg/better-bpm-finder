Better BPM Finder

Bir ses dosyasını farklı başlangıç noktalarından analiz eder ve olası BPM değerlerini listeler. Ses dosyası bilgisayarında okunur.

Kurulum ve kullanım

Python 3 kurulu olmalı. Terminali better_bpm_finder.py dosyasının bulunduğu klasörde aç.

macOS ve Linux

    python3 -m venv .venv
    ./.venv/bin/python -m pip install numpy librosa
    ./.venv/bin/python better_bpm_finder.py "ornek.wav"

Windows (PowerShell)

    py -m venv .venv
    .\.venv\Scripts\python.exe -m pip install numpy librosa
    .\.venv\Scripts\python.exe better_bpm_finder.py "ornek.wav"

İlk iki komutu bir kez çalıştırman yeterli. Yeni bir dosyayı analiz etmek için son komuttaki "ornek.wav" yerine kendi ses dosyanın adını veya yolunu yaz. Dosya yolunu tırnak içinde bırak.

Sonuçları okuma

Ham sonuçlar, girişten kaç saniye atlandığını (skip) ve analizde denenen başlangıç temposunu (start_bpm) gösterir. Araç 60–200 BPM arasındaki adayları listeler. Bir BPM'in sık tekrarlanması iyi bir ipucudur.

Yarı tempo (half-time), aday BPM'in yarısıdır. Örneğin 140 ve 70 BPM aynı parçayı iki farklı hızda saymanın sonucu olabilir. FL Studio'da ilk vuruşu Playlist ızgarasına hizala ve ritmin 16 ölçü boyunca ızgaraya oturduğunu kontrol et.

Sorun giderme

Ses dosyası açılamıyorsa dosya adını ve yolunu kontrol et. Gerekirse bir WAV dosyası dene. Araç 10 saniyeden kısa bölümleri atlar. Aday BPM çıkmazsa daha uzun ve ritmi belirgin bir kayıt dene.
