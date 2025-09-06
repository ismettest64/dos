# Ping DoS Saldırı Araçları

Bu proje, eğitim amaçlı ping tabanlı DoS (Denial of Service) saldırı araçlarını içerir.

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-Educational-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)](README.md)

## ⚠️ UYARI

**Bu araçlar sadece eğitim amaçlıdır!**
- Kendi ağınızda test etmek için kullanın
- Başka kişilerin sistemlerine saldırmak yasaktır
- Bu araçları kullanmaktan doğacak sorumluluk size aittir

## 📁 Dosyalar

### 1. `ping_dos_simple.py`
Basit ping DoS saldırı aracı:
- Tek thread ile çalışır
- Kullanıcı dostu arayüz
- Temel ping komutları kullanır

### 2. `ping_dos_advanced.py`
Gelişmiş multi-threaded ping DoS saldırı aracı:
- Çoklu thread desteği
- Komut satırı argümanları
- Detaylı istatistikler
- Rastgele paket boyutları

## 🚀 Kullanım

### Basit Versiyon
```bash
python ping_dos_simple.py
```

### Gelişmiş Versiyon
```bash
# Temel kullanım
python ping_dos_advanced.py 192.168.1.1

# Özelleştirilmiş kullanım
python ping_dos_advanced.py 192.168.1.1 -t 20 -d 120 -s 32768

# Parametreler:
# -t, --threads: Thread sayısı (varsayılan: 10)
# -d, --duration: Saldırı süresi saniye (varsayılan: 60)
# -s, --size: Paket boyutu byte (varsayılan: 65500)
```

## 📋 Gereksinimler

- Python 3.6+
- Windows, Linux veya macOS
- Ping komutuna erişim

## 🔧 Özellikler

### Basit Versiyon
- ✅ Hedef IP girişi
- ✅ Süre belirleme
- ✅ Gerçek zamanlı durum raporu
- ✅ Ctrl+C ile durdurma
- ✅ Hata yönetimi

### Gelişmiş Versiyon
- ✅ Multi-threading desteği
- ✅ Komut satırı argümanları
- ✅ Detaylı istatistikler
- ✅ Rastgele paket boyutları
- ✅ İlerleme raporu
- ✅ Signal handling
- ✅ Thread pool yönetimi

## 📊 Örnek Çıktı

```
============================================================
    GELİŞMİŞ PING DoS SALDIRI ARACI
============================================================
[+] Hedef: 192.168.1.1
[+] Thread Sayısı: 10
[+] Paket Boyutu: 65500 byte
[+] Süre: 60 saniye
============================================================
[+] Saldırı başlatılıyor...
============================================================
[Thread-1] Paket 1: Başarılı
[Thread-2] Paket 2: Başarılı
...

[İstatistik] Geçen süre: 5.0s | Toplam: 45 | Başarılı: 42 | Başarısız: 3
```

## 🛡️ Güvenlik Notları

1. **Sadece kendi ağınızda test edin**
2. **İzin alınmış ortamlarda kullanın**
3. **Yasal sorumluluk size aittir**
4. **Eğitim amaçlıdır, kötüye kullanmayın**

## 📚 Eğitim Amaçlı Kullanım

Bu araçlar şu konularda eğitim için kullanılabilir:
- Ağ güvenliği testleri
- DoS saldırı türlerini anlama
- Python threading öğrenme
- Ağ protokollerini inceleme
- Güvenlik açıklarını test etme

## 🔍 Teknik Detaylar

- **Protokol**: ICMP (Internet Control Message Protocol)
- **Komut**: ping (sistem komutu)
- **Threading**: concurrent.futures.ThreadPoolExecutor
- **Platform**: Cross-platform (Windows/Linux/macOS)
- **Python**: 3.6+ sürümü gerekli

## 📞 İletişim

Bu araçlar eğitim amaçlı hazırlanmıştır. Herhangi bir sorunuz için lütfen dikkatli kullanın.
