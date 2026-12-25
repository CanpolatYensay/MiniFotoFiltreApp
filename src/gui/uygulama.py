
import tkinter as tk
from tkinter import filedialog, messagebox

import numpy as np
from PIL import Image, ImageTk

from src.core import islemler as F


class Uygulama:

    def __init__(self, kok):

        self.kok = kok

        self.kok.title("Mini Foto Filtre")
        self.kok.geometry("1000x750")
        self.kok.minsize(800, 600)

        self.orijinal = None
        self.dizi = None
        self.taban = None
        self.tk_resim = None

        self.arayuz_olustur()

    # ==================================================
    # ARAYÜZ OLUŞTURMA
    # ==================================================

    def arayuz_olustur(self):

        # Başlık
        baslik = tk.Label(
            self.kok,
            text="Mini Foto Filtre",
            font=("Arial", 24, "bold")
        )

        baslik.pack(pady=10)

        # Dosya işlemleri
        ust_cerceve = tk.Frame(self.kok)
        ust_cerceve.pack(pady=5)

        tk.Button(
            ust_cerceve,
            text="Fotoğraf Aç",
            width=15,
            command=self.ac
        ).pack(side="left", padx=5)

        tk.Button(
            ust_cerceve,
            text="Sıfırla",
            width=15,
            command=self.sifirla
        ).pack(side="left", padx=5)

        tk.Button(
            ust_cerceve,
            text="Kaydet",
            width=15,
            command=self.kaydet
        ).pack(side="left", padx=5)

        # Fotoğraf görüntüleme alanı
        self.resim_etiketi = tk.Label(
            self.kok,
            text="Henüz fotoğraf yüklenmedi",
            font=("Arial", 16),
            bg="#e5e7eb",
            fg="#333333"
        )

        self.resim_etiketi.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # Temel filtreler
        self._buton_cubugu([
            ("Gri", lambda: self.uygula(F.gri)),
            ("Negatif", lambda: self.uygula(F.negatif)),
            ("Sepya", lambda: self.uygula(F.sepya)),
            ("Eşikleme", lambda: self.uygula(F.esik)),
            ("Bulanık", lambda: self.uygula(F.bulanik))
        ])

        # Diğer filtreler
        self._buton_cubugu([
            ("Kenar", lambda: self.uygula(F.kenar)),
            ("Keskinleştir", lambda: self.uygula(F.keskinlestir)),
            ("Döndür", lambda: self.uygula(F.dondur)),
            ("Aynala", lambda: self.uygula(F.aynala))
        ])

        # Parlaklık alanı
        parlaklik_cerceve = tk.Frame(self.kok)
        parlaklik_cerceve.pack(pady=5)

        tk.Label(
            parlaklik_cerceve,
            text="Parlaklık:"
        ).pack(side="left", padx=5)

        self.kaydirici = tk.Scale(
            parlaklik_cerceve,
            from_=-100,
            to=100,
            orient="horizontal",
            length=350,
            command=self.kaydir
        )

        self.kaydirici.set(0)
        self.kaydirici.pack(side="left")

        # Damga alanı
        damga_cerceve = tk.Frame(self.kok)
        damga_cerceve.pack(pady=5)

        tk.Label(
            damga_cerceve,
            text="Damga:"
        ).pack(side="left", padx=5)

        self.damga_metni = tk.Entry(
            damga_cerceve,
            width=30
        )

        self.damga_metni.pack(side="left", padx=5)
        self.damga_metni.insert(0, "© Foto Filtre")

        tk.Button(
            damga_cerceve,
            text="Damga Ekle",
            command=self.damgala
        ).pack(side="left", padx=5)

        # Durum çubuğu
        self.durum = tk.Label(
            self.kok,
            text="Hazır",
            anchor="w"
        )

        self.durum.pack(
            side="bottom",
            fill="x",
            padx=10,
            pady=5
        )

    # ==================================================
    # FOTOĞRAF AÇMA
    # ==================================================

    def ac(self):

        yol = filedialog.askopenfilename(
            title="Fotoğraf Seç",
            filetypes=[
                ("Görüntü Dosyaları", "*.png *.jpg *.jpeg *.bmp"),
                ("Tüm Dosyalar", "*.*")
            ]
        )

        if not yol:
            return

        try:

            self.orijinal = F.yukle(yol)

            self.dizi = self.orijinal.copy()
            self.taban = self.dizi.copy()

            self.kaydirici.set(0)

            self.goster()

            self.durum.config(
                text="Fotoğraf başarıyla yüklendi."
            )

        except Exception as hata:

            messagebox.showerror(
                "Fotoğraf Açma Hatası",
                str(hata)
            )

    # ==================================================
    # FOTOĞRAFI GÖSTERME
    # ==================================================

    def goster(self):

        if self.dizi is None:
            return

        im = Image.fromarray(
            self.dizi.astype(np.uint8)
        )

        # Yalnızca önizleme boyutunu küçültür
        im.thumbnail((740, 350))

        self.tk_resim = ImageTk.PhotoImage(im)

        self.resim_etiketi.config(
            image=self.tk_resim,
            text=""
        )

    # ==================================================
    # ORTAK BUTON OLUŞTURMA
    # ==================================================

    def _buton_cubugu(self, butonlar):

        cerceve = tk.Frame(self.kok)
        cerceve.pack(pady=3)

        for metin, komut in butonlar:

            tk.Button(
                cerceve,
                text=metin,
                width=13,
                command=komut
            ).pack(side="left", padx=3)

    # ==================================================
    # FİLTRE UYGULAMA
    # ==================================================

    def uygula(self, fn):

        if self.dizi is None:

            messagebox.showwarning(
                "Uyarı",
                "Önce bir fotoğraf açmalısınız."
            )

            return

        try:

            self.dizi = fn(self.dizi)

            self.taban = self.dizi.copy()

            self.kaydirici.set(0)

            self.goster()

            self.durum.config(
                text="Filtre başarıyla uygulandı."
            )

        except Exception as hata:

            messagebox.showerror(
                "Filtre Hatası",
                str(hata)
            )

    # ==================================================
    # CANLI PARLAKLIK AYARI
    # ==================================================

    def kaydir(self, deger):

        if self.taban is None:
            return

        self.dizi = F.parlaklik(
            self.taban,
            int(float(deger))
        )

        self.goster()

    # ==================================================
    # FOTOĞRAFI SIFIRLAMA
    # ==================================================

    def sifirla(self):

        if self.orijinal is None:

            messagebox.showwarning(
                "Uyarı",
                "Önce bir fotoğraf açmalısınız."
            )

            return

        self.dizi = self.orijinal.copy()

        self.taban = self.dizi.copy()

        self.kaydirici.set(0)

        self.goster()

        self.durum.config(
            text="Orijinal fotoğrafa dönüldü."
        )

    # ==================================================
    # DAMGA EKLEME
    # ==================================================

    def damgala(self):

        if self.dizi is None:

            messagebox.showwarning(
                "Uyarı",
                "Önce bir fotoğraf açmalısınız."
            )

            return

        try:

            metin = (
                self.damga_metni.get().strip()
                or "© Foto Filtre"
            )

            self.dizi = F.damga(
                self.dizi,
                metin
            )

            self.taban = self.dizi.copy()

            self.kaydirici.set(0)

            self.goster()

            self.durum.config(
                text=f"Damga eklendi: {metin}"
            )

        except Exception as hata:

            messagebox.showerror(
                "Damga Hatası",
                str(hata)
            )

    # ==================================================
    # FOTOĞRAF KAYDETME
    # ==================================================

    def kaydet(self):

        if self.dizi is None:

            messagebox.showwarning(
                "Uyarı",
                "Önce bir fotoğraf açmalısınız."
            )

            return

        yol = filedialog.asksaveasfilename(
            title="Fotoğrafı Kaydet",
            defaultextension=".png",
            filetypes=[
                ("PNG", "*.png"),
                ("JPEG", "*.jpg"),
                ("BMP", "*.bmp")
            ]
        )

        if not yol:
            return

        try:

            F.kaydet(self.dizi, yol)

            self.durum.config(
                text="Fotoğraf başarıyla kaydedildi."
            )

            messagebox.showinfo(
                "Başarılı",
                "Fotoğraf başarıyla kaydedildi."
            )

        except Exception as hata:

            messagebox.showerror(
                "Kaydetme Hatası",
                str(hata)
            )


# ==================================================
# UYGULAMAYI BAŞLATMA
# ==================================================

def calistir():

    kok = tk.Tk()

    Uygulama(kok)

    kok.mainloop()
