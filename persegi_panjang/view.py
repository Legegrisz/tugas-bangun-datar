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
        print("=== PERSEGI PANJANG ===")
        print("1. Hitung Luas")
        print("2. Hitung Keliling")
        print("0. Kembali")

        pilihan = input("\nPilih: ").strip()
        if pilihan == "0":
            break
        if pilihan not in ("1", "2"):
            input("Pilihan tidak valid. Tekan Enter...")
            continue

        p = input_angka("Panjang (p): ")
        l = input_angka("Lebar (l)  : ")
        if pilihan == "1":
            print(f"Luas     = p x l = {core.luas(p, l):.2f}")
        else:
            print(f"Keliling = 2 x (p + l) = {core.keliling(p, l):.2f}")
        input("\nTekan Enter untuk lanjut...")