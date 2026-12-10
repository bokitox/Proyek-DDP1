# class untuk data aktivitas di luar perkuliahan
class Aktivitas:
    def __init__(self, id_aktivitas, kategori, nama_kegiatan, tanggal, waktu, lokasi, status):
        self.id_aktivitas = id_aktivitas
        self.kategori = kategori
        self.nama_kegiatan = nama_kegiatan
        self.tanggal = tanggal
        self.waktu = waktu
        self.lokasi = lokasi
        self.status = status
    
    # format data jadi string untuk disimpan ke file txt
    def ke_string(self):
        return f"{self.id_aktivitas}|{self.kategori}|{self.nama_kegiatan}|{self.tanggal}|{self.waktu}|{self.lokasi}|{self.status}"
    
    # buat objek aktivitas dari string yang dibaca dari file
    def dari_string(baris):
        data = baris.strip().split("|")
        if len(data) == 7:
            return Aktivitas(data[0], data[1], data[2], data[3], data[4], data[5], data[6])
        return None
