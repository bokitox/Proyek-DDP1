from storage.simpan_keuangan import muat_transaksi, simpan_transaksi
from storage.file_helper import bersihkan_input
from models.transaksi import Transaksi
import random

# generate ID unik untuk transaksi
def buat_id_transaksi():
    return "TRX" + str(random.randint(10000, 99999))

# tambah transaksi baru
def tambah_transaksi(tanggal, jenis, kategori, nominal, catatan):
    list_transaksi = muat_transaksi()
    
    id_baru = buat_id_transaksi()
    catatan_bersih = bersihkan_input(catatan)
    
    transaksi_baru = Transaksi(id_baru, tanggal, jenis, kategori, nominal, catatan_bersih)
    list_transaksi.append(transaksi_baru)
    
    return simpan_transaksi(list_transaksi)

# ambil semua transaksi
def ambil_semua_transaksi():
    return muat_transaksi()

# filter transaksi berdasarkan kategori
def filter_transaksi_kategori(kategori):
    semua = muat_transaksi()
    if kategori == "Semua":
        return semua
    hasil = []
    for t in semua:
        if t.kategori == kategori:
            hasil.append(t)
    return hasil

# filter transaksi berdasarkan bulan
def filter_transaksi_bulan(bulan_tahun):
    semua = muat_transaksi()
    hasil = []
    for t in semua:
        bagian = t.tanggal.split("-")
        if len(bagian) == 3:
            bulan_dari_tanggal = bagian[1] + "-" + bagian[2]
            if bulan_dari_tanggal == bulan_tahun:
                hasil.append(t)
    return hasil

# hapus transaksi berdasarkan ID
def hapus_transaksi(id_transaksi):
    semua = muat_transaksi()
    baru = []
    for t in semua:
        if t.id_transaksi != id_transaksi:
            baru.append(t)
    return simpan_transaksi(baru)

# hitung total pemasukan
def hitung_total_pemasukan():
    semua = muat_transaksi()
    total = 0
    for t in semua:
        if t.jenis == "Pemasukan":
            total = total + t.nominal
    return total

# hitung total pengeluaran
def hitung_total_pengeluaran():
    semua = muat_transaksi()
    total = 0
    for t in semua:
        if t.jenis == "Pengeluaran":
            total = total + t.nominal
    return total

# hitung saldo saat ini
def hitung_saldo():
    return hitung_total_pemasukan() - hitung_total_pengeluaran()
