def _cek(*nilai):
    """Semua ukuran harus bilangan positif."""
    for n in nilai:
        if n <= 0:
            raise ValueError("Ukuran harus lebih dari 0.")

def luas(alas, tinggi):
    """Luas jajar genjang = alas x tinggi"""
    _cek(alas, tinggi)
    return alas * tinggi


def keliling(alas, sisi_miring):
    """Keliling jajar genjang = 2 x (alas + sisi miring)"""
    _cek(alas, sisi_miring)
    return 2 * (alas + sisi_miring)