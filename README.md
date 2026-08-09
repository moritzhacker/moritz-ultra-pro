MORİTZ ULTRA PRO

📌 Bu Araç Ne İşe Yarar?

MORİTZ ULTRA PRO, web sitenizin güvenlik açıklarını tespit etmek için geliştirilmiş güçlü bir tarama aracıdır. Tek bir araçla birçok farklı güvenlik testi yapabilirsiniz.

🔍 Hangi Testleri Yapar?

· Admin Paneli Bulma
· Alt Domain (Subdomain) Tarama
· Yedek Dosya Bulma
· Dizin Tarama (Bruteforce)
· Port Tarama
· DNS Bilgi Toplama
· WHOIS Sorgulama
· SSL Sertifika Kontrolü
· Güvenlik Header Kontrolü
· robots.txt Analizi
· Cookie Analizi

📥 Kurulum

```bash
git clone https://github.com/moritzhacker/moritz-ultra-pro.git
cd moritz-ultra-pro
pip install requests colorama beautifulsoup4 dnspython python-whois
```

Eğer pip kurulu değilse:

```bash
pkg install python-pip
```

Eğer Python kurulu değilse:

```bash
pkg install python
```

🚀 Kullanım

```bash
python moritz_ultra_pro.py
```

📋 Menü

Program çalıştığında karşınıza 13 seçenekli bir menü gelir:

```
1. Admin Paneli Bulucu
2. Subdomain Tarayıcı
3. Backup Dosya Bulucu
4. Dizin Tarayıcı (Bruteforce)
5. Port Tarayıcı
6. DNS Bilgi Toplayıcı
7. WHOIS Sorgulama
8. SSL Sertifika Kontrolü
9. Güvenlik Header Kontrolü
10. robots.txt Analizi
11. Cookie Analizi
12. TAM TARAMA (Tüm Modüller)
13. Çıkış
```

📊 Örnek Kullanım

Tek bir test yapmak:

Menüden 1-11 arası seçeneklerden birini seçin.
Örneğin Admin Paneli bulmak için 1'e basın ve site URL'sini girin.

Tüm testleri tek seferde yapmak:

Menüden 12'yi seçin ve site URL'sini girin.
Araç tüm testleri otomatik olarak yapacaktır.

📁 Raporlar

Tarama sonuçları moritz_ultra_scan_*.txt dosyasına kaydedilir.

```bash
# Raporları gör
ls moritz_ultra_scan_*.txt

# Raporu aç
cat moritz_ultra_scan_1234567890.txt
```

❌ Sorun Giderme

"python: command not found" hatası:

```bash
pkg install python
```

"pip: command not found" hatası:

```bash
pkg install python-pip
```

"ModuleNotFoundError" hatası:

```bash
pip install requests colorama beautifulsoup4 dnspython python-whois
```

"git: command not found" hatası:

```bash
pkg install git
```

⚠️ Uyarı

Bu aracı sadece kendi sitelerinizde veya test yetkiniz olan sistemlerde kullanın. Yetkisiz kullanımdan doğacak tüm sorumluluk kullanıcıya aittir.

👨‍💻 Geliştirici

Moritz Hacker

⭐ Beğendiyseniz Yıldız Verin!

Projeyi beğendiyseniz GitHub'da yıldız butonuna tıklayarak destek olabilirsiniz.
