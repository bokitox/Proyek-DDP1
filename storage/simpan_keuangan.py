from storage.file_helper import baca_file, tulis_file
from models.transaksi import Transaksi
from models.utang_piutang import UtangPiutang

# baca semua transaksi dari file
def muat_transaksi():
    baris_list = baca_file("transaksi.txt")
    hasil = []
    for baris in baris_list:
        obj = Transaksi.dari_string(baris)
        if obj:
            hasil.append(obj)
    return hasil

# simpan semua transaksi ke file
def simpan_transaksi(list_transaksi):
    data_string = []
    for t in list_transaksi:
        data_string.append(t.ke_string())
    return tulis_file("transaksi.txt", data_string)

# baca semua utang piutang dari file
def muat_utang_piutang():
    baris_list = baca_file("utang_piutang.txt")
    hasil = []
    for baris in baris_list:
        obj = UtangPiutang.dari_string(baris)
        if obj:
            hasil.append(obj)
    return hasil

# simpan semua utang piutang ke file
def simpan_utang_piutang(list_up):
    data_string = []
    for up in list_up:
        data_string.append(up.ke_string())
    return tulis_file("utang_piutang.txt", data_string)
