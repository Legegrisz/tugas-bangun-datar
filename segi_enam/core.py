import math


def _cek(*nilai):
    """Semua ukuran harus bilangan positif."""
    for n in nilai:
        if n <= 0:
            raise ValueError("Ukuran harus lebih dari 0.")



def luas(sisi):
    """Luas segi enam beraturan = (3 x akar(3) / 2) x sisi^2"""
    _cek(sisi)
    return (3 * math.sqrt(3) / 2) * sisi ** 2


def keliling(sisi):
    """Keliling segi enam beraturan = 6 x sisi"""
    _cek(sisi)
    return 6 * sisi