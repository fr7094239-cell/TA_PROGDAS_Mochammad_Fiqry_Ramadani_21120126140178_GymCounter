"""Model aktivitas olahraga serta struktur data Stack dan Queue."""

import math
from collections import deque
from datetime import datetime

from .config import DAFTAR_INTENSITAS


# OlahragaIntensitas mewarisi rumus dasar Olahraga dan menambahkan faktor MET.
class Olahraga:
    """Kelas dasar: olahraga dengan nilai MET tetap."""

    def __init__(self, nama, met):
        self.nama = nama
        self.met = met

    def hitung_kalori(self, berat_kg, durasi_menit):
        # MODUL 4: method dengan parameter & return value
        return self.met * berat_kg * (durasi_menit / 60)

    def intensitas(self):
        return "Sedang"


class OlahragaIntensitas(Olahraga):
    """Turunan Olahraga: kalori dikali faktor intensitas (method di-override)."""

    def __init__(self, nama, met, level):
        super().__init__(nama, met)
        self.level = level
        self.faktor = DAFTAR_INTENSITAS[level]

    def hitung_kalori(self, berat_kg, durasi_menit):
        dasar = super().hitung_kalori(berat_kg, durasi_menit)
        return dasar * self.faktor

    def intensitas(self):
        return self.level


class Aktivitas:
    """Satu catatan latihan yang dapat disimpan sebagai objek dan JSON."""

    def __init__(
            self, nama, level, durasi, berat, kalori, waktu=None, kelompok=None,
            beban_kg=None, set_count=None, repetisi=None, jarak_km=None):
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
        return self.waktu[:10]

    def to_dict(self):
        # Konversi ke dictionary agar bisa ditulis oleh modul storage.
        return self.__dict__.copy()

    @staticmethod
    def from_dict(d):
        # Validasi ulang data dari file sebelum dipakai sebagai aktivitas.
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
    """Stack LIFO; UNDO mengambil aktivitas terakhir yang ditambahkan."""

    def __init__(self):
        self._data = []

    def push(self, item):
        self._data.append(item)

    def pop(self):
        if self.is_empty():
            return None
        return self._data.pop()

    def peek(self):
        return None if self.is_empty() else self._data[-1]

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def clear(self):
        self._data.clear()


class Queue:
    """Queue FIFO; rencana latihan dijalankan sesuai urutan masuk."""

    def __init__(self):
        self._data = deque()

    def enqueue(self, item):
        self._data.append(item)

    def dequeue(self):
        if self.is_empty():
            return None
        return self._data.popleft()

    def is_empty(self):
        return len(self._data) == 0

    def items(self):
        return list(self._data)
