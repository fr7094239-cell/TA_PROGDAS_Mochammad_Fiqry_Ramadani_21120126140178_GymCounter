"""Model aktivitas olahraga serta struktur data Stack dan Queue."""

import math
from collections import deque
from datetime import datetime

from .config import DAFTAR_INTENSITAS

# MODUL 4 — Function dan Method
# MODUL 5 — OOP (Object-Oriented Programming)
# Struktur Data — Stack dan Queue


# OlahragaIntensitas mewarisi rumus dasar Olahraga dan menambahkan faktor MET.
class Olahraga:
    """Kelas dasar yang menyimpan nama dan nilai MET olahraga."""

    def __init__(self, nama, met):
        """Menyimpan nama olahraga dan nilai MET-nya."""
        self.nama = nama
        self.met = met

    def hitung_kalori(self, berat_kg, durasi_menit):
        """Menghitung kalori dari MET, berat badan, dan durasi menit."""
        return self.met * berat_kg * (durasi_menit / 60)

    def intensitas(self):
        """Mengembalikan intensitas dasar untuk Olahraga."""
        return "Sedang"


class OlahragaIntensitas(Olahraga):
    """Olahraga dengan intensitas yang mengubah hasil perhitungan kalori."""

    def __init__(self, nama, met, level):
        """Menyimpan olahraga, tingkat intensitas, dan faktor pengalinya."""
        super().__init__(nama, met)
        self.level = level
        self.faktor = DAFTAR_INTENSITAS[level]

    def hitung_kalori(self, berat_kg, durasi_menit):
        """Menghitung kalori dasar, lalu mengalikannya dengan faktor intensitas."""
        dasar = super().hitung_kalori(berat_kg, durasi_menit)
        return dasar * self.faktor

    def intensitas(self):
        """Mengembalikan tingkat intensitas yang dipilih pengguna."""
        return self.level


class Aktivitas:
    """Menyimpan satu catatan aktivitas olahraga."""

    def __init__(
            self, nama, level, durasi, berat, kalori, waktu=None, kelompok=None,
            beban_kg=None, set_count=None, repetisi=None, jarak_km=None):
        """Mengisi data catatan aktivitas beserta data tambahan yang tersedia."""
        self.nama = nama
        self.level = level
        self.durasi = durasi
        self.berat = berat
        self.kalori = kalori
        self.waktu = waktu or datetime.now().strftime("%Y-%m-%d %H:%M")
        self.kelompok = kelompok
        self.beban_kg = beban_kg
        self.set_count = set_count
        self.repetisi = repetisi
        self.jarak_km = jarak_km

    @property
    def tanggal(self):
        """Mengambil tanggal dalam format YYYY-MM-DD dari waktu aktivitas."""
        return self.waktu[:10]

    def to_dict(self):
        """Mengubah data aktivitas menjadi dictionary untuk penyimpanan JSON."""
        return self.__dict__.copy()

    @staticmethod
    def from_dict(d):
        """Memvalidasi dan mengubah dictionary JSON menjadi objek Aktivitas."""
        durasi = float(d["durasi"])
        berat = float(d["berat"])
        kalori = float(d["kalori"])
        if not all(math.isfinite(v) for v in (durasi, berat, kalori)):
            raise ValueError("Nilai aktivitas tidak valid")
        beban_kg = d.get("beban_kg")
        set_count = d.get("set_count")
        repetisi = d.get("repetisi")
        if beban_kg is not None:
            beban_kg = float(beban_kg)
            set_count = int(set_count)
            repetisi = int(repetisi)
            if (not math.isfinite(beban_kg) or beban_kg <= 0 or beban_kg > 1000
                    or set_count < 1 or set_count > 100
                    or repetisi < 1 or repetisi > 1000):
                raise ValueError("Detail beban aktivitas tidak valid")
        jarak_km = d.get("jarak_km")
        if jarak_km is not None:
            jarak_km = float(jarak_km)
            if not math.isfinite(jarak_km) or jarak_km <= 0 or jarak_km > 1000:
                raise ValueError("Detail jarak aktivitas tidak valid")
        return Aktivitas(str(d["nama"]), str(d["level"]), durasi, berat,
                         kalori, str(d["waktu"]), d.get("kelompok"),
                         beban_kg, set_count, repetisi, jarak_km)


# ======================================================================

class Stack:
    """Struktur data Stack dengan prinsip LIFO untuk fitur Undo."""

    def __init__(self):
        """Menyiapkan list kosong sebagai penyimpanan Stack."""
        self._data = []

    def push(self, item):
        """Menambahkan item ke bagian atas Stack."""
        self._data.append(item)

    def pop(self):
        """Mengambil dan menghapus item paling atas, atau None jika kosong."""
        if self.is_empty():
            return None
        return self._data.pop()

    def peek(self):
        """Melihat item paling atas tanpa menghapusnya."""
        return None if self.is_empty() else self._data[-1]

    def is_empty(self):
        """Memeriksa apakah Stack tidak memiliki data."""
        return len(self._data) == 0

    def size(self):
        """Mengembalikan jumlah item dalam Stack."""
        return len(self._data)

    def clear(self):
        """Menghapus seluruh item dalam Stack."""
        self._data.clear()


class Queue:
    """Struktur data Queue dengan prinsip FIFO untuk rencana latihan."""

    def __init__(self):
        """Menyiapkan deque kosong sebagai penyimpanan Queue."""
        self._data = deque()

    def enqueue(self, item):
        """Menambahkan item ke bagian belakang Queue."""
        self._data.append(item)

    def dequeue(self):
        """Mengambil dan menghapus item paling depan Queue."""
        if self.is_empty():
            return None
        return self._data.popleft()

    def is_empty(self):
        """Memeriksa apakah Queue tidak memiliki data."""
        return len(self._data) == 0

    def items(self):
        """Mengembalikan salinan isi Queue dalam bentuk list."""
        return list(self._data)
