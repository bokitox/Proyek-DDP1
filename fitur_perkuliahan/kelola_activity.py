from storage.simpan_perkuliahan import muat_aktivitas, simpan_aktivitas
from storage.file_helper import bersihkan_input
from models.aktivitas import Aktivitas
import random

# generate ID unik untuk aktivitas
def buat_id_aktivitas():
    return "AKT" + str(random.randint(10000, 99999))

# tambah aktivitas baru
def tambah_aktivitas(kategori, nama_kegiatan, tanggal, waktu, lokasi):
    list_aktivitas = muat_aktivitas()
    
    id_baru = buat_id_aktivitas()
    nama_bersih = bersihkan_input(nama_kegiatan)
    waktu_bersih = bersihkan_input(waktu)
    lokasi_bersih = bersihkan_input(lokasi)
    
    aktivitas_baru = Aktivitas(id_baru, kategori, nama_bersih, tanggal, waktu_bersih, lokasi_bersih, "Belum Selesai")
    list_aktivitas.append(aktivitas_baru)
    
    return simpan_aktivitas(list_aktivitas)

# ambil semua aktivitas
def ambil_semua_aktivitas():
    return muat_aktivitas()

# ubah status aktivitas jadi selesai berdasarkan ID
def ubah_status_aktivitas_selesai(id_aktivitas):
    semua = muat_aktivitas()
    for a in semua:
        if a.id_aktivitas == id_aktivitas:
            a.status = "Selesai"
    return simpan_aktivitas(semua)

# hapus aktivitas berdasarkan ID
def hapus_aktivitas(id_aktivitas):
    semua = muat_aktivitas()
    baru = []
    for a in semua:
        if a.id_aktivitas != id_aktivitas:
            baru.append(a)
    return simpan_aktivitas(baru)

# filter aktivitas berdasarkan kategori
def filter_aktivitas_kategori(kategori):
    semua = muat_aktivitas()
    if kategori == "Semua":
        return semua
    hasil = []
    for a in semua:
        if a.kategori == kategori:
            hasil.append(a)
    return hasil

# filter aktivitas berdasarkan status
def filter_aktivitas_status(status):
    semua = muat_aktivitas()
    if status == "Semua":
        return semua
    hasil = []
    for a in semua:
        if a.status == status:
            hasil.append(a)
    return hasil
