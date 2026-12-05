"""Penyimpanan dan pengelolaan riwayat aktivitas."""

import json
import os
import tempfile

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
        self.stack_undo = Stack()    # menyimpan catatan yang bisa di-undo
        self.muat()

    def tambah(self, aktivitas):
        """Menambahkan aktivitas ke riwayat dan Stack Undo, lalu menyimpan data."""
        self.riwayat.append(aktivitas)
        self.stack_undo.push(aktivitas)
        try:
            self.simpan()
        except OSError:
            self.riwayat.pop()
            self.stack_undo.pop()
            raise

    def undo(self):
        """Menghapus aktivitas terakhir dari riwayat dan menyimpan perubahan."""
        terakhir = self.stack_undo.pop()
        if terakhir is None:
            return None
        self.riwayat.remove(terakhir)
        try:
            self.simpan()
        except OSError:
            self.riwayat.append(terakhir)
            self.stack_undo.push(terakhir)
            raise
        return terakhir

    def reset(self):
        """Mengosongkan riwayat di memori dan memperbarui JSON menjadi []."""
        riwayat_sebelumnya = self.riwayat.copy()
        self.riwayat.clear()
        self.stack_undo.clear()
        try:
            self.simpan()
        except OSError:
            self.riwayat.extend(riwayat_sebelumnya)
            for aktivitas in riwayat_sebelumnya:
                self.stack_undo.push(aktivitas)
            raise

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
        # Tulis ke file sementara agar kegagalan tidak merusak JSON sebelumnya.
        direktori = os.path.dirname(FILE_DATA)
        nama_sementara = None
        try:
            with tempfile.NamedTemporaryFile(
                    mode="w", encoding="utf-8", dir=direktori, delete=False,
                    suffix=".tmp") as f:
                nama_sementara = f.name
                json.dump([a.to_dict() for a in self.riwayat], f, indent=2)
            os.replace(nama_sementara, FILE_DATA)
            nama_sementara = None
        finally:
            if nama_sementara is not None:
                try:
                    os.remove(nama_sementara)
                except FileNotFoundError:
                    pass

    def muat(self):
        """Memuat aktivitas dan menyiapkan Stack Undo dari file JSON."""
        self.stack_undo.clear()
        if not os.path.exists(FILE_DATA):
            self.simpan()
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
