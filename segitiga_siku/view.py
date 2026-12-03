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
        print("=== SEGITIGA SIKU-SIKU ===")
        print("1. Hitung Luas")
        print("2. Hitung Keliling")
        print("0. Kembali")

        pilihan = input("\nPilih: ").strip()
        if pilihan == "0":
            break
        if pilihan not in ("1", "2"):
            input("Pilihan tidak valid. Tekan Enter...")
            continue

        alas = input_angka("Alas   : ")
        tinggi = input_angka("Tinggi : ")
        if pilihan == "1":
            print(f"Luas     = 1/2 x a x t = {core.luas(alas, tinggi):.2f}")
        else:
            print(f"Sisi miring = √(a² + t²) = {core.sisi_miring(alas, tinggi):.2f}")
            print(f"Keliling    = a + t + sisi miring = {core.keliling(alas, tinggi):.2f}")
        input("\nTekan Enter untuk lanjut...")