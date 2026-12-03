def _cek(*nilai):
    """Semua ukuran harus bilangan positif."""
    for n in nilai:
        if n <= 0:
            raise ValueError("Ukuran harus lebih dari 0.")

def luas(sisi):
    """Luas persegi = sisi x sisi"""
    _cek(sisi)
    return sisi * sisi


def keliling(sisi):
    """Keliling persegi = 4 x sisi"""
    _cek(sisi)
    return 4 * sisi