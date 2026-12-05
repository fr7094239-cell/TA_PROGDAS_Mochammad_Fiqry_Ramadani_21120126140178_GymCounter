"""Jendela utama dan alur interaksi aplikasi."""

import math
import tkinter as tk
from datetime import datetime, timedelta
from tkinter import messagebox, ttk
from PIL import Image, ImageDraw, ImageFilter, ImageTk

from .calculations import (
    format_jarak,
    format_kkal,
    hitung_estimasi_kalori,
    setara_makanan,
    status_target,
    validasi_detail_beban,
    validasi_input,
    validasi_jarak,
    validasi_target,)

from .config import (
    ABU,
    AKSEN,
    AKSEN_GELAP,
    BERAT_DEFAULT,
    BG,
    BIRU_MUDA,
    DAFTAR_INTENSITAS,
    DAFTAR_KELOMPOK_OTOT,
    DAFTAR_MET,
    DESKRIPSI_INTENSITAS,
    ESTIMASI,
    FIELD,
    FONT,
    GARIS,
    HEADER,
    HIJAU,
    KALORI,
    KARTU,
    KECEPATAN_JALAN_KAKI,
    NAMA_HARI,
    NAMA_HARI_PENUH,
    NAVY,
    OLAHRAGA_BERJARAK,
    OLAHRAGA_KALORI_DARI_JARAK,
    TARGET_DEFAULT,
    TEKS,
)
from .models import OlahragaIntensitas, Queue, Aktivitas
from .storage import PencatatKalori
from .widgets import PilihanSegmen, TombolModern, buat_entry, buat_kartu, buat_label_kecil


