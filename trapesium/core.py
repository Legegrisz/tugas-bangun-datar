def _cek(*nilai):
    """Semua ukuran harus bilangan positif."""
    for n in nilai:
        if n <= 0:
            raise ValueError("Ukuran harus lebih dari 0.")

def luas(a, b, tinggi):
    """Luas trapesium = (a + b) / 2 x tinggi"""
    _cek(a, b, tinggi)
    return (a + b) / 2 * tinggi


def keliling(a, b, c, d):
    """Keliling trapesium = a + b + c + d"""
    _cek(a, b, c, d)
    return a + b + c + d