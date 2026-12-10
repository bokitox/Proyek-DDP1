from storage.simpan_perkuliahan import muat_rencana_belajar, simpan_rencana_belajar
from storage.file_helper import bersihkan_input
from models.rencana_belajar import RencanaBelajar
import random

# generate ID unik untuk rencana belajar
def buat_id_rencana():
    return "RNC" + str(random.randint(10000, 99999))

# tambah rencana belajar baru
def tambah_rencana_belajar(tanggal, mata_kuliah, materi, target_durasi, prioritas):
    list_rencana = muat_rencana_belajar()
    
    id_baru = buat_id_rencana()
    matkul_bersih = bersihkan_input(mata_kuliah)
    materi_bersih = bersihkan_input(materi)
    durasi_bersih = bersihkan_input(target_durasi)
    
    rencana_baru = RencanaBelajar(id_baru, tanggal, matkul_bersih, materi_bersih, durasi_bersih, prioritas, "Belum Selesai")
    list_rencana.append(rencana_baru)
    
    return simpan_rencana_belajar(list_rencana)

# ambil semua rencana belajar
def ambil_semua_rencana():
    return muat_rencana_belajar()

# ubah status rencana jadi selesai berdasarkan ID
def ubah_status_rencana_selesai(id_rencana):
    semua = muat_rencana_belajar()
    for r in semua:
        if r.id_rencana == id_rencana:
            r.status = "Selesai"
    return simpan_rencana_belajar(semua)

# hapus rencana belajar berdasarkan ID
def hapus_rencana_belajar(id_rencana):
    semua = muat_rencana_belajar()
    baru = []
    for r in semua:
        if r.id_rencana != id_rencana:
            baru.append(r)
    return simpan_rencana_belajar(baru)

# filter rencana berdasarkan status
def filter_rencana_status(status):
    semua = muat_rencana_belajar()
    if status == "Semua":
        return semua
    hasil = []
    for r in semua:
        if r.status == status:
            hasil.append(r)
    return hasil
