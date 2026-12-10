# konversi nilai huruf ke angka
def konversi_nilai(huruf):
    nilai_dict = {
        "A": 4.0,
        "A-": 3.7,
        "B+": 3.3,
        "B": 3.0,
        "B-": 2.7,
        "C+": 2.3,
        "C": 2.0,
        "D": 1.0,
        "E": 0.0
    }
    return nilai_dict.get(huruf, 0.0)

# hitung IP semester dari list mata kuliah
def hitung_ip_semester(list_matkul):
    if len(list_matkul) == 0:
        return 0.0
    
    total_mutu = 0
    total_sks = 0
    
    for matkul in list_matkul:
        sks = matkul[1]
        nilai_huruf = matkul[2]
        nilai_angka = konversi_nilai(nilai_huruf)
        
        total_mutu = total_mutu + (sks * nilai_angka)
        total_sks = total_sks + sks
    
    if total_sks == 0:
        return 0.0
    
    return total_mutu / total_sks

# simulasi IPK gabungan dengan semester baru
def simulasi_ipk(ipk_lama, sks_lama, list_matkul_baru):
    if len(list_matkul_baru) == 0:
        return ipk_lama
    
    ip_baru = hitung_ip_semester(list_matkul_baru)
    
    total_sks_baru = 0
    for matkul in list_matkul_baru:
        total_sks_baru = total_sks_baru + matkul[1]
    
    total_sks_gabung = sks_lama + total_sks_baru
    
    if total_sks_gabung == 0:
        return 0.0
    
    ipk_gabung = ((ipk_lama * sks_lama) + (ip_baru * total_sks_baru)) / total_sks_gabung
    
    return ipk_gabung
