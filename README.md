# Mini Foto Filtre

Python ile geliştirilen, temel görüntü işleme tekniklerini içeren masaüstü fotoğraf düzenleme uygulamasıdır.

## Projenin Amacı

NumPy ve Pillow kütüphaneleri kullanılarak dijital görüntüler üzerinde piksel tabanlı ve geometrik işlemler gerçekleştirmek, bu işlemleri Tkinter arayüzü üzerinden kullanıcıya sunmaktır.

## Özellikler

- Fotoğraf açma ve kaydetme
- Gri tonlama
- Negatif filtre
- Sepya filtre
- Eşikleme
- Canlı parlaklık ayarı
- Gauss bulanıklaştırma
- Kenar bulma
- Keskinleştirme
- 90 derece döndürme
- Yatay aynalama
- Fotoğrafa metin damgası ekleme
- Orijinal fotoğrafa dönme

## Kullanılan Teknolojiler

- Python
- NumPy
- Pillow
- Tkinter

## Proje Mimarisi

Proje, görüntü işleme fonksiyonları ve kullanıcı arayüzü olmak üzere iki temel modülden oluşmaktadır.

- `src/core/islemler.py`: Görüntü işleme fonksiyonları
- `src/gui/uygulama.py`: Tkinter kullanıcı arayüzü
- `main.py`: Uygulamanın giriş noktası
- `test_filtre.py`: Filtrelerin test edilmesi
- `ornek/`: Örnek görüntüler

## Kurulum

Gerekli kütüphaneleri yükleyin:

```bash
pip install -r requirements.txt
```

Tkinter'ın sisteminizde kurulu olduğundan emin olun.

## Çalıştırma

```bash
python main.py
```

## Geliştirici

**Canpolat Yensay**

Kayseri Üniversitesi – Yazılım Mühendisliği

Python ile Programlama – Atölye Projesi