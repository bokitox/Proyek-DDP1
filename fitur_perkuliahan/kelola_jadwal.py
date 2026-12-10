from storage.simpan_perkuliahan import muat_jadwal, simpan_jadwal
from storage.file_helper import bersihkan_input
from models.jadwal import Jadwal
import random

# generate ID unik untuk jadwal
def buat_id_jadwal():
    return "JDW" + str(random.randint(10000, 99999))

# tambah jadwal baru
def tambah_jadwal(hari, jam_mulai, jam_selesai, mata_kuliah, dosen, ruangan, kelas):
    list_jadwal = muat_jadwal()
    
    id_baru = buat_id_jadwal()
    matkul_bersih = bersihkan_input(mata_kuliah)
    dosen_bersih = bersihkan_input(dosen)
    ruangan_bersih = bersihkan_input(ruangan)
    kelas_bersih = bersihkan_input(kelas)
    
    jadwal_baru = Jadwal(id_baru, hari, jam_mulai, jam_selesai, matkul_bersih, dosen_bersih, ruangan_bersih, kelas_bersih)
    list_jadwal.append(jadwal_baru)
    
    return simpan_jadwal(list_jadwal)

# ambil semua jadwal
def ambil_semua_jadwal():
    return muat_jadwal()

# filter jadwal berdasarkan hari
def filter_jadwal_hari(hari):
    semua = muat_jadwal()
    if hari == "Semua":
        return semua
    hasil = []
    for j in semua:
        if j.hari == hari:
            hasil.append(j)
    return hasil

# hapus jadwal berdasarkan ID
def hapus_jadwal(id_jadwal):
    semua = muat_jadwal()
    baru = []
    for j in semua:
        if j.id_jadwal != id_jadwal:
            baru.append(j)
    return simpan_jadwal(baru)

# urutkan jadwal per hari dengan urutan hari yang benar
def urutkan_jadwal_per_hari():
    semua = muat_jadwal()
    urutan_hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu"]
    
    hasil = {}
    for hari in urutan_hari:
        hasil[hari] = []
    
    for j in semua:
        if j.hari in hasil:
            hasil[j.hari].append(j)
    
    return hasil
