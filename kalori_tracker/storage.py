"""Penyimpanan dan pengelolaan riwayat aktivitas."""

import json
import os

from .config import FILE_DATA
from .models import Aktivitas, Stack


# Menyatukan riwayat di memori, penyimpanan JSON, ringkasan, dan fitur undo.
class PencatatKalori:
    """Mengelola riwayat, undo (stack), dan penyimpanan file."""

    def __init__(self):
        self.riwayat = []            # array/list berisi objek Aktivitas
        self.stack_undo = Stack()    # menyimpan catatan yang baru ditambah
        self.muat()

    def tambah(self, aktivitas):
        # Catatan masuk ke riwayat dan Stack supaya bisa di-undo.
        self.riwayat.append(aktivitas)
        self.stack_undo.push(aktivitas)
        self.simpan()

    def undo(self):
        # Ambil catatan terakhir, hapus dari riwayat, lalu simpan perubahan.
        terakhir = self.stack_undo.pop()
        if terakhir is None:
            return None
        self.riwayat.remove(terakhir)
        self.simpan()
        return terakhir

    def reset(self):
        # Hapus file dan kosongkan struktur data saat pengguna reset riwayat.
        if os.path.exists(FILE_DATA):
            os.remove(FILE_DATA)
        self.riwayat.clear()
        self.stack_undo.clear()

    def total_harian(self, tanggal):
        # Jumlahkan kalori hanya dari aktivitas pada tanggal yang diminta.
        total = 0.0
        for a in self.riwayat:               # MODUL 3: perulangan
            if a.tanggal == tanggal:         # MODUL 2: pengkondisian
                total += a.kalori
        return total

    def ringkasan_per_hari(self):
        # Hasil berbentuk {tanggal: total kalori}, dipakai grafik mingguan.
        hasil = {}
        for a in self.riwayat:
            hasil[a.tanggal] = hasil.get(a.tanggal, 0) + a.kalori
        return hasil

    def simpan(self):
        try:
            # Simpan seluruh catatan agar tetap tersedia setelah aplikasi ditutup.
            with open(FILE_DATA, "w", encoding="utf-8") as f:
                json.dump([a.to_dict() for a in self.riwayat], f, indent=2)
        except OSError:
            pass

    def muat(self):
        if not os.path.exists(FILE_DATA):
            return
        try:
            # Bangun kembali objek aktivitas saat aplikasi dibuka.
            with open(FILE_DATA, "r", encoding="utf-8") as f:
                self.riwayat = [Aktivitas.from_dict(d) for d in json.load(f)]
        except (OSError, ValueError, KeyError, TypeError):
            self.riwayat = []


# ======================================================================
