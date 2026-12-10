from storage.simpan_keuangan import muat_utang_piutang, simpan_utang_piutang
from storage.file_helper import bersihkan_input
from models.utang_piutang import UtangPiutang
import random

# generate ID unik untuk utang piutang
def buat_id_up():
    return "UP" + str(random.randint(10000, 99999))

# tambah data utang piutang baru
def tambah_utang_piutang(jenis, nama_orang, nominal, tanggal):
    list_up = muat_utang_piutang()
    
    id_baru = buat_id_up()
    nama_bersih = bersihkan_input(nama_orang)
    
    up_baru = UtangPiutang(id_baru, jenis, nama_bersih, nominal, tanggal, "Belum Lunas")
    list_up.append(up_baru)
    
    return simpan_utang_piutang(list_up)

# ambil semua utang piutang
def ambil_semua_utang_piutang():
    return muat_utang_piutang()

# ubah status jadi lunas berdasarkan ID
def ubah_status_lunas(id_up):
    semua = muat_utang_piutang()
    for up in semua:
        if up.id_up == id_up:
            up.status = "Lunas"
    return simpan_utang_piutang(semua)

# hapus utang piutang berdasarkan ID
def hapus_utang_piutang(id_up):
    semua = muat_utang_piutang()
    baru = []
    for up in semua:
        if up.id_up != id_up:
            baru.append(up)
    return simpan_utang_piutang(baru)

# hitung total utang yang belum lunas
def hitung_total_utang_belum_lunas():
    semua = muat_utang_piutang()
    total = 0
    for up in semua:
        if up.jenis == "Utang" and up.status == "Belum Lunas":
            total = total + up.nominal
    return total

# hitung total piutang yang belum lunas
def hitung_total_piutang_belum_lunas():
    semua = muat_utang_piutang()
    total = 0
    for up in semua:
        if up.jenis == "Piutang" and up.status == "Belum Lunas":
            total = total + up.nominal
    return total
