import os

# pastikan folder data ada, kalau belum dibuat otomatis
def buat_folder_data():
    folder = "data"
    if not os.path.exists(folder):
        os.makedirs(folder)

# baca isi file txt dan return list baris
def baca_file(nama_file):
    buat_folder_data()
    path = os.path.join("data", nama_file)
    
    if not os.path.exists(path):
        return []
    
    try:
        with open(path, "r", encoding="utf-8") as file:
            return file.readlines()
    except:
        return []

# tulis list baris ke file txt
def tulis_file(nama_file, data_list):
    buat_folder_data()
    path = os.path.join("data", nama_file)
    
    try:
        with open(path, "w", encoding="utf-8") as file:
            for data in data_list:
                file.write(data + "\n")
        return True
    except:
        return False

# bersihkan karakter pipe dari input user supaya ga rusak saat disimpan
def bersihkan_input(teks):
    if "|" in teks:
        return teks.replace("|", "-")
    return teks
