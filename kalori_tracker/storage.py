"""Penyimpanan dan pengelolaan riwayat aktivitas."""

import json
import os

from .config import FILE_DATA
from .models import Aktivitas, Stack


# MODUL 2 — Pengkondisian: membandingkan tanggal aktivitas.
# MODUL 3 — Perulangan: memproses setiap aktivitas dalam riwayat.
# MODUL 5 — OOP: PencatatKalori mengelola objek Aktivitas dan Stack.


# Menyatukan riwayat di memori, penyimpanan JSON, ringkasan, dan fitur undo.
class PencatatKalori:
    """Mengelola riwayat, undo (stack), dan penyimpanan file."""

    def __init__(self):
        self.riwayat = []            # array/list berisi objek Aktivitas
        self.stack_undo = Stack()    # menyimpan catatan yang baru ditambah
        self.muat()

    def tambah(self, aktivitas):
        """Menambahkan aktivitas ke riwayat dan Stack Undo, lalu menyimpan data."""
        self.riwayat.append(aktivitas)
        self.stack_undo.push(aktivitas)
        self.simpan()

    def undo(self):
        """Menghapus aktivitas terakhir dari riwayat dan menyimpan perubahan."""
        terakhir = self.stack_undo.pop()
        if terakhir is None:
            return None
        self.riwayat.remove(terakhir)
        self.simpan()
        return terakhir

    def reset(self):
        """Menghapus file riwayat dan membersihkan riwayat serta Stack Undo."""
        if os.path.exists(FILE_DATA):
            os.remove(FILE_DATA)
        self.riwayat.clear()
        self.stack_undo.clear()

    def total_harian(self, tanggal):
        """Menghitung total kalori pada tanggal yang diberikan."""
        total = 0.0
        for a in self.riwayat:               # MODUL 3: perulangan
            if a.tanggal == tanggal:         # MODUL 2: pengkondisian
                total += a.kalori
        return total

    def ringkasan_per_hari(self):
        """Mengelompokkan total kalori berdasarkan tanggal aktivitas."""
        hasil = {}
        for a in self.riwayat:
            hasil[a.tanggal] = hasil.get(a.tanggal, 0) + a.kalori
        return hasil

    def simpan(self):
        """Menyimpan daftar aktivitas ke file JSON."""
        try:
            # Simpan seluruh catatan agar tetap tersedia setelah aplikasi ditutup.
            with open(FILE_DATA, "w", encoding="utf-8") as f:
                json.dump([a.to_dict() for a in self.riwayat], f, indent=2)
        except OSError:
            pass

    def muat(self):
        """Memuat aktivitas dari file JSON jika file tersedia dan dapat dibaca."""
        self.stack_undo.clear()
        if not os.path.exists(FILE_DATA):
            return
        try:
            # Bangun kembali objek aktivitas saat aplikasi dibuka.
            with open(FILE_DATA, "r", encoding="utf-8") as f:
                self.riwayat = [Aktivitas.from_dict(d) for d in json.load(f)]
            for aktivitas in self.riwayat:
                self.stack_undo.push(aktivitas)
        except (OSError, ValueError, KeyError, TypeError):
            self.riwayat = []
            self.stack_undo.clear()
