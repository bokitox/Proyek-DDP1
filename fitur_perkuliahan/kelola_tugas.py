from storage.simpan_perkuliahan import muat_tugas, simpan_tugas
from storage.file_helper import bersihkan_input
from models.tugas import Tugas
import random

# generate ID unik untuk tugas
def buat_id_tugas():
    return "TSK" + str(random.randint(10000, 99999))

# tambah tugas baru
def tambah_tugas(judul, mata_kuliah, jenis, deadline, prioritas):
    list_tugas = muat_tugas()
    
    id_baru = buat_id_tugas()
    judul_bersih = bersihkan_input(judul)
    matkul_bersih = bersihkan_input(mata_kuliah)
    jenis_bersih = bersihkan_input(jenis)
    
    tugas_baru = Tugas(id_baru, judul_bersih, matkul_bersih, jenis_bersih, deadline, prioritas, "Belum Selesai")
    list_tugas.append(tugas_baru)
    
    return simpan_tugas(list_tugas)

# ambil semua tugas
def ambil_semua_tugas():
    return muat_tugas()

# ubah status tugas jadi selesai berdasarkan ID
def ubah_status_selesai(id_tugas):
    semua = muat_tugas()
    for t in semua:
        if t.id_tugas == id_tugas:
            t.status = "Selesai"
    return simpan_tugas(semua)

# hapus tugas berdasarkan ID
def hapus_tugas(id_tugas):
    semua = muat_tugas()
    baru = []
    for t in semua:
        if t.id_tugas != id_tugas:
            baru.append(t)
    return simpan_tugas(baru)

# urutkan tugas berdasarkan prioritas
def urutkan_tugas_prioritas():
    semua = muat_tugas()
    tinggi = []
    sedang = []
    rendah = []
    
    for t in semua:
        if t.prioritas == "Tinggi":
            tinggi.append(t)
        elif t.prioritas == "Sedang":
            sedang.append(t)
        else:
            rendah.append(t)
    
    return tinggi + sedang + rendah

# filter tugas berdasarkan status
def filter_tugas_status(status):
    semua = muat_tugas()
    if status == "Semua":
        return semua
    hasil = []
    for t in semua:
        if t.status == status:
            hasil.append(t)
    return hasil
