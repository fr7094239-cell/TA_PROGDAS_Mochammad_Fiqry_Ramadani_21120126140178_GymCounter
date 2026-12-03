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
# MODUL 5 + 7: Komponen GUI buatan sendiri (OOP)
# ======================================================================
# Tombol berbasis Label agar warna dan efek hover dapat dikustomisasi.
class TombolModern(tk.Label):
    """Tombol datar berwarna dengan efek hover (berbasis Label agar tampil
    sama di Windows, Linux, dan macOS)."""

    def __init__(
            self, master, teks, command, warna=AKSEN, hover=AKSEN_GELAP,
            fg="white"):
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
        self.config(pady=6, relief="sunken")

    def _lepas(self, _event):
        self.config(pady=9, relief="flat")
        self.command()


class PilihanSegmen(tk.Frame):
    """Pilihan satu intensitas; segmen aktif diberi warna sesuai levelnya."""

    def __init__(self, master, var, pilihan):
        super().__init__(master, bg=FIELD)
        self.var = var
        self.tombol = {}
        for p in pilihan:                                   # perulangan
            lb = tk.Label(self, text=p, font=(FONT, 10, "bold"),
                          padx=16, pady=6, cursor="hand2",
                          bg=FIELD, fg=ABU)
            lb.pack(side="left", expand=True, fill="x", padx=2, pady=2)
            lb.bind("<Button-1>", lambda e, nilai=p: self.set(nilai))
            self.tombol[p] = lb
        self.set(var.get())

    def set(self, nilai):
        self.var.set(nilai)
        for p, lb in self.tombol.items():
            if p == nilai:                                  # pengkondisian
                warna_teks = TEKS if p == "Ringan" else "white"
                lb.config(bg=WARNA_INTENSITAS[p], fg=warna_teks)
            else:
                lb.config(bg=FIELD, fg=ABU)


def buat_kartu(parent, judul):
    """Buat panel berjudul dan kembalikan panel beserta area isinya."""
    kartu = tk.Frame(
        parent, bg=KARTU, highlightbackground=GARIS, highlightthickness=1)
    tk.Frame(kartu, bg=AKSEN, height=3).pack(fill="x")
    tk.Label(kartu, text=judul, bg=KARTU, fg=TEKS,
             font=(FONT, 11, "bold")).pack(anchor="w", padx=16, pady=(12, 6))
    isi = tk.Frame(kartu, bg=KARTU)
    isi.pack(fill="both", expand=True, padx=16, pady=(0, 14))
    return kartu, isi


def buat_entry(parent, var, lebar=14):
    """Buat kotak input dengan gaya warna aplikasi."""
    return tk.Entry(parent, textvariable=var, width=lebar, font=(FONT, 11),
                    relief="flat", bg=FIELD, fg=TEKS, insertbackground=TEKS,
                    highlightthickness=1, highlightbackground=GARIS,
                    highlightcolor=AKSEN)


def buat_label_kecil(parent, teks):
    """Buat label kecil untuk judul kolom dan petunjuk formulir."""
    return tk.Label(parent, text=teks, bg=KARTU, fg=ABU, font=(FONT, 9, "bold"))


# ======================================================================
