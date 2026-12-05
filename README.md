# TA_PROGDAS_Mochammad_Fiqry_Ramadani_21120126140178_KaloriKU

Aplikasi **KaloriKU** adalah aplikasi penghitung dan pencatat pembakaran kalori olahraga berbasis Python dan Tkinter.

## Pemetaan Modul dan Implementasi

### 1 — Variabel, Tipe Data, dan List/Dict

- **Lokasi:** `kalori_tracker/config.py`
- Menyimpan `DAFTAR_MET`, `DAFTAR_INTENSITAS`, `NAMA_HARI`, target default, berat default, dan palet warna.

### 2 — Pengkondisian

- **Lokasi:** `storage.py`, `calculations.py`, dan `ui.py`
- Mengecek tanggal aktivitas, status target, jenis olahraga, validasi input, serta kondisi tampilan aplikasi.

### 3 — Perulangan

- **Lokasi:** `storage.py`, `widgets.py`, dan `ui.py`
- Memproses riwayat, mengisi pilihan olahraga dan durasi, membuat segmen intensitas, mengisi tabel, dan menggambar grafik tujuh hari.

### 4 — Fungsi dan Method

- **Lokasi:** `calculations.py`, `models.py`, `storage.py`, dan `ui.py`
- Memvalidasi input, menghitung kalori, memformat hasil, mengelola riwayat, dan menjalankan aksi tombol.

### 5 — OOP (Object-Oriented Programming)

- **Lokasi:** `models.py`, `storage.py`, `widgets.py`, dan `ui.py`
- Menggunakan class `Olahraga`, `OlahragaIntensitas`, `Aktivitas`, `PencatatKalori`, `TombolModern`, `PilihanSegmen`, dan `AplikasiKalori`.

### 7 — Struktur Data

- **Lokasi:** `models.py` dan `storage.py`
- `Stack` digunakan untuk fitur Undo dengan prinsip LIFO.
- Catatan yang dimuat dari file tetap dapat di-Undo; tombol Reset Riwayat tersedia pada kartu Riwayat Latihan.
- `Queue` digunakan untuk rencana latihan dengan prinsip FIFO.

### 8 — GUI Programming

- **Lokasi:** `ui.py` dan `widgets.py`
- Membuat form input, total harian, progress target, grafik tujuh hari, tabel riwayat, daftar antrian, dan tombol aplikasi menggunakan Tkinter.
- Area aplikasi mengikuti roda mouse dengan animasi singkat dalam langkah piksel utuh agar gerak tetap halus dan teks tidak berbayang; tabel riwayat dan daftar antrian tetap menggunakan scroll masing-masing.

## Redesign Tampilan GUI

- Header modern dengan ikon api, nama KALORIKU, tagline, dan badge tracker harian.
- Card input latihan, total kalori, statistik mingguan, riwayat, dan antrian menggunakan layout konsisten.
- Tombol durasi cepat, tombol aksi, dan pilihan intensitas dibuat lebih seragam dengan efek hover.
- Dashboard menampilkan angka total besar, circular progress, target, progress bar, dan pesan misi.
- Grafik tujuh hari menggunakan batang ungu dengan ruang serta label yang tidak terpotong.
- Perubahan difokuskan pada widgets, layout, spacing, dan visual Tkinter; algoritma, validasi, callback, serta fitur lama tetap dipertahankan.

## Struktur File Utama

- `kalori_app.py`: Menjalankan aplikasi.
- `kalori_tracker/config.py`: Menyimpan konfigurasi dan data tetap.
- `kalori_tracker/calculations.py`: Memvalidasi input dan menghitung kalori.
- `kalori_tracker/models.py`: Berisi class olahraga, aktivitas, Stack, dan Queue.
- `kalori_tracker/storage.py`: Mengelola riwayat dan penyimpanan JSON.
- `kalori_tracker/widgets.py`: Menyediakan komponen GUI yang dapat digunakan kembali.
- `kalori_tracker/ui.py`: Mengatur tampilan dan interaksi pengguna.
- `riwayat_kalori.json`: Menyimpan riwayat aktivitas secara permanen.

## Identitas Warna KaloriKU

Aplikasi mempertahankan kombinasi ungu dan putih sebagai tema utama:

- Deep Purple `#5421A8`: header dan elemen utama.
- Electric Purple `#873BEB`: tombol utama dan indikator aktif.
- Lavender `#EDE5FC`: background pendukung dan card sekunder.
- White `#FFFFFF`: background card utama.
- Dark Navy `#263047`: teks utama.
- Soft Gold `#F5C451`: aksen pencapaian target.

## Penyimpanan Riwayat JSON

- File `riwayat_kalori.json` dibuat otomatis saat aplikasi dibuka jika belum ada; setiap penambahan aktivitas memperbaruinya.
- Fitur **Undo** menghapus aktivitas terakhir dari riwayat dan langsung menyimpan hasilnya ke JSON.
- Tombol **Reset Riwayat** mengosongkan daftar di memori dan memperbarui JSON menjadi `[]`; file JSON tidak dihapus otomatis.
- Penulisan JSON dilakukan melalui file sementara agar kegagalan simpan tidak merusak data lama; aplikasi menampilkan detail jika penyimpanan gagal.
- Riwayat tetap tersimpan dan dimuat kembali saat aplikasi dibuka, kecuali JSON dihapus atau isinya rusak.
