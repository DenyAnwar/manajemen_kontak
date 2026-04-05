"""Berisi fungsi membuka dan menyimpan kontak"""


def membuka_kontak(path='kontak.txt'):
    with open(path, mode='r') as file:
        # file.readlines ini mengembalikan list of string
        # makanya bisa menggunakan self.kontak.append(kontak_baru)
        # di method menambah_kontak()
        kontak = file.readlines()
    return kontak


def menyimpan_kontak(path='kontak.txt', isi=None):
    if isi is None:
        raise ValueError("Isi kontak tidak boleh kosong")
    with open(path, mode='w') as file:
        file.writelines(isi)
