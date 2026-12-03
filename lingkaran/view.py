import os

from . import core


def input_angka(pesan):
    while True:
        try:
            nilai = float(input(pesan).replace(",", "."))
            if nilai > 0:
                return nilai
            print("Harus lebih dari 0.")
        except ValueError:
            print("Masukin angka yang bener ya.")


def tampilkan_submenu():
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print("=== LINGKARAN ===")
        print("1. Hitung Luas")
        print("2. Hitung Keliling")
        print("0. Kembali")

        pilihan = input("\nPilih: ").strip()
        if pilihan == "0":
            break
        if pilihan not in ("1", "2"):
            input("Pilihan tidak valid. Tekan Enter...")
            continue

        r = input_angka("Jari-jari (r): ")
        if pilihan == "1":
            print(f"Luas     = π x r² = {core.luas(r):.2f}")
        else:
            print(f"Keliling = 2 x π x r = {core.keliling(r):.2f}")
        input("\nTekan Enter untuk lanjut...")