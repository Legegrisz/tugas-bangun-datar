
def _cek(*nilai):
    """Semua ukuran harus bilangan positif."""
    for n in nilai:
        if n <= 0:
            raise ValueError("Ukuran harus lebih dari 0.")

def luas(d1, d2):
    """Luas belah ketupat = (d1 x d2) / 2"""
    _cek(d1, d2)
    return (d1 * d2) / 2


def keliling(sisi):
    """Keliling belah ketupat = 4 x sisi"""
    _cek(sisi)
    return 4 * sisi