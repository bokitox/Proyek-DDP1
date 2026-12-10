# class untuk data utang dan piutang
class UtangPiutang:
    def __init__(self, id_up, jenis, nama_orang, nominal, tanggal, status):
        self.id_up = id_up
        self.jenis = jenis
        self.nama_orang = nama_orang
        self.nominal = nominal
        self.tanggal = tanggal
        self.status = status
    
    # format data jadi string untuk disimpan ke file txt
    def ke_string(self):
        return f"{self.id_up}|{self.jenis}|{self.nama_orang}|{self.nominal}|{self.tanggal}|{self.status}"
    
    # buat objek utang piutang dari string yang dibaca dari file
    def dari_string(baris):
        data = baris.strip().split("|")
        if len(data) == 6:
            return UtangPiutang(data[0], data[1], data[2], float(data[3]), data[4], data[5])
        return None
