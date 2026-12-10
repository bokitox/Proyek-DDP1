# class untuk data jadwal kuliah
class Jadwal:
    def __init__(self, id_jadwal, hari, jam_mulai, jam_selesai, mata_kuliah, dosen, ruangan, kelas):
        self.id_jadwal = id_jadwal
        self.hari = hari
        self.jam_mulai = jam_mulai
        self.jam_selesai = jam_selesai
        self.mata_kuliah = mata_kuliah
        self.dosen = dosen
        self.ruangan = ruangan
        self.kelas = kelas
    
    # format data jadi string untuk disimpan ke file txt
    def ke_string(self):
        return f"{self.id_jadwal}|{self.hari}|{self.jam_mulai}|{self.jam_selesai}|{self.mata_kuliah}|{self.dosen}|{self.ruangan}|{self.kelas}"
    
    # buat objek jadwal dari string yang dibaca dari file
    def dari_string(baris):
        data = baris.strip().split("|")
        if len(data) == 8:
            return Jadwal(data[0], data[1], data[2], data[3], data[4], data[5], data[6], data[7])
        return None