# GUI Tkinter — form, tombol, tabel riwayat, grafik, dan antrian aplikasi.
# MODUL 8 — GUI Programming
# MODUL 2 — Pengkondisian; MODUL 3 — Perulangan; MODUL 5 — OOP.
# ======================================================================
class AplikasiKalori(tk.Tk):
    def __init__(self):
        # Siapkan data, variabel formulir, gaya, lalu susun seluruh tampilan.
        super().__init__()
        self.title("KaloriKU")
        self.geometry("1040x720")
        self.minsize(900, 620)
        self.configure(bg=BG)

        self.pencatat = PencatatKalori()
        self.antrian = Queue()          # antrian rencana latihan

        self.var_berat = tk.StringVar(value=str(BERAT_DEFAULT))
        self.var_olahraga = tk.StringVar()
        self.var_kelompok = tk.StringVar(value=DAFTAR_KELOMPOK_OTOT[0])
        self.var_beban = tk.StringVar()
        self.var_set_count = tk.StringVar()
        self.var_repetisi = tk.StringVar()
        self.var_jarak = tk.StringVar()
        self.var_satuan_jarak = tk.StringVar(value="km")
        self.var_level = tk.StringVar(value="Sedang")
        self.var_durasi = tk.StringVar(value="30")
        self.var_target = tk.StringVar(value=str(TARGET_DEFAULT))
        self.var_hasil = tk.StringVar(value="-")
        self.var_setara = tk.StringVar(value="Isi data lalu tekan Hitung")

        self._persen = 0
        self._progress_tampil = 0
        self._progress_animasi_id = None
        self._warna_progress = ABU
        self._hasil_animasi_id = None
        self._logo_animasi_id = None
        self._logo_image_tk = None
        self._scroll_animasi_id = None
        self._scroll_target_y = 0
        self._scroll_sisa_delta = 0.0

        self._atur_style()
        self._buat_header()
        self._buat_body()
        self._isi_tabel()
        self._update_total()
        self.bind("<Return>", lambda e: self.aksi_hitung())

    # ------------------------------------------------------------ style
    def _atur_style(self):
        # Gaya ttk mengatur tabel, dropdown, dan scrollbar.
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("Treeview", background=KARTU, fieldbackground=KARTU,
                        foreground=TEKS, rowheight=28, borderwidth=0, font=(FONT, 10))
        style.configure("Treeview.Heading", background=HEADER, foreground="white",
                        font=(FONT, 10, "bold"), relief="flat", padding=6)
        style.map("Treeview.Heading", background=[("active", HEADER)])
        style.map("Treeview", background=[("selected", GARIS)],
                  foreground=[("selected", TEKS)])
        style.configure("TCombobox", fieldbackground=FIELD, background=FIELD,
                        foreground=TEKS, arrowcolor=ABU, padding=6,
                        bordercolor=GARIS, lightcolor=FIELD, darkcolor=FIELD)
        style.map("TCombobox", fieldbackground=[("readonly", FIELD)],
                  foreground=[("readonly", TEKS)])
        style.configure(
            "TScrollbar", background=FIELD, troughcolor=BG,
            bordercolor=BG, arrowcolor=TEKS)
        self.option_add("*TCombobox*Listbox.font", (FONT, 10))
        self.option_add("*TCombobox*Listbox.background", KARTU)
        self.option_add("*TCombobox*Listbox.foreground", TEKS)
        self.option_add("*TCombobox*Listbox.selectBackground", GARIS)
        self.option_add("*TCombobox*Listbox.selectForeground", TEKS)
        self.option_add("*TCombobox*Listbox.relief", "solid")
        self.option_add("*TCombobox*Listbox.borderWidth", 1)
        self.option_add("*TCombobox*Listbox.highlightThickness", 0)

    # ----------------------------------------------------------- header
    def _buat_header(self):
        header = tk.Frame(self, bg=HEADER, padx=28, pady=16)
        header.pack(fill="x")

        kiri = tk.Frame(header, bg=HEADER)
        kiri.pack(side="left", fill="x", expand=True)
        logo_row = tk.Frame(kiri, bg=HEADER)
        logo_row.pack(anchor="w")

        self.cv_logo_api = tk.Canvas(
            logo_row, width=72, height=72, bg=HEADER,
            highlightthickness=0, borderwidth=0)
        self.cv_logo_api.pack(side="left", padx=(0, 12))

        teks_logo = tk.Frame(logo_row, bg=HEADER)
        teks_logo.pack(side="left", anchor="center")
        tk.Label(teks_logo, text="KALORIKU", bg=HEADER, fg="white",
                 font=(FONT, 22, "bold")).pack(anchor="w")
        tk.Label(teks_logo, text="Gerak Hari Ini, Lebih Dekat ke Target",
                 bg=HEADER, fg=BIRU_MUDA,
                 font=(FONT, 9, "bold")).pack(anchor="w", pady=(3, 0))

        self.lbl_header_badge = tk.Label(
            header, text="FITNESS TRACKER  •  HARIAN",
            bg=AKSEN, fg="white", padx=14, pady=8,
            font=(FONT, 8, "bold"))
        self.lbl_header_badge.pack(side="right", ipadx=2)

        self._logo_frame = 0
        self._animasi_logo_api()

    # ------------------------------------------------------------- body
    def _buat_body(self):
        # Susun area yang bisa di-scroll: input, ringkasan, grafik, dan riwayat.
        area = tk.Frame(self, bg=BG)
        area.pack(fill="both", expand=True)
        self.cv_body = tk.Canvas(
            area, bg=BG, highlightthickness=0, borderwidth=0,
            yscrollincrement=1)
        scrollbar = ttk.Scrollbar(
            area, orient="vertical", command=self.cv_body.yview)
        self.cv_body.configure(yscrollcommand=scrollbar.set)
        self.cv_body.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        body = tk.Frame(self.cv_body, bg=BG)
        self._body_window = self.cv_body.create_window(
            (0, 0), window=body, anchor="nw")
        body.bind("<Configure>", self._atur_scrollregion)
        self.cv_body.bind("<Configure>", self._atur_lebar_body)
        self.bind_all("<MouseWheel>", self._scroll_body, add="+")
        self.bind_all("<Button-4>", self._scroll_body, add="+")
        self.bind_all("<Button-5>", self._scroll_body, add="+")

        body.pack_propagate(True)
        body.grid_propagate(True)
        body.configure(padx=16, pady=12)
        body.columnconfigure(0, weight=1, uniform="kol")
        body.columnconfigure(1, weight=1, uniform="kol")
        body.rowconfigure(0, weight=0)
        body.rowconfigure(1, weight=1)

        kolom_kiri = tk.Frame(body, bg=BG)
        kolom_kiri.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        kolom_kanan = tk.Frame(body, bg=BG)
        kolom_kanan.grid(row=0, column=1, sticky="nsew", padx=(8, 0))

        self._kartu_input(kolom_kiri)
        self._kartu_total(kolom_kanan)
        self._kartu_grafik(kolom_kanan)
        self._kartu_riwayat(body)

    def _atur_scrollregion(self, _event=None):
        self.cv_body.configure(scrollregion=self.cv_body.bbox("all"))

    def _atur_lebar_body(self, event):
        self.cv_body.itemconfigure(self._body_window, width=event.width)

    def _scrollbar_body(self, *args):
        if self._scroll_animasi_id is not None:
            self.after_cancel(self._scroll_animasi_id)
            self._scroll_animasi_id = None
        self._scroll_sisa_delta = 0.0
        self.cv_body.yview(*args)

    def _scroll_body(self, event):
        x, y = self.winfo_pointerxy()
        canvas_x = self.cv_body.winfo_rootx()
        canvas_y = self.cv_body.winfo_rooty()
        if not (canvas_x <= x < canvas_x + self.cv_body.winfo_width()
                and canvas_y <= y < canvas_y + self.cv_body.winfo_height()):
            return
        widget = self.winfo_containing(x, y)
        if isinstance(widget, (ttk.Treeview, tk.Listbox, tk.Text)):
            return

        if getattr(event, "num", None) == 4:
            jarak = -60
        elif getattr(event, "num", None) == 5:
            jarak = 60
        else:
            delta = getattr(event, "delta", 0)
            perpindahan = -delta * 0.5 + self._scroll_sisa_delta
            jarak = math.trunc(perpindahan)
            self._scroll_sisa_delta = perpindahan - jarak
        if not jarak:
            return "break"

        batas = self.cv_body.bbox("all")
        if batas is None:
            return "break"
        tinggi_area = batas[3] - batas[1]
        posisi_maks = max(0, tinggi_area - self.cv_body.winfo_height())
        if self._scroll_animasi_id is None:
            self._scroll_target_y = round(
                self.cv_body.yview()[0] * tinggi_area)
        self._scroll_target_y = min(
            posisi_maks, max(0, self._scroll_target_y + int(jarak)))
        if self._scroll_animasi_id is None:
            self._scroll_animasi_id = self.after(8, self._gerakkan_scroll)
        return "break"

    def _gerakkan_scroll(self):
        batas = self.cv_body.bbox("all")
        if batas is None:
            self._scroll_animasi_id = None
            return
        tinggi_area = batas[3] - batas[1]
        if tinggi_area <= 0:
            self._scroll_animasi_id = None
            return

        posisi_maks = max(0, tinggi_area - self.cv_body.winfo_height())
        self._scroll_target_y = min(posisi_maks, max(0, self._scroll_target_y))
        posisi = round(self.cv_body.yview()[0] * tinggi_area)
        sisa = self._scroll_target_y - posisi
        if sisa == 0:
            self._scroll_animasi_id = None
            return

        langkah = min(abs(sisa), 6)
        self.cv_body.yview_scroll(langkah if sisa > 0 else -langkah, "units")
        self._scroll_animasi_id = self.after(8, self._gerakkan_scroll)

    # -------------------------------------------------------- kartu input
    def _kartu_input(self, parent):
        # Form latihan mengumpulkan data yang dipakai kalkulasi dan pencatatan.
        kartu, isi = buat_kartu(parent, "🏃  Input Latihan")
        kartu.pack(fill="x")
        isi.columnconfigure(0, weight=1)
        isi.columnconfigure(1, weight=1)

        buat_label_kecil(isi, "BERAT BADAN (KG)").grid(row=0, column=0, sticky="w")
        buat_label_kecil(isi, "DURASI WAKTU (MENIT)").grid(
            row=0, column=1, sticky="w", padx=(10, 0))
        buat_entry(isi, self.var_berat).grid(row=1, column=0, sticky="we", ipady=5, pady=(2, 8))
        buat_entry(isi, self.var_durasi).grid(row=1, column=1, sticky="we", ipady=5,
                                              pady=(2, 8), padx=(10, 0))

        buat_label_kecil(isi, "DURASI CEPAT").grid(row=2, column=0, columnspan=2, sticky="w")
        frm_durasi = tk.Frame(isi, bg=KARTU)
        frm_durasi.grid(row=3, column=0, columnspan=2, sticky="w", pady=(2, 8))
        for menit in (15, 30, 45, 60):
            tombol = TombolModern(
                frm_durasi, f"{menit} mnt",
                lambda nilai=menit: self._set_durasi_cepat(nilai),
                warna=FIELD, hover=GARIS, fg=TEKS)
            tombol.config(font=(FONT, 9, "bold"), padx=10, pady=4)
            tombol.pack(side="left", padx=(0, 6))

        buat_label_kecil(isi, "JENIS OLAHRAGA").grid(row=4, column=0, columnspan=2, sticky="w")
        nama_list = []
        for nama in DAFTAR_MET:                      # perulangan mengisi combobox
            nama_list.append(nama)
        cb = ttk.Combobox(isi, textvariable=self.var_olahraga, state="readonly",
                          values=nama_list, font=(FONT, 11))
        cb.current(0)
        cb.grid(row=5, column=0, columnspan=2, sticky="we", pady=(2, 8))
        cb.bind("<<ComboboxSelected>>", self._toggle_kelompok)

        self.lbl_kelompok = buat_label_kecil(isi, "KELOMPOK OTOT")
        self.lbl_kelompok.grid(row=6, column=0, columnspan=2, sticky="w")
        self.cb_kelompok = ttk.Combobox(
            isi, textvariable=self.var_kelompok, state="readonly",
            values=DAFTAR_KELOMPOK_OTOT, font=(FONT, 11))
        self.cb_kelompok.grid(row=7, column=0, columnspan=2, sticky="we", pady=(2, 8))

        self.lbl_detail_beban = buat_label_kecil(
            isi, "BEBAN (KG)  •  SET  •  REPETISI")
        self.lbl_detail_beban.grid(row=8, column=0, columnspan=2, sticky="w")
        self.frm_detail_beban = tk.Frame(isi, bg=KARTU)
        self.frm_detail_beban.grid(row=9, column=0, columnspan=2, sticky="we", pady=(2, 8))
        for kolom in range(3):
            self.frm_detail_beban.columnconfigure(kolom, weight=1)
        for kolom, (var, label) in enumerate((
                (self.var_beban, "Beban kg"),
                (self.var_set_count, "Set"),
                (self.var_repetisi, "Repetisi"))):
            buat_entry(self.frm_detail_beban, var, lebar=8).grid(
                row=0, column=kolom, sticky="we",
                padx=(0, 6) if kolom < 2 else 0, ipady=4)
            tk.Label(
                self.frm_detail_beban, text=label, bg=KARTU, fg=ABU,
                font=(FONT, 8)).grid(row=1, column=kolom, sticky="w")

        self.lbl_jarak = buat_label_kecil(isi, "JARAK TEMPUH")
        self.lbl_jarak.grid(row=10, column=0, columnspan=2, sticky="w")
        self.frm_jarak = tk.Frame(isi, bg=KARTU)
        self.frm_jarak.grid(row=11, column=0, columnspan=2, sticky="we", pady=(2, 8))
        self.frm_jarak.columnconfigure(0, weight=1)
        buat_entry(self.frm_jarak, self.var_jarak, lebar=12).grid(
            row=0, column=0, sticky="we", ipady=4, padx=(0, 8))
        self.cb_satuan_jarak = ttk.Combobox(
            self.frm_jarak, textvariable=self.var_satuan_jarak,
            values=("km", "m"), state="readonly", width=6, font=(FONT, 10))
        self.cb_satuan_jarak.grid(row=0, column=1, sticky="e")
        tk.Label(
            self.frm_jarak, text="Masukkan jarak latihan", bg=KARTU, fg=ABU,
            font=(FONT, 8)).grid(row=1, column=0, columnspan=2, sticky="w")

        buat_label_kecil(isi, "INTENSITAS").grid(row=12, column=0, columnspan=2, sticky="w")
        PilihanSegmen(isi, self.var_level, list(DAFTAR_INTENSITAS.keys())).grid(
            row=13, column=0, columnspan=2, sticky="we", pady=(2, 10))
        self.lbl_deskripsi_intensitas = tk.Label(
            isi, bg=KARTU, fg=TEKS, font=(FONT, 9), justify="left",
            anchor="w", wraplength=420)
        self.lbl_deskripsi_intensitas.grid(
            row=14, column=0, columnspan=2, sticky="we", pady=(0, 8))
        self.var_level.trace_add("write", self._intensitas_berubah)
        self._update_deskripsi_intensitas()
        self._toggle_kelompok()

        # kotak hasil estimasi
        kotak = tk.Frame(
            isi, bg=ESTIMASI, highlightbackground=GARIS, highlightthickness=1)
        kotak.grid(row=15, column=0, columnspan=2, sticky="we", pady=(0, 10))
        tk.Label(kotak, text="ESTIMASI KALORI TERBAKAR", bg=ESTIMASI, fg=ABU,
                 font=(FONT, 8, "bold")).pack(anchor="w", padx=12, pady=(8, 0))
        self.lbl_hasil = tk.Label(
            kotak, textvariable=self.var_hasil, bg=ESTIMASI, fg=KALORI,
            font=(FONT, 22, "bold"))
        self.lbl_hasil.pack(anchor="w", padx=12)
        tk.Label(kotak, textvariable=self.var_setara, bg=ESTIMASI, fg=TEKS,
                 font=(FONT, 9)).pack(anchor="w", padx=12, pady=(0, 8))

        frm_btn = tk.Frame(isi, bg=KARTU)
        frm_btn.grid(row=16, column=0, columnspan=2, sticky="we")
        TombolModern(frm_btn, "Hitung", self.aksi_hitung,
                     warna=FIELD, hover=GARIS, fg=NAVY).pack(side="left", padx=(0, 6))
        TombolModern(frm_btn, "💾 Catat ke Riwayat", self.aksi_catat).pack(side="left", padx=6)
        TombolModern(frm_btn, "+ Antrian", self.aksi_enqueue,
                     warna=FIELD, hover=GARIS, fg=NAVY).pack(side="left", padx=6)

    # -------------------------------------------------------- kartu total
    def _kartu_total(self, parent):
        # Ringkasan harian menampilkan total, target, progress, dan pesan misi.
        kartu, isi = buat_kartu(parent, "📅  Total Kalori Hari Ini")
        kartu.pack(fill="x")

        baris = tk.Frame(isi, bg=KARTU)
        baris.pack(fill="x")

        ringkas = tk.Frame(baris, bg=KARTU)
        ringkas.pack(side="left", fill="x", expand=True)
        tk.Label(ringkas, text="TOTAL HARI INI", bg=KARTU, fg=ABU,
                 font=(FONT, 9, "bold")).pack(anchor="w")
        self.lbl_total = tk.Label(ringkas, text="0 kkal", bg=KARTU, fg=TEKS,
                                  font=(FONT, 30, "bold"))
        self.lbl_total.pack(anchor="w", pady=(2, 4))

        target_box = tk.Frame(ringkas, bg=ESTIMASI, padx=10, pady=6)
        target_box.pack(anchor="w", pady=(2, 0))
        tk.Label(target_box, text="TARGET", bg=ESTIMASI, fg=ABU,
                 font=(FONT, 8, "bold")).grid(row=0, column=0, sticky="w")
        ent = buat_entry(target_box, self.var_target, lebar=8)
        ent.grid(row=1, column=0, sticky="w", ipady=4)
        perintah_validasi = (self.register(self._validasi_target_entry), "%P")
        ent.configure(validate="key", validatecommand=perintah_validasi)
        ent.bind("<KeyRelease>", lambda e: self._update_total())

        self.cv_goal = tk.Canvas(
            baris, width=108, height=108, bg=KARTU, highlightthickness=0)
        self.cv_goal.pack(side="right", padx=(12, 0))
        self.cv_goal.bind("<Configure>", lambda e: self._gambar_goal())

        self.cv_progress = tk.Canvas(isi, height=16, bg=KARTU, highlightthickness=0)
        self.cv_progress.pack(fill="x", pady=(12, 6))
        self.cv_progress.bind("<Configure>", lambda e: self._gambar_progress())

        self.lbl_status = tk.Label(isi, text="", bg=KARTU,
                                   font=(FONT, 10, "bold"))
        self.lbl_status.pack(anchor="w", pady=(2, 0))
        self.lbl_misi = tk.Label(
            isi, text="", bg=ESTIMASI, fg=TEKS, font=(FONT, 9, "bold"),
            padx=12, pady=9, anchor="w")
        self.lbl_misi.pack(fill="x", pady=(8, 0))

    def _validasi_target_entry(self, nilai):
        if not nilai:
            return True
        if (nilai.count(".") + nilai.count(",") > 1
                or any(karakter not in "0123456789.," for karakter in nilai)):
            return False

        nilai_normal = nilai.replace(",", ".").rstrip(".") or "0"
        try:
            if float(nilai_normal) == 0:
                return True
            validasi_target(nilai_normal)
        except ValueError:
            return False
        return True

    def _set_durasi_cepat(self, menit):
        self.var_durasi.set(str(menit))

    # ------------------------------------------------------- kartu grafik
    def _kartu_grafik(self, parent):
        # Grafik merangkum kalori dan jumlah sesi untuk tujuh hari terakhir.
        kartu, isi = buat_kartu(parent, "📊  Progres 7 Hari Terakhir")
        kartu.pack(fill="both", expand=True, pady=(12, 0))

        ringkasan = tk.Frame(isi, bg=KARTU)
        ringkasan.pack(fill="x", pady=(0, 10))
        ringkasan.columnconfigure(0, weight=1)
        ringkasan.columnconfigure(1, weight=1)

        kartu_kalori = tk.Frame(ringkasan, bg=ESTIMASI, padx=12, pady=9,
                                highlightthickness=1, highlightbackground=GARIS)
        kartu_kalori.grid(row=0, column=0, sticky="we", padx=(0, 5))
        tk.Label(kartu_kalori, text="TOTAL 7 HARI", bg=ESTIMASI, fg=ABU,
                 font=(FONT, 8, "bold")).pack(anchor="w")
        self.lbl_week_calories = tk.Label(
            kartu_kalori, text="0 kkal", bg=ESTIMASI, fg=KALORI,
            font=(FONT, 14, "bold"))
        self.lbl_week_calories.pack(anchor="w", pady=(2, 0))

        kartu_latihan = tk.Frame(ringkasan, bg=FIELD, padx=12, pady=9,
                                 highlightthickness=1, highlightbackground=GARIS)
        kartu_latihan.grid(row=0, column=1, sticky="we", padx=(5, 0))
        tk.Label(kartu_latihan, text="AKTIVITAS 7 HARI", bg=FIELD, fg=ABU,
                 font=(FONT, 8, "bold")).pack(anchor="w")
        self.lbl_week_sessions = tk.Label(
            kartu_latihan, text="0 sesi", bg=FIELD, fg=TEKS,
            font=(FONT, 13, "bold"), wraplength=180, justify="left")
        self.lbl_week_sessions.pack(anchor="w", pady=(2, 0))

        self.cv_chart = tk.Canvas(isi, height=190, bg=KARTU, highlightthickness=0)
        self.cv_chart.pack(fill="both", expand=True)
        self.cv_chart.bind("<Configure>", lambda e: self._gambar_chart())

    # ------------------------------------------------------ kartu riwayat
    def _kartu_riwayat(self, body):
        # Tabel riwayat dipasangkan dengan daftar rencana latihan FIFO.
        kartu, isi = buat_kartu(body, "🗒  Riwayat Latihan")
        kartu.grid(row=1, column=0, sticky="nsew", padx=(0, 8), pady=(12, 0))

        kolom = ("waktu", "olahraga", "intensitas", "durasi", "kalori")
        judul = ("Waktu", "Olahraga", "Intensitas", "Durasi (mnt)", "Kalori (kkal)")
        lebar = (115, 130, 80, 85, 95)
        frm_tabel = tk.Frame(isi, bg=KARTU)
        frm_tabel.pack(fill="both", expand=True)
        self.tabel = ttk.Treeview(frm_tabel, columns=kolom, show="headings", height=7)
        for k, j, w in zip(kolom, judul, lebar):
            self.tabel.heading(k, text=j)
            self.tabel.column(k, width=w, anchor="center")
        self.tabel.tag_configure("genap", background=BG, foreground=TEKS)
        self.tabel.tag_configure("ganjil", background=KARTU, foreground=TEKS)
        sb = ttk.Scrollbar(frm_tabel, orient="vertical", command=self.tabel.yview)
        self.tabel.configure(yscrollcommand=sb.set)
        self.tabel.pack(side="left", fill="both", expand=True)
        sb.pack(side="left", fill="y")

        frm_aksi = tk.Frame(isi, bg=KARTU)
        frm_aksi.pack(fill="x", pady=(8, 0))
        TombolModern(frm_aksi, "↩ Undo", self.aksi_undo,
                     warna=FIELD, hover=GARIS, fg=ABU).pack(side="left", padx=(0, 6))
        TombolModern(frm_aksi, "Rekap Harian", self.aksi_rekap,
                     warna=FIELD, hover=GARIS, fg=TEKS).pack(side="left", padx=6)
        TombolModern(frm_aksi, "Reset Riwayat", self.aksi_reset,
                     warna=FIELD, hover=GARIS, fg=NAVY).pack(side="left", padx=6)

        # kartu antrian
        kartu2, isi2 = buat_kartu(body, "⏳  Antrian Rencana (FIFO)")
        kartu2.grid(row=1, column=1, sticky="nsew", padx=(8, 0), pady=(12, 0))
        self.lst_antrian = tk.Listbox(isi2, height=7, relief="flat", bg=FIELD, fg=TEKS,
                                      font=(FONT, 10), highlightthickness=1,
                                      highlightbackground=GARIS, selectbackground=GARIS,
                                      selectforeground=TEKS, activestyle="none")
        self.lst_antrian.pack(fill="both", expand=True)
        TombolModern(isi2, "▶ Kerjakan Berikutnya", self.aksi_dequeue,
                     warna=FIELD, hover=GARIS, fg=NAVY).pack(anchor="w", pady=(8, 0))
        self._isi_antrian()

    # -------------------------------------------------------- gambar
    def _gambar_progress(self):
        # Gambar ulang progress bar dan lingkaran target dari nilai terbaru.
        c = self.cv_progress
        c.delete("all")
        w = c.winfo_width()
        if w < 10:
            return
        c.create_rectangle(0, 1, w, 13, fill=FIELD, outline="")
        isi = w * min(self._progress_tampil, 100) / 100
        if isi > 0:
            c.create_rectangle(0, 1, isi, 13, fill=self._warna_progress, outline="")
        self._gambar_goal()

    def _gambar_goal(self):
        if not hasattr(self, "cv_goal"):
            return
        c = self.cv_goal
        c.delete("all")
        w, h = c.winfo_width(), c.winfo_height()
        if w < 20 or h < 20:
            return
        margin = 8
        c.create_oval(
            margin, margin, w - margin, h - margin,
            outline=FIELD, width=8)
        persen = min(max(self._progress_tampil, 0), 100)
        if persen > 0:
            c.create_arc(
                margin, margin, w - margin, h - margin,
                start=90, extent=-3.6 * persen, style="arc",
                outline=self._warna_progress, width=8)
        c.create_text(
            w / 2, h / 2 - 2, text=f"{self._persen:.0f}%",
            fill=TEKS, font=(FONT, 13, "bold"))
        c.create_text(
            w / 2, h / 2 + 15, text="MISI",
            fill=ABU, font=(FONT, 7, "bold"))

    def _animasi_progress(self):
        if self._progress_animasi_id is not None:
            self.after_cancel(self._progress_animasi_id)
            self._progress_animasi_id = None

        mulai = self._progress_tampil
        tujuan = min(self._persen, 100)
        langkah = 0
        jumlah_langkah = 16

        def gerak():
            nonlocal langkah
            langkah += 1
            rasio = langkah / jumlah_langkah
            halus = 1 - (1 - rasio) ** 3
            self._progress_tampil = mulai + (tujuan - mulai) * halus
            self._gambar_progress()
            if langkah < jumlah_langkah:
                self._progress_animasi_id = self.after(16, gerak)
            else:
                self._progress_tampil = tujuan
                self._progress_animasi_id = None
                self._gambar_progress()

        gerak()

    def _gambar_chart(self):
        # Canvas menggambar total kalori per hari; gold menandai target tercapai.
        c = self.cv_chart
        c.delete("all")
        w, h = c.winfo_width(), c.winfo_height()
        if w < 80 or h < 100:
            return

        rekap = self.pencatat.ringkasan_per_hari()
        hari = []                                    # list of (tanggal, label)
        for i in range(6, -1, -1):                   # 7 hari, terlama -> hari ini
            d = datetime.now() - timedelta(days=i)
            hari.append((d.strftime("%Y-%m-%d"), NAMA_HARI[d.weekday()]))

        jumlah_sesi = {}
        for aktivitas in self.pencatat.riwayat:
            jumlah_sesi[aktivitas.tanggal] = jumlah_sesi.get(aktivitas.tanggal, 0) + 1
        nilai = [rekap.get(tgl, 0) for tgl, _ in hari]
        sesi = [jumlah_sesi.get(tgl, 0) for tgl, _ in hari]
        try:
            target = float(str(self.var_target.get()).strip().replace(",", "."))
        except (TypeError, ValueError):
            target = 0
        if not math.isfinite(target):
            target = 0
        maks = max(max(nilai), target, 1)

        atas, bawah = 20, 60
        tinggi = h - atas - bawah
        lebar_slot = w / len(hari)
        lebar_bar = lebar_slot * 0.48
        c.create_line(8, atas + tinggi, w - 8, atas + tinggi,
                      fill=GARIS, width=1)

        # garis target (putus-putus)
        if target > 0:
            y = atas + tinggi - tinggi * target / maks
            target_tercapai = nilai[-1] >= target
            warna_target = HIJAU if target_tercapai else ABU
            c.create_line(0, y, w, y, fill=warna_target, dash=(4, 3))
            c.create_text(w - 4, y - 8, text=f"target {target:g}", anchor="e",
                          fill=warna_target, font=(FONT, 8))

        for i, (tgl, label) in enumerate(hari):
            x0 = i * lebar_slot + (lebar_slot - lebar_bar) / 2
            x1 = x0 + lebar_bar
            tinggi_bar = tinggi * nilai[i] / maks
            y1 = atas + tinggi
            warna = AKSEN if i == len(hari) - 1 else BIRU_MUDA
            if i == len(hari) - 1 and target > 0 and nilai[i] >= target:
                warna = HIJAU
            if nilai[i] > 0:
                c.create_rectangle(x0, y1 - tinggi_bar, x1, y1, fill=warna, outline="")
                c.create_text((x0 + x1) / 2, y1 - tinggi_bar - 9, text=f"{nilai[i]:.0f}",
                              fill=TEKS, font=(FONT, 8, "bold"))
            else:
                c.create_rectangle(x0, y1 - 2, x1, y1, fill=GARIS, outline="")
            c.create_text((x0 + x1) / 2, y1 + 11,
                          text=f"{label}\n{sesi[i]} sesi",
                          fill=AKSEN if sesi[i] else ABU,
                          font=(FONT, 8, "bold") if sesi[i] else (FONT, 8))

    # ----------------------------------------------------------- helper
    def _hentikan_animasi_hasil(self):
        if self._hasil_animasi_id is not None:
            self.after_cancel(self._hasil_animasi_id)
            self._hasil_animasi_id = None
        if hasattr(self, "lbl_hasil"):
            self.lbl_hasil.config(font=(FONT, 22, "bold"))

    def _animasi_hasil(self, kalori):
        # Hitung angka hasil naik bertahap menggunakan event loop Tkinter.
        self._hentikan_animasi_hasil()
        jumlah_langkah = 24
        langkah = 0

        def gerak():
            nonlocal langkah
            langkah += 1
            rasio = langkah / jumlah_langkah
            halus = 1 - (1 - rasio) ** 3
            nilai = kalori * halus
            ukuran = 22 + round(4 * (1 - rasio))
            self.var_hasil.set(format_kkal(nilai))
            self.lbl_hasil.config(font=(FONT, ukuran, "bold"))
            if langkah < jumlah_langkah:
                self._hasil_animasi_id = self.after(18, gerak)
            else:
                self.var_hasil.set(format_kkal(kalori))
                self.lbl_hasil.config(font=(FONT, 22, "bold"))
                self._hasil_animasi_id = None

        gerak()

    def _reset_hasil(self):
        self._hentikan_animasi_hasil()
        self.var_hasil.set("0.0 kkal")
        self.var_setara.set("Pilih latihan lalu tekan Hitung")

    def _update_deskripsi_intensitas(self):
        level = self.var_level.get()
        teks = DESKRIPSI_INTENSITAS[level]
        if self.var_olahraga.get() == "Jalan Kaki":
            kecepatan = KECEPATAN_JALAN_KAKI[level]
            teks += f" Perkiraan kecepatan: {kecepatan:.1f} km/jam."
        self.lbl_deskripsi_intensitas.config(text=teks)

    def _intensitas_berubah(self, *_):
        self._update_deskripsi_intensitas()
        self._reset_hasil()

    def _toggle_kelompok(self, _event=None):
        if _event is not None:
            _event.widget.selection_clear()
        # Tampilkan input beban atau jarak hanya untuk olahraga yang sesuai.
        nama = self.var_olahraga.get()
        if nama == "Angkat Beban":
            self.lbl_kelompok.grid()
            self.cb_kelompok.grid()
            self.lbl_detail_beban.grid()
            self.frm_detail_beban.grid()
        else:
            self.lbl_kelompok.grid_remove()
            self.cb_kelompok.grid_remove()
            self.lbl_detail_beban.grid_remove()
            self.frm_detail_beban.grid_remove()
        if nama in OLAHRAGA_BERJARAK:
            self.lbl_jarak.grid()
            self.frm_jarak.grid()
            self.var_satuan_jarak.set("m" if nama == "Berenang" else "km")
        else:
            self.lbl_jarak.grid_remove()
            self.frm_jarak.grid_remove()
        self._update_deskripsi_intensitas()
        self._reset_hasil()

    def _ambil_input(self):
        """Kumpulkan data formulir; tampilkan peringatan jika input tidak valid."""
        try:
            berat, durasi = validasi_input(self.var_berat.get(), self.var_durasi.get())
        except ValueError as err:
            messagebox.showwarning("Input tidak valid", str(err))
            return None
        nama = self.var_olahraga.get()
        level = self.var_level.get()
        olahraga = OlahragaIntensitas(nama, DAFTAR_MET[nama], level)
        kelompok = self.var_kelompok.get() if nama == "Angkat Beban" else None
        detail_beban = (None, None, None)
        if nama == "Angkat Beban":
            try:
                detail_beban = validasi_detail_beban(
                    self.var_beban.get(),
                    self.var_set_count.get(),
                    self.var_repetisi.get())
            except ValueError as err:
                messagebox.showwarning("Detail latihan tidak valid", str(err))
                return None
        jarak_km = None
        if nama in OLAHRAGA_BERJARAK:
            try:
                jarak_km = validasi_jarak(
                    self.var_jarak.get(),
                    self.var_satuan_jarak.get(),
                    durasi)
            except ValueError as err:
                messagebox.showwarning("Jarak tidak valid", str(err))
                return None
        return olahraga, berat, durasi, kelompok, *detail_beban, jarak_km

    def _isi_tabel(self):
        # Tampilkan catatan terbaru di baris teratas.
        for item in self.tabel.get_children():
            self.tabel.delete(item)
        for idx, a in enumerate(reversed(self.pencatat.riwayat)):    # terbaru di atas
            tag = "genap" if idx % 2 else "ganjil"
            nama = f"{a.nama} ({a.kelompok})" if a.kelompok else a.nama
            if a.beban_kg is not None:
                nama += f" · {a.beban_kg:g} kg × {a.set_count} × {a.repetisi}"
            if a.jarak_km is not None:
                nama += f" · {format_jarak(a.jarak_km)}"
            self.tabel.insert("", "end", tags=(tag,),
                              values=(a.waktu, nama, a.level,
                                      f"{a.durasi:g}", f"{a.kalori:.1f}"))

    def _isi_antrian(self):
        # Perbarui daftar rencana sesuai urutan FIFO.
        self.lst_antrian.delete(0, "end")
        if self.antrian.is_empty():
            self.lst_antrian.insert("end", "  (antrian kosong)")
            self.lst_antrian.itemconfig(0, fg=ABU)
            return
        for i, (nama, level, durasi, kelompok, beban, set_count, repetisi, jarak_km) in enumerate(
                self.antrian.items(), start=1):
            detail = f" ({kelompok})" if kelompok else ""
            if beban is not None:
                detail += f" · {beban:g} kg × {set_count} × {repetisi}"
            if jarak_km is not None:
                detail += f" · {format_jarak(jarak_km)}"
            self.lst_antrian.insert(
                "end", f"  {i}. {nama}{detail}  •  {level}  •  {durasi:g} mnt")

    def _update_total(self):
        # Segarkan ringkasan harian/mingguan, status target, dan grafik.
        hari_ini = datetime.now().strftime("%Y-%m-%d")
        total = self.pencatat.total_harian(hari_ini)
        self.lbl_total.config(text=format_kkal(total))
        tanggal_periode = {
            (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d")
            for i in range(7)
        }
        aktivitas_minggu = [
            aktivitas for aktivitas in self.pencatat.riwayat
            if aktivitas.tanggal in tanggal_periode
        ]
        total_minggu = sum(aktivitas.kalori for aktivitas in aktivitas_minggu)
        self.lbl_week_calories.config(text=format_kkal(total_minggu))
        self.lbl_week_sessions.config(
            text=f"{len(aktivitas_minggu)} sesi"
            f"  •  {len({aktivitas.tanggal for aktivitas in aktivitas_minggu})} hari aktif")
        try:
            target = float(str(self.var_target.get()).strip().replace(",", "."))
        except (TypeError, ValueError):
            target = 0
        if not math.isfinite(target):
            target = 0
        teks, warna = status_target(total, target)
        self.lbl_status.config(text=teks, fg=warna)
        self._persen = total / target * 100 if target > 0 else 0
        self._warna_progress = warna
        if target <= 0:
            misi = "🎯  Atur target kalori untuk memulai misi."
        elif self._persen >= 100:
            misi = "🏆  Misi selesai! Kamu berhasil mencapai target hari ini."
        elif self._persen >= 70:
            misi = f"🔥  Tinggal {format_kkal(target - total)} lagi menuju target!"
        elif self._persen >= 30:
            misi = "⚡  Progres bagus! Satu latihan lagi bisa mendekatkanmu."
        else:
            misi = "🚀  Misi dimulai dari satu gerakan. Yuk catat latihanmu!"
        self.lbl_misi.config(text=misi)
        self._animasi_progress()
        self._gambar_chart()

    def _catat(
            self, olahraga, berat, durasi, kelompok=None, beban_kg=None,
            set_count=None, repetisi=None, jarak_km=None):
        # Satu alur pencatatan dipakai tombol Catat dan eksekusi antrian.
        kalori = hitung_estimasi_kalori(olahraga, berat, durasi, jarak_km)
        aktivitas = Aktivitas(olahraga.nama, olahraga.intensitas(), durasi, berat, kalori,
                              kelompok=kelompok, beban_kg=beban_kg,
                              set_count=set_count, repetisi=repetisi,
                              jarak_km=jarak_km)
        self.pencatat.tambah(aktivitas)
        self._isi_tabel()
        self._update_total()
        return kalori

    # ------------------------------------------------------------ aksi
    def aksi_hitung(self):
        # Estimasikan kalori tanpa menambahkan aktivitas ke riwayat.
        data = self._ambil_input()
        if data is None:
            return
        olahraga, berat, durasi = data[:3]
        jarak_km = data[-1]
        kalori = hitung_estimasi_kalori(olahraga, berat, durasi, jarak_km)
        self._animasi_hasil(kalori)
        if olahraga.nama == "Jalan Kaki":
            kecepatan = KECEPATAN_JALAN_KAKI[olahraga.level]
            self.var_setara.set(f"Perkiraan kecepatan • {kecepatan:.1f} km/jam")
        elif olahraga.nama in OLAHRAGA_KALORI_DARI_JARAK:
            kecepatan = jarak_km / (durasi / 60)
            self.var_setara.set(
                f"Perkiraan dari jarak • {kecepatan:.1f} km/jam")
        else:
            self.var_setara.set(setara_makanan(kalori))

    def aksi_catat(self):
        # Hitung, simpan aktivitas, lalu tampilkan konfirmasi.
        data = self._ambil_input()
        if data is None:
            return
        try:
            kalori = self._catat(*data)
        except OSError as err:
            messagebox.showerror(
                "Penyimpanan gagal",
                f"Riwayat tidak dapat disimpan.\n\nDetail: {err}")
            return
        self._animasi_hasil(kalori)
        olahraga, _berat, durasi = data[:3]
        jarak_km = data[-1]
        if olahraga.nama == "Jalan Kaki":
            kecepatan = KECEPATAN_JALAN_KAKI[olahraga.level]
            keterangan = f"Kecepatan {kecepatan:.1f} km/jam"
        elif olahraga.nama in OLAHRAGA_KALORI_DARI_JARAK:
            kecepatan = jarak_km / (durasi / 60)
            keterangan = f"{format_jarak(jarak_km)} • {kecepatan:.1f} km/jam"
        else:
            keterangan = setara_makanan(kalori)
        self.var_setara.set("✔ Tercatat • " + keterangan)

    def aksi_enqueue(self):
        # Validasi dan simpan rencana latihan tanpa mencatatnya dahulu.
        try:
            _, durasi = validasi_input("1", self.var_durasi.get())
        except ValueError as err:
            messagebox.showwarning("Input tidak valid", str(err))
            return
        nama = self.var_olahraga.get()
        kelompok = self.var_kelompok.get() if nama == "Angkat Beban" else None
        detail_beban = (None, None, None)
        if nama == "Angkat Beban":
            try:
                detail_beban = validasi_detail_beban(
                    self.var_beban.get(),
                    self.var_set_count.get(),
                    self.var_repetisi.get())
            except ValueError as err:
                messagebox.showwarning("Detail latihan tidak valid", str(err))
                return
        jarak_km = None
        if nama in OLAHRAGA_BERJARAK:
            try:
                jarak_km = validasi_jarak(
                    self.var_jarak.get(),
                    self.var_satuan_jarak.get(),
                    durasi)
            except ValueError as err:
                messagebox.showwarning("Jarak tidak valid", str(err))
                return
        self.antrian.enqueue(
            (nama, self.var_level.get(), durasi, kelompok, *detail_beban, jarak_km))
        self._isi_antrian()

    def aksi_dequeue(self):
        """Kerjakan rencana paling awal dari antrian FIFO."""
        if self.antrian.is_empty():
            messagebox.showinfo("Antrian", "Antrian rencana masih kosong.")
            return
        try:
            berat, _ = validasi_input(self.var_berat.get(), "1")
        except ValueError as err:
            messagebox.showwarning("Input tidak valid", str(err))
            return
        (nama, level, durasi, kelompok, beban, set_count, repetisi,
         jarak_km) = self.antrian.items()[0]
        olahraga = OlahragaIntensitas(nama, DAFTAR_MET[nama], level)
        try:
            kalori = self._catat(
                olahraga, berat, durasi, kelompok, beban,
                set_count, repetisi, jarak_km)
        except OSError as err:
            messagebox.showerror(
                "Penyimpanan gagal",
                f"Riwayat tidak dapat disimpan.\n\nDetail: {err}")
            return
        self.antrian.dequeue()
        self._isi_antrian()
        self._animasi_hasil(kalori)
        if nama in OLAHRAGA_KALORI_DARI_JARAK and jarak_km is not None:
            kecepatan = jarak_km / (durasi / 60)
            detail_jarak = f" • {format_jarak(jarak_km)} • {kecepatan:.1f} km/jam"
        elif nama == "Jalan Kaki":
            kecepatan = KECEPATAN_JALAN_KAKI[level]
            detail_jarak = f" • {kecepatan:.1f} km/jam"
        else:
            detail_jarak = ""
        self.var_setara.set(f"✔ Rencana dikerjakan: {nama}{detail_jarak}")

    def aksi_undo(self):
        try:
            terakhir = self.pencatat.undo()
        except OSError as err:
            messagebox.showerror(
                "Penyimpanan gagal",
                f"Perubahan riwayat tidak dapat disimpan.\n\nDetail: {err}")
            return
        if terakhir is None:
            self.var_setara.set("Tidak ada catatan yang bisa di-undo")
            messagebox.showinfo("Undo", "Tidak ada catatan yang bisa di-undo.")
            return
        self._isi_tabel()
        self._update_total()
        self._hentikan_animasi_hasil()
        self.var_hasil.set("-")
        self.var_setara.set(
            f"Di-undo dan diarsipkan: {terakhir.nama} "
            f"({terakhir.kalori:.1f} kkal)")

    def aksi_rekap(self):
        rekap = self.pencatat.ringkasan_per_hari()
        if not rekap:
            messagebox.showinfo("Rekap Harian", "Belum ada riwayat.")
            return
        baris = []
        for tgl in sorted(rekap, reverse=True):
            baris.append(f"{tgl}  :  {format_kkal(rekap[tgl])}")
        messagebox.showinfo("Rekap Kalori Harian", "\n".join(baris))

    def aksi_reset(self):
        if not self.pencatat.riwayat:
            self.var_setara.set("Riwayat latihan sudah kosong")
            messagebox.showinfo("Reset Riwayat", "Riwayat latihan sudah kosong.")
            return
        if not messagebox.askyesno(
                "Reset semua riwayat?",
                "Riwayat aktif akan dikosongkan dan catatan dipindahkan ke arsip. "
                "Lanjutkan?"):
            return
        try:
            self.pencatat.reset()
        except OSError as err:
            messagebox.showerror(
                "Reset gagal",
                f"Perubahan riwayat tidak dapat disimpan.\n\nDetail: {err}")
            return
        self._isi_tabel()
        self._update_total()
        self._hentikan_animasi_hasil()
        self.var_hasil.set("-")
        self.var_setara.set("Riwayat direset; catatan tersimpan di arsip")

    def _animasi_logo_api(self):
        """Merender logo api HD dengan antialiasing dan efek cahaya."""
        if not hasattr(self, "cv_logo_api"):
            return

        frame = getattr(self, "_logo_frame", 0)
        phase = frame % 20
        sway = (phase - 10) * 0.16

        scale = 4
        size = 72 * scale
        center = size / 2

        flame = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(flame)

        def points(values):
            return [(int(x * scale), int(y * scale)) for x, y in values]

        # Lapisan luar dengan bentuk api yang lebih organik dan halus.
        draw.polygon(points([
            (18 + sway, 64), (9, 54), (7, 41), (11, 29),
            (18, 23), (21 + sway * 0.5, 13), (27, 22),
            (31, 7), (39, 21), (47, 31), (49 + sway * 0.4, 43),
            (45, 57), (36 + sway, 65),
        ]), fill=(84, 33, 168, 255))

        # Lapisan oranye memiliki lekukan dan tinggi yang berubah.
        draw.polygon(points([
            (18 + sway, 60), (12, 51), (13, 39), (20, 31),
            (24 + sway * 0.3, 36), (29, 22), (35, 31),
            (42, 39), (43 + sway * 0.3, 51), (36, 60),
        ]), fill=(135, 59, 235, 255))

        # Lapisan kuning dan inti panas.
        draw.polygon(points([
            (20, 58), (16, 49), (20 + sway * 0.2, 39),
            (27, 31), (31 + sway * 0.2, 40),
            (38, 46), (35, 56), (28, 61),
        ]), fill=(245, 196, 81, 255))

        draw.polygon(points([
            (24, 56), (21, 50), (24, 43),
            (28, 38), (32, 45), (32, 53), (28, 57),
        ]), fill=(237, 229, 252, 255))

        # Glow lembut di balik api.
        glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        glow_draw = ImageDraw.Draw(glow)
        glow_draw.ellipse((int(12 * scale), int(18 * scale), int(60 * scale), int(68 * scale)),
                          fill=(135, 59, 235, 64))
        glow = glow.filter(ImageFilter.GaussianBlur(7 * scale))

        glow.alpha_composite(flame)
        flame = glow.resize((72, 72), Image.Resampling.LANCZOS)

        self._logo_image_tk = ImageTk.PhotoImage(flame)
        canvas = self.cv_logo_api
        canvas.delete("all")
        canvas.create_image(36, 36, image=self._logo_image_tk)

        self._logo_frame = frame + 1
        self._logo_animasi_id = self.after(120, self._animasi_logo_api)
