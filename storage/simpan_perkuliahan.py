from storage.file_helper import baca_file, tulis_file
from models.jadwal import Jadwal
from models.tugas import Tugas
from models.rencana_belajar import RencanaBelajar
from models.aktivitas import Aktivitas

# baca semua jadwal dari file
def muat_jadwal():
    baris_list = baca_file("jadwal.txt")
    hasil = []
    for baris in baris_list:
        obj = Jadwal.dari_string(baris)
        if obj:
            hasil.append(obj)
    return hasil

# simpan semua jadwal ke file
def simpan_jadwal(list_jadwal):
    data_string = []
    for j in list_jadwal:
        data_string.append(j.ke_string())
    return tulis_file("jadwal.txt", data_string)

# baca semua tugas dari file
def muat_tugas():
    baris_list = baca_file("tugas.txt")
    hasil = []
    for baris in baris_list:
        obj = Tugas.dari_string(baris)
        if obj:
            hasil.append(obj)
    return hasil

# simpan semua tugas ke file
def simpan_tugas(list_tugas):
    data_string = []
    for t in list_tugas:
        data_string.append(t.ke_string())
    return tulis_file("tugas.txt", data_string)

# baca semua rencana belajar dari file
def muat_rencana_belajar():
    baris_list = baca_file("rencana_belajar.txt")
    hasil = []
    for baris in baris_list:
        obj = RencanaBelajar.dari_string(baris)
        if obj:
            hasil.append(obj)
    return hasil

# simpan semua rencana belajar ke file
def simpan_rencana_belajar(list_rencana):
    data_string = []
    for r in list_rencana:
        data_string.append(r.ke_string())
    return tulis_file("rencana_belajar.txt", data_string)

# baca semua aktivitas dari file
def muat_aktivitas():
    baris_list = baca_file("aktivitas.txt")
    hasil = []
    for baris in baris_list:
        obj = Aktivitas.dari_string(baris)
        if obj:
            hasil.append(obj)
    return hasil

# simpan semua aktivitas ke file
def simpan_aktivitas(list_aktivitas):
    data_string = []
    for a in list_aktivitas:
        data_string.append(a.ke_string())
    return tulis_file("aktivitas.txt", data_string)
