"""Berisi kelas Kontak untuk menjalankan program Manajemen Kontak"""

import dokumen


class Kontak:
    def __init__(self):
        self.kontak = dokumen.membuka_kontak()

    def melihat_kontak(self):
        # melihat semua kontak
        if self.kontak:
            for num, item in enumerate(self.kontak, start=1):
                print(f'{num}. ' + item)
        else:
            print("Kontak masih kosong!")
            return 1

    def menambah_kontak(self):
        # menambahkan kontak baru
        nama = input("Masukkan nama kontak yang baru: ")
        phone = input("Masukkan nomor hp kontak yang baru: ")
        email = input("Masukkan email kontak yang baru: ")
        kontak_baru = f'{nama} ({phone}, {email})' + '\n'

        self.kontak.append(kontak_baru)

        print("Kontak baru berhasil ditambahkan!")

    def menghapus_kontak(self):
        # mengahapus kontak
        if self.melihat_kontak() == 1:
            return

        try:
            i_hapus = int(input("Masukkan nomor kontak yang akan dihapus: "))
            kontak_dihapus = self.kontak[i_hapus - 1]

            del self.kontak[i_hapus - 1]
            dokumen.menyimpan_kontak(isi=self.kontak)

            print(f"{kontak_dihapus} yang dimaksud sudah dihapus")

        except ValueError:
            print("Input harus berupa angka!")
        except IndexError:
            print("Nomor kontak tidak valid!")

    def keluar_kontak(self):
        dokumen.menyimpan_kontak(isi=self.kontak)
