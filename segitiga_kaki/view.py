"""view.py - Tampilan input/output Segitiga Sama Kaki."""
from segitiga_kaki import core


def _input_angka(label):
    """Minta angka positif dari user, ulangi sampai valid."""
    while True:
        try:
            nilai = float(input(f"{label}: ").replace(",", "."))
            if nilai <= 0:
                print("  ! Harus lebih dari 0, coba lagi.")
                continue
            return nilai
        except ValueError:
            print("  ! Input harus berupa angka, coba lagi.")


def _hitung_luas():
    alas = _input_angka("Panjang alas")
    sisi_kaki = _input_angka("Panjang sisi kaki")
    print(f"\n>> Luas Segitiga Sama Kaki = {core.luas(alas, sisi_kaki):.2f}")


def _hitung_keliling():
    alas = _input_angka("Panjang alas")
    sisi_kaki = _input_angka("Panjang sisi kaki")
    print(f"\n>> Keliling Segitiga Sama Kaki = {core.keliling(alas, sisi_kaki):.2f}")


def tampilkan_submenu():
    while True:
        print("\n=== SEGITIGA SAMA KAKI ===")
        print("1. Hitung Luas")
        print("2. Hitung Keliling")
        print("3. Kembali ke Menu Utama")
        pilihan = input("Pilih (1-3): ").strip()

        try:
            match pilihan:
                case "1":
                    _hitung_luas()
                case "2":
                    _hitung_keliling()
                case "3":
                    break
                case _:
                    print("Pilihan tidak valid.")
        except ValueError as e:
            print(f"  ! {e}")