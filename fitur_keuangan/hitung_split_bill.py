# hitung split bill mode bagi rata
def hitung_bagi_rata(total_tagihan, jumlah_orang):
    if jumlah_orang <= 0:
        return 0
    return total_tagihan / jumlah_orang

# hitung split bill mode bagi per orang custom
def hitung_bagi_custom(list_belanja, pajak_ongkir):
    if len(list_belanja) == 0:
        return []
    
    total_belanja = 0
    for item in list_belanja:
        total_belanja = total_belanja + item[1]
    
    pajak_per_orang = pajak_ongkir / len(list_belanja)
    
    hasil = []
    for item in list_belanja:
        nama = item[0]
        nominal = item[1]
        total_bayar = nominal + pajak_per_orang
        hasil.append((nama, nominal, pajak_per_orang, total_bayar))
    
    return hasil
