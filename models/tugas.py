# class untuk data tugas dan deadline
class Tugas:
    def __init__(self, id_tugas, judul, mata_kuliah, jenis, deadline, prioritas, status):
        self.id_tugas = id_tugas
        self.judul = judul
        self.mata_kuliah = mata_kuliah
        self.jenis = jenis
        self.deadline = deadline
        self.prioritas = prioritas
        self.status = status
    
    # format data jadi string untuk disimpan ke file txt
    def ke_string(self):
        return f"{self.id_tugas}|{self.judul}|{self.mata_kuliah}|{self.jenis}|{self.deadline}|{self.prioritas}|{self.status}"
    
    # buat objek tugas dari string yang dibaca dari file
    def dari_string(baris):
        data = baris.strip().split("|")
        if len(data) == 7:
            return Tugas(data[0], data[1], data[2], data[3], data[4], data[5], data[6])
        return None
