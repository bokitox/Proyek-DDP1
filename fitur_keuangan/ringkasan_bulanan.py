from fitur_keuangan.kelola_transaksi import filter_transaksi_bulan

# hitung total pemasukan untuk bulan tertentu
def hitung_pemasukan_bulan(bulan_tahun):
    transaksi_bulan = filter_transaksi_bulan(bulan_tahun)
    total = 0
    for t in transaksi_bulan:
        if t.jenis == "Pemasukan":
            total = total + t.nominal
    return total

# hitung total pengeluaran untuk bulan tertentu
def hitung_pengeluaran_bulan(bulan_tahun):
    transaksi_bulan = filter_transaksi_bulan(bulan_tahun)
    total = 0
    for t in transaksi_bulan:
        if t.jenis == "Pengeluaran":
            total = total + t.nominal
    return total

# hitung saldo bulan tertentu
def hitung_saldo_bulan(bulan_tahun):
    pemasukan = hitung_pemasukan_bulan(bulan_tahun)
    pengeluaran = hitung_pengeluaran_bulan(bulan_tahun)
    return pemasukan - pengeluaran

# cari kategori pengeluaran terbesar di bulan tertentu
def kategori_terbesar_bulan(bulan_tahun):
    transaksi_bulan = filter_transaksi_bulan(bulan_tahun)
    
    kategori_dict = {}
    for t in transaksi_bulan:
        if t.jenis == "Pengeluaran":
            if t.kategori in kategori_dict:
                kategori_dict[t.kategori] = kategori_dict[t.kategori] + t.nominal
            else:
                kategori_dict[t.kategori] = t.nominal
    
    if len(kategori_dict) == 0:
        return "Tidak ada", 0
    
    maks_kategori = ""
    maks_nominal = 0
    for kat, nom in kategori_dict.items():
        if nom > maks_nominal:
            maks_nominal = nom
            maks_kategori = kat
    
    return maks_kategori, maks_nominal

# hitung pengeluaran per kategori untuk bulan tertentu
def pengeluaran_per_kategori_bulan(bulan_tahun):
    transaksi_bulan = filter_transaksi_bulan(bulan_tahun)
    
    kategori_dict = {}
    for t in transaksi_bulan:
        if t.jenis == "Pengeluaran":
            if t.kategori in kategori_dict:
                kategori_dict[t.kategori] = kategori_dict[t.kategori] + t.nominal
            else:
                kategori_dict[t.kategori] = t.nominal
    
    return kategori_dict

# bandingkan kondisi keuangan antara dua bulan
def bandingkan_dua_bulan(bulan1, bulan2):
    pemasukan1 = hitung_pemasukan_bulan(bulan1)
    pengeluaran1 = hitung_pengeluaran_bulan(bulan1)
    saldo1 = pemasukan1 - pengeluaran1
    
    pemasukan2 = hitung_pemasukan_bulan(bulan2)
    pengeluaran2 = hitung_pengeluaran_bulan(bulan2)
    saldo2 = pemasukan2 - pengeluaran2
    
    return {
        "bulan1": bulan1,
        "pemasukan1": pemasukan1,
        "pengeluaran1": pengeluaran1,
        "saldo1": saldo1,
        "bulan2": bulan2,
        "pemasukan2": pemasukan2,
        "pengeluaran2": pengeluaran2,
        "saldo2": saldo2
    }
