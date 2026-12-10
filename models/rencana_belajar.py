# class untuk data rencana belajar
class RencanaBelajar:
    def __init__(self, id_rencana, tanggal, mata_kuliah, materi, target_durasi, prioritas, status):
        self.id_rencana = id_rencana
        self.tanggal = tanggal
        self.mata_kuliah = mata_kuliah
        self.materi = materi
        self.target_durasi = target_durasi
        self.prioritas = prioritas
        self.status = status
    
    # format data jadi string untuk disimpan ke file txt
    def ke_string(self):
        return f"{self.id_rencana}|{self.tanggal}|{self.mata_kuliah}|{self.materi}|{self.target_durasi}|{self.prioritas}|{self.status}"
    
    # buat objek rencana belajar dari string yang dibaca dari file
    def dari_string(baris):
        data = baris.strip().split("|")
        if len(data) == 7:
            return RencanaBelajar(data[0], data[1], data[2], data[3], data[4], data[5], data[6])
        return None
