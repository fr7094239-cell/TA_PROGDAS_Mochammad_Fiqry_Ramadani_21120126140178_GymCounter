"""Validasi input dan fungsi perhitungan kalori."""

import math

from .config import (
    ABU,
    AKSEN,
    KECEPATAN_JALAN_KAKI,
    KECEPATAN_MAKSIMAL_MANUSIA_KMH,
    OLAHRAGA_KALORI_DARI_JARAK,
)
# MODUL 4 — Function dan Method
# ======================================================================
# Fungsi validasi mengubah teks formulir menjadi angka atau memberi pesan error.
def validasi_input(berat_str, durasi_str):
    """Validasi input angka. Return (berat, durasi) atau raise ValueError."""
    try:
        berat = float(str(berat_str).strip().replace(",", "."))
        durasi = float(str(durasi_str).strip().replace(",", "."))
    except (AttributeError, TypeError, ValueError):
        raise ValueError("Berat dan durasi harus berupa angka.")

    if not math.isfinite(berat) or berat <= 0 or berat > 300:
        raise ValueError("Berat badan harus antara 1 - 300 kg.")
    if not math.isfinite(durasi) or durasi <= 0 or durasi > 600:
        raise ValueError("Durasi harus antara 1 - 600 menit.")
    return berat, durasi


def validasi_detail_beban(beban_str, set_str, repetisi_str):
    """Validasi detail latihan beban: beban, set, dan repetisi."""
    try:
        beban = float(str(beban_str).strip().replace(",", "."))
        set_count = int(str(set_str).strip())
        repetisi = int(str(repetisi_str).strip())
    except (TypeError, ValueError):
        raise ValueError("Isi beban, jumlah set, dan repetisi dengan angka yang valid.")

    if not math.isfinite(beban) or beban <= 0 or beban > 1000:
        raise ValueError("Beban harus lebih dari 0 hingga 1000 kg.")
    if not 1 <= set_count <= 100:
        raise ValueError("Jumlah set harus antara 1 - 100.")
    if not 1 <= repetisi <= 1000:
        raise ValueError("Jumlah repetisi harus antara 1 - 1000.")
    return beban, set_count, repetisi


def validasi_jarak(jarak_str, satuan, durasi_menit=None):
    """Validasi jarak dan ubah meter ke kilometer untuk perhitungan."""
    try:
        jarak = float(str(jarak_str).strip().replace(",", "."))
    except (TypeError, ValueError):
        raise ValueError("Jarak harus diisi dengan angka yang valid.")
    if not math.isfinite(jarak) or jarak <= 0:
        raise ValueError("Jarak harus lebih besar dari 0.")

    if satuan == "m":
        jarak /= 1000
    elif satuan == "km":
        pass
    else:
        raise ValueError("Satuan jarak harus km atau m.")

    if durasi_menit is not None:
        if not math.isfinite(float(durasi_menit)) or float(durasi_menit) <= 0:
            raise ValueError("Durasi harus lebih besar dari 0.")
        jarak_maksimal = KECEPATAN_MAKSIMAL_MANUSIA_KMH * (float(durasi_menit) / 60)
    else:
        jarak_maksimal = KECEPATAN_MAKSIMAL_MANUSIA_KMH

    if jarak > jarak_maksimal:
        jarak_maksimal_m = jarak_maksimal * 1000
        raise ValueError(
            f"Jarak melewati batas kecepatan manusia; maksimal {jarak_maksimal:g} km "
            f"atau {jarak_maksimal_m:g} m."
        )
    return jarak
    
def validasi_target(target_str):
    """Validasi target kalori harian."""
    try:
        target = float(str(target_str).strip().replace(",", "."))
    except (TypeError, ValueError):
        raise ValueError("Target harus diisi dengan angka yang valid.")
    if not math.isfinite(target) or target <= 0 or target > 5000:
        raise ValueError("Target harus lebih besar dari 0 hingga 5000 kkal.")
    return target 
    


def format_jarak(jarak_km):
    """Mengubah jarak kilometer menjadi teks km atau m."""
    if jarak_km < 1:
        return f"{jarak_km * 1000:g} m"
    return f"{jarak_km:g} km"


def hitung_estimasi_kalori(olahraga, berat_kg, durasi_menit, jarak_km=None):
    """Menghitung estimasi kalori berdasarkan jenis olahraga dan datanya."""
    # Jalan kaki memakai kecepatan dari intensitas; lari memakai jarak aktual.
    if olahraga.nama == "Jalan Kaki":
        kecepatan = KECEPATAN_JALAN_KAKI[olahraga.level]
        return berat_kg * (durasi_menit / 60) * kecepatan
    if olahraga.nama in OLAHRAGA_KALORI_DARI_JARAK and jarak_km is not None:
        return berat_kg * jarak_km * olahraga.faktor
    return olahraga.hitung_kalori(berat_kg, durasi_menit)


def format_kkal(nilai):
    """Mengubah nilai angka menjadi teks dengan satu angka desimal dan satuan kkal."""
    return f"{nilai:,.1f} kkal"


def validasi_estimasi_kalori(kalori):
    """Validasi estimasi kalori agar berada dalam rentang yang wajar."""
    if not math.isfinite(kalori) or kalori < 0 or kalori > 500:
        raise ValueError("Estimasi kalori harus antara 0 - 500 kkal.")
    return kalori
    if not 1 <= set_count <= 100:
        raise ValueError("Jumlah set harus antara 1 - 100.")
        
        
    



def status_target(total, target):
    """Pilih pesan dan warna status dari progres menuju target harian."""
    if target <= 0:
        return "Target belum diatur", ABU
    persen = total / target * 100
    if persen >= 100:
        return f"Target tercapai! ({persen:.0f}%)", AKSEN
    elif persen >= 50:
        return f"Hampir sampai ({persen:.0f}%)", AKSEN
    elif persen > 0:
        return f"Terus semangat ({persen:.0f}%)", ABU
    return "Belum ada aktivitas hari ini", ABU



def setara_makanan(kalori):
    """Berikan perbandingan makanan sederhana untuk konteks estimasi."""
    if kalori < 120:
        nama, kkal = "buah pisang", 90
    elif kalori < 400:
        nama, kkal = "buah donat", 200
    else:
        nama, kkal = "piring nasi goreng", 350
    return f"setara ± {kalori / kkal:.1f} {nama}"


# ======================================================================
