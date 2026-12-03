import math


def _cek(*nilai):
    """Semua ukuran harus bilangan positif."""
    for n in nilai:
        if n <= 0:
            raise ValueError("Ukuran harus lebih dari 0.")



def luas(sisi):
    """Luas segitiga sama sisi = (sisi^2 x akar(3)) / 4"""
    _cek(sisi)
    return (sisi ** 2 * math.sqrt(3)) / 4


def keliling(sisi):
    """Keliling segitiga sama sisi = 3 x sisi"""
    _cek(sisi)
    return 3 * sisi