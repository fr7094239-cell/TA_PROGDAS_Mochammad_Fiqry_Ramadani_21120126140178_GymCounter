"""Komponen Tkinter yang dipakai ulang oleh antarmuka."""

import tkinter as tk

from .config import (
    ABU,
    AKSEN,
    AKSEN_GELAP,
    FIELD,
    FONT,
    GARIS,
    KARTU,
    TEKS,
    WARNA_INTENSITAS,
)
# MODUL 5 — OOP: TombolModern dan PilihanSegmen dibuat sebagai class Tkinter.
# MODUL 8 — GUI Programming: komponen dapat digunakan kembali oleh ui.py.
# ======================================================================
# Tombol berbasis Label agar warna dan efek hover dapat dikustomisasi.
class TombolModern(tk.Label):
    """Tombol berbasis tk.Label dengan warna, hover, dan efek tekan."""

    def __init__(
            self, master, teks, command, warna=AKSEN, hover=AKSEN_GELAP,
            fg="white"):
        """Membuat label yang menjalankan command saat diklik."""
        super().__init__(master, text=teks, bg=warna, fg=fg, cursor="hand2",
                         font=(FONT, 10, "bold"), padx=16, pady=9, relief="flat")
        self.command = command
        self.warna = warna
        self.hover = hover
        self.bind("<Enter>", lambda e: self.config(bg=self.hover))
        self.bind("<Leave>", lambda e: self.config(bg=self.warna))
        self.bind("<ButtonPress-1>", self._tekan)
        self.bind("<ButtonRelease-1>", self._lepas)

    def _tekan(self, _event):
        """Mengubah tampilan tombol saat tombol mouse ditekan."""
        self.config(pady=6, relief="sunken")

    def _lepas(self, _event):
        """Mengembalikan tampilan tombol lalu menjalankan perintah."""
        self.config(pady=9, relief="flat")
        self.command()


class PilihanSegmen(tk.Frame):
    """Pilihan segmen yang menyimpan satu nilai dalam StringVar."""

    def __init__(self, master, var, pilihan):
        """Membuat satu label pilihan untuk setiap nilai yang diberikan."""
        super().__init__(master, bg=FIELD)
        self.var = var
        self.tombol = {}
        for p in pilihan:
            lb = tk.Label(self, text=p, font=(FONT, 10, "bold"),
                          padx=16, pady=6, cursor="hand2",
                          bg=FIELD, fg=ABU)
            lb.pack(side="left", expand=True, fill="x", padx=2, pady=2)
            lb.bind("<Button-1>", lambda e, nilai=p: self.set(nilai))
            self.tombol[p] = lb
        self.set(var.get())

    def set(self, nilai):
        """Memperbarui StringVar dan memberi warna pada pilihan aktif."""
        self.var.set(nilai)
        for p, lb in self.tombol.items():
            if p == nilai:
                warna_teks = TEKS if p == "Ringan" else "white"
                lb.config(bg=WARNA_INTENSITAS[p], fg=warna_teks)
            else:
                lb.config(bg=FIELD, fg=ABU)


def buat_kartu(parent, judul):
    """Membuat frame kartu dengan judul dan area isi yang dikembalikan."""
    kartu = tk.Frame(
        parent, bg=KARTU, highlightbackground=GARIS, highlightthickness=1)
    tk.Frame(kartu, bg=AKSEN, height=3).pack(fill="x")
    tk.Label(kartu, text=judul, bg=KARTU, fg=TEKS,
             font=(FONT, 11, "bold")).pack(anchor="w", padx=16, pady=(12, 6))
    isi = tk.Frame(kartu, bg=KARTU)
    isi.pack(fill="both", expand=True, padx=16, pady=(0, 14))
    return kartu, isi


def buat_entry(parent, var, lebar=14):
    """Membuat tk.Entry yang terhubung dengan StringVar."""
    return tk.Entry(parent, textvariable=var, width=lebar, font=(FONT, 11),
                    relief="flat", bg=FIELD, fg=TEKS, insertbackground=TEKS,
                    highlightthickness=1, highlightbackground=GARIS,
                    highlightcolor=AKSEN)


def buat_label_kecil(parent, teks):
    """Membuat label kecil untuk judul kolom atau petunjuk."""
    return tk.Label(parent, text=teks, bg=KARTU, fg=ABU, font=(FONT, 9, "bold"))


# ======================================================================
