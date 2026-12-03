from belah_ketupat import core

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
    d1 = _input_angka("Diagonal 1 (d1)")
    d2 = _input_angka("Diagonal 2 (d2)")
    print(f"\n>> Luas Belah Ketupat = {core.luas(d1, d2):.2f}")


def _hitung_keliling():
    sisi = _input_angka("Panjang sisi")
    print(f"\n>> Keliling Belah Ketupat = {core.keliling(sisi):.2f}")


def tampilkan_submenu():
    while True:
        print("\n=== BELAH KETUPAT ===")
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