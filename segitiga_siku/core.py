import math


def sisi_miring(alas, tinggi):
    return math.sqrt(alas ** 2 + tinggi ** 2)


def luas(alas, tinggi):
    return 0.5 * alas * tinggi


def keliling(alas, tinggi):
    return alas + tinggi + sisi_miring(alas, tinggi)