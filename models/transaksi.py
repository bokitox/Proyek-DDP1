# class untuk data transaksi keuangan
class Transaksi:
    def __init__(self, id_transaksi, tanggal, jenis, kategori, nominal, catatan):
        self.id_transaksi = id_transaksi
        self.tanggal = tanggal
        self.jenis = jenis
        self.kategori = kategori
        self.nominal = nominal
        self.catatan = catatan
    
    # format data jadi string untuk disimpan ke file txt
    def ke_string(self):
        return f"{self.id_transaksi}|{self.tanggal}|{self.jenis}|{self.kategori}|{self.nominal}|{self.catatan}"
    
    # buat objek transaksi dari string yang dibaca dari file
    def dari_string(baris):
        data = baris.strip().split("|")
        if len(data) == 6:
            return Transaksi(data[0], data[1], data[2], data[3], float(data[4]), data[5])
        return None
