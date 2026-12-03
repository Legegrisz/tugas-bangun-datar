from trapesium import core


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
    a = _input_angka("Sisi sejajar atas (a)")
    b = _input_angka("Sisi sejajar bawah (b)")
    tinggi = _input_angka("Tinggi")
    print(f"\n>> Luas Trapesium = {core.luas(a, b, tinggi):.2f}")


def _hitung_keliling():
    a = _input_angka("Sisi sejajar atas (a)")
    b = _input_angka("Sisi sejajar bawah (b)")
    c = _input_angka("Sisi kaki kiri (c)")
    d = _input_angka("Sisi kaki kanan (d)")
    print(f"\n>> Keliling Trapesium = {core.keliling(a, b, c, d):.2f}")


def tampilkan_submenu():
    while True:
        print("\n=== TRAPESIUM ===")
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