"""Launcher aplikasi Kalori Burn Tracker."""

# Impor jendela utama dari paket; jalankan file ini dari folder proyek.
from kalori_tracker.ui import AplikasiKalori


if __name__ == "__main__":
    # mainloop menjaga jendela Tkinter tetap aktif sampai ditutup pengguna.
    AplikasiKalori().mainloop()
