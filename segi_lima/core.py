import math

def _cek(*nilai):
    """Semua ukuran harus bilangan positif."""
    for n in nilai:
        if n <= 0:
            raise ValueError("Ukuran harus lebih dari 0.")



def luas(sisi):
    """Luas segi lima beraturan = 1/4 x akar(5 x (5 + 2 x akar(5))) x sisi^2"""
    _cek(sisi)
    return 0.25 * math.sqrt(5 * (5 + 2 * math.sqrt(5))) * sisi ** 2


def keliling(sisi):
    """Keliling segi lima beraturan = 5 x sisi"""
    _cek(sisi)
    return 5 * sisi