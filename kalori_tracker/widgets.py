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
    """Tombol berbasis Label dengan ukuran konsisten dan efek hover modern."""

    def __init__(
            self, master, teks, command, warna=AKSEN, hover=AKSEN_GELAP,
            fg="white", lebar=0):
        super().__init__(
            master, text=teks, bg=warna, fg=fg, cursor="hand2",
            font=(FONT, 10, "bold"), padx=14, pady=8,
            relief="flat", width=lebar)
        self.command = command
        self.warna = warna
        self.hover = hover
        self.bind("<Enter>", lambda _e: self.config(bg=self.hover))
        self.bind("<Leave>", lambda _e: self.config(bg=self.warna))
        self.bind("<ButtonPress-1>", self._tekan)
        self.bind("<ButtonRelease-1>", self._lepas)

    def _tekan(self, _event):
        self.config(pady=6)

    def _lepas(self, _event):
        self.config(pady=8)
        self.command()


class PilihanSegmen(tk.Frame):
    """Pilihan intensitas bergaya segmented button."""

    def __init__(self, master, var, pilihan):
        super().__init__(master, bg=GARIS, highlightthickness=1,
                         highlightbackground=GARIS)
        self.var = var
        self.tombol = {}
        for p in pilihan:
            lb = tk.Label(
                self, text=p, font=(FONT, 9, "bold"), padx=10, pady=7,
                cursor="hand2", bg=FIELD, fg=ABU)
            lb.pack(side="left", expand=True, fill="x", padx=2, pady=2)
            lb.bind("<Enter>", lambda e, label=lb, nilai=p:
                    self._hover(label, nilai))
            lb.bind("<Leave>", lambda e, label=lb, nilai=p:
                    self._leave(label, nilai))
            lb.bind("<Button-1>", lambda e, nilai=p: self.set(nilai))
            self.tombol[p] = lb
        self.set(var.get())

    def set(self, nilai):
        self.var.set(nilai)
        for p, lb in self.tombol.items():
            if p == nilai:
                lb.config(bg=WARNA_INTENSITAS[p], fg="white")
            else:
                lb.config(bg=FIELD, fg=ABU)

    def _hover(self, lb, nilai):
        if nilai != self.var.get():
            lb.config(bg=GARIS)

    def _leave(self, lb, nilai):
        if nilai == self.var.get():
            lb.config(bg=WARNA_INTENSITAS[nilai], fg="white")
        else:
            lb.config(bg=FIELD, fg=ABU)


def buat_kartu(parent, judul):
    """Membuat kartu putih modern dengan border tipis dan aksen ungu."""
    shell = tk.Frame(parent, bg=GARIS)
    kartu = tk.Frame(shell, bg=KARTU, highlightthickness=1,
                     highlightbackground=GARIS)
    kartu.pack(fill="both", expand=True, padx=1, pady=1)
    tk.Frame(kartu, bg=AKSEN, height=4).pack(fill="x")
    tk.Label(kartu, text=judul, bg=KARTU, fg=TEKS,
             font=(FONT, 12, "bold")).pack(anchor="w", padx=18, pady=(14, 8))
    isi = tk.Frame(kartu, bg=KARTU)
    isi.pack(fill="both", expand=True, padx=18, pady=(0, 16))
    return shell, isi


def buat_entry(parent, var, lebar=14):
    """Membuat entry dengan highlight ungu saat aktif."""
    return tk.Entry(parent, textvariable=var, width=lebar, font=(FONT, 11),
                    relief="flat", bg="white", fg=TEKS,
                    insertbackground=TEKS,
                    highlightthickness=1, highlightbackground=GARIS,
                    highlightcolor=AKSEN)


def buat_label_kecil(parent, teks):
    """Membuat label judul input konsisten."""
    return tk.Label(parent, text=teks, bg=KARTU, fg=ABU,
                    font=(FONT, 9, "bold"))


# ======================================================================
