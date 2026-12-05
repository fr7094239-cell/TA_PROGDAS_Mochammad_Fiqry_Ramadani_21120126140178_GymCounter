"""Konfigurasi, daftar olahraga, dan palet aplikasi."""

import os

# MODUL 1 — Variabel, tipe data, dan list/dict
# DAFTAR_MET, DAFTAR_INTENSITAS, dan NAMA_HARI menyimpan data tetap.
# ======================================================================
FILE_DATA = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "riwayat_kalori.json",
)
FILE_ARCHIVE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "arsip_riwayat_kalori.json",
)
# Nilai awal yang dipakai saat formulir pertama kali dibuka.
TARGET_DEFAULT = 500          # int  : target kalori harian (kkal)
BERAT_DEFAULT = 60.0          # float: berat badan default (kg)

# dict: nama olahraga -> nilai MET (Metabolic Equivalent of Task)
DAFTAR_MET = {
    "Jalan Kaki": 3.5,
    "Jogging": 7.0,
    "Lari": 9.8,
    "Bersepeda": 7.5,
    "Berenang": 6.0,
    "Lompat Tali": 12.3,
    "Senam Aerobik": 6.5,
    "Yoga": 2.5,
    "Angkat Beban": 5.0,
    "Futsal / Sepak Bola": 7.0,
    "Bulu Tangkis": 5.5,
    "Basket": 6.5,
    "Naik Tangga": 8.0,
}

# dict: tingkat intensitas -> faktor pengali
DAFTAR_INTENSITAS = {"Ringan": 0.8, "Sedang": 1.0, "Berat": 1.2}
KECEPATAN_JALAN_KAKI = {"Ringan": 3.0, "Sedang": 4.5, "Berat": 6.0}
# Batas kecepatan lari manusia untuk menjaga jarak tetap realistis (km/jam).
KECEPATAN_MAKSIMAL_MANUSIA_KMH = 44.72
DESKRIPSI_INTENSITAS = {
    "Ringan": "Ringan: napas sedikit meningkat, masih bisa bicara dengan nyaman.",
    "Sedang": "Sedang: napas mulai meningkat, masih bisa bicara kalimat pendek.",
    "Berat": "Berat: napas cepat, hanya bisa bicara beberapa kata.",
}
DAFTAR_KELOMPOK_OTOT = (
    "Dada (Chest)",
    "Punggung (Back)",
    "Bahu (Shoulders)",
    "Lengan (Arms)",
    "Kaki (Legs)",
    "Perut (Core)",
    "Seluruh Tubuh (Full Body)",
)
OLAHRAGA_BERJARAK = {
    "Jogging", "Lari",
}
OLAHRAGA_KALORI_DARI_JARAK = {"Jogging", "Lari"}

# datetime.weekday() memakai Senin sebagai indeks 0.
# list: nama hari (Senin = indeks 0, sesuai datetime.weekday())
NAMA_HARI = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]
NAMA_HARI_PENUH = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]

# Palet warna bersama agar seluruh komponen UI tetap konsisten.
BG = "#EDE5FC"
HEADER = "#5421A8"
KARTU = "#FFFFFF"
FIELD = "#EDE5FC"
GARIS = "#D8C9F5"
TEKS = "#263047"
ABU = "#6D7388"
NAVY = "#263047"
AKSEN = "#873BEB"
AKSEN_GELAP = "#5421A8"
KALORI = "#873BEB"
ESTIMASI = "#EDE5FC"
HIJAU = "#F5C451"
LAVENDER = "#EDE5FC"
UNGU_TUA = "#5421A8"
BIRU_MUDA = "#EDE5FC"
GOLD = "#F5C451"
WARNA_INTENSITAS = {
    "Ringan": LAVENDER,
    "Sedang": AKSEN,
    "Berat": UNGU_TUA,
}

FONT = "Segoe UI"


# ======================================================================
