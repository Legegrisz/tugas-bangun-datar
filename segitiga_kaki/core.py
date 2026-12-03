"""core.py - Rumus Segitiga Sama Kaki (luas & keliling)."""
import math


def _cek(*nilai):
    """Semua ukuran harus bilangan positif."""
    for n in nilai:
        if n <= 0:
            raise ValueError("Ukuran harus lebih dari 0.")



def tinggi(alas, sisi_kaki):
    """Tinggi = akar(sisi_kaki^2 - (alas/2)^2)"""
    _cek(alas, sisi_kaki)
    if 2 * sisi_kaki <= alas:
        raise ValueError("Segitiga tidak valid: 2 x sisi kaki harus lebih besar dari alas.")
    return math.sqrt(sisi_kaki * 2 - (alas / 2) * 2)


def luas(alas, sisi_kaki):
    """Luas segitiga sama kaki = 1/2 x alas x tinggi"""
    return 0.5 * alas * tinggi(alas, sisi_kaki)


def keliling(alas, sisi_kaki):
    """Keliling segitiga sama kaki = alas + 2 x sisi kaki"""
    tinggi(alas, sisi_kaki)  # sekalian validasi
    return alas + 2 * sisi_kaki