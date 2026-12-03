import importlib
import os

# (nama folder, label menu) - sesuai folder di project
BANGUN = [
    ("persegi", "Persegi"),
    ("persegi_panjang", "Persegi Panjang"),
    ("belah_ketupat", "Belah Ketupat"),
    ("jajar_genjang", "Jajar Genjang"),
    ("trapesium", "Trapesium"),
    ("segitiga_siku", "Segitiga Siku-Siku"),
    ("segitiga_kaki", "Segitiga Sama Kaki"),
    ("segitiga_sisi", "Segitiga Sama Sisi"),
    ("segi_lima", "Segi Lima"),
    ("segi_enam", "Segi Enam"),
    ("lingkaran", "Lingkaran"),
]


def cls():
    os.system("cls" if os.name == "nt" else "clear")


def muat():
    """Return (bangun yang siap dipakai, label yang view.py-nya belum ada)."""
    siap, belum = [], []
    for folder, label in BANGUN:
        try:
            siap.append((label, importlib.import_module(f"{folder}.view")))
        except ModuleNotFoundError as e:
            if e.name not in (folder, f"{folder}.view"):
                raise
            belum.append(label)
    return siap, belum


def menu_utama():
    daftar, belum = muat()
    while True:
        cls()
        print("=== KALKULATOR BANGUN DATAR ===")
        for i, (label, _) in enumerate(daftar, 1):
            print(f"{i}. {label}")
        print("0. Keluar")
        if belum:
            print(f"\n(Belum ada view.py: {', '.join(belum)})")

        pilihan = input(f"\nPilih (0-{len(daftar)}): ").strip()
        if pilihan == "0":
            print("Makasih udah pakai kalkulatornya!")
            break
        if pilihan.isdigit() and 1 <= int(pilihan) <= len(daftar):
            daftar[int(pilihan) - 1][1].tampilkan_submenu()
        else:
            input("Pilihan tidak valid. Tekan Enter...")