import datetime

# hitung sisa hari dalam bulan ini
def hitung_sisa_hari():
    sekarang = datetime.datetime.now()
    tahun = sekarang.year
    bulan = sekarang.month
    
    if bulan == 12:
        bulan_depan = datetime.datetime(tahun + 1, 1, 1)
    else:
        bulan_depan = datetime.datetime(tahun, bulan + 1, 1)
    
    hari_terakhir = bulan_depan - datetime.timedelta(days=1)
    sisa = hari_terakhir.day - sekarang.day + 1
    
    return sisa

# hitung batas pengeluaran harian
def hitung_batas_harian(saldo):
    sisa_hari = hitung_sisa_hari()
    
    if sisa_hari <= 0:
        return 0
    
    if saldo <= 0:
        return 0
    
    return saldo / sisa_hari
