import tkinter as tk
from tkinter import ttk, messagebox
from fitur_perkuliahan.kelola_jadwal import *

# buat frame untuk tab jadwal kuliah
def buat_tab_jadwal(parent):
    frame = tk.Frame(parent, bg="#f0f0f0")
    
    judul = tk.Label(frame, text="Jadwal Kuliah", font=("Arial", 16, "bold"), bg="#f0f0f0")
    judul.pack(pady=10)
    
    frame_form = tk.Frame(frame, bg="#f0f0f0")
    frame_form.pack(pady=10)
    
    tk.Label(frame_form, text="Hari:", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    combo_hari = ttk.Combobox(frame_form, values=["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu"], state="readonly", width=18)
    combo_hari.grid(row=0, column=1, padx=5, pady=5)
    combo_hari.current(0)
    
    tk.Label(frame_form, text="Jam Mulai:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    entry_mulai = tk.Entry(frame_form, width=20)
    entry_mulai.grid(row=1, column=1, padx=5, pady=5)
    entry_mulai.insert(0, "08:00")
    
    tk.Label(frame_form, text="Jam Selesai:", bg="#f0f0f0").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    entry_selesai = tk.Entry(frame_form, width=20)
    entry_selesai.grid(row=2, column=1, padx=5, pady=5)
    entry_selesai.insert(0, "10:00")
    
    tk.Label(frame_form, text="Mata Kuliah:", bg="#f0f0f0").grid(row=3, column=0, sticky="w", padx=5, pady=5)
    entry_matkul = tk.Entry(frame_form, width=20)
    entry_matkul.grid(row=3, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Dosen:", bg="#f0f0f0").grid(row=4, column=0, sticky="w", padx=5, pady=5)
    entry_dosen = tk.Entry(frame_form, width=20)
    entry_dosen.grid(row=4, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Ruangan:", bg="#f0f0f0").grid(row=5, column=0, sticky="w", padx=5, pady=5)
    entry_ruangan = tk.Entry(frame_form, width=20)
    entry_ruangan.grid(row=5, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Kelas:", bg="#f0f0f0").grid(row=6, column=0, sticky="w", padx=5, pady=5)
    entry_kelas = tk.Entry(frame_form, width=20)
    entry_kelas.grid(row=6, column=1, padx=5, pady=5)
    
    def aksi_tambah():
        hari = combo_hari.get()
        jam_mulai = entry_mulai.get().strip()
        jam_selesai = entry_selesai.get().strip()
        matkul = entry_matkul.get().strip()
        dosen = entry_dosen.get().strip()
        ruangan = entry_ruangan.get().strip()
        kelas = entry_kelas.get().strip()
        
        if not jam_mulai or not jam_selesai or not matkul:
            messagebox.showwarning("Input Kosong", "Jam dan mata kuliah harus diisi")
            return
        
        if tambah_jadwal(hari, jam_mulai, jam_selesai, matkul, dosen, ruangan, kelas):
            messagebox.showinfo("Sukses", "Jadwal berhasil ditambahkan")
            entry_matkul.delete(0, tk.END)
            entry_dosen.delete(0, tk.END)
            entry_ruangan.delete(0, tk.END)
            entry_kelas.delete(0, tk.END)
            refresh_tabel()
        else:
            messagebox.showerror("Error", "Gagal menyimpan jadwal")
    
    btn_tambah = tk.Button(frame_form, text="Tambah Jadwal", command=aksi_tambah, bg="#4CAF50", fg="white")
    btn_tambah.grid(row=7, column=0, columnspan=2, pady=10)
    
    frame_filter = tk.Frame(frame, bg="#f0f0f0")
    frame_filter.pack(pady=10)
    
    tk.Label(frame_filter, text="Filter Hari:", bg="#f0f0f0").grid(row=0, column=0, padx=5)
    combo_filter = ttk.Combobox(frame_filter, values=["Semua", "Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu"], state="readonly", width=18)
    combo_filter.grid(row=0, column=1, padx=5)
    combo_filter.current(0)
    
    def aksi_filter():
        refresh_tabel()
    
    btn_filter = tk.Button(frame_filter, text="Filter", command=aksi_filter, bg="#2196F3", fg="white")
    btn_filter.grid(row=0, column=2, padx=5)
    
    frame_tabel = tk.Frame(frame, bg="#f0f0f0")
    frame_tabel.pack(pady=10, fill="both", expand=True)
    
    scroll_y = tk.Scrollbar(frame_tabel, orient="vertical")
    scroll_x = tk.Scrollbar(frame_tabel, orient="horizontal")
    
    tabel = ttk.Treeview(frame_tabel, columns=("ID", "Hari", "Jam", "Mata Kuliah", "Dosen", "Ruangan", "Kelas"), show="headings", yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
    scroll_y.config(command=tabel.yview)
    scroll_x.config(command=tabel.xview)
    
    tabel.heading("ID", text="ID")
    tabel.heading("Hari", text="Hari")
    tabel.heading("Jam", text="Jam")
    tabel.heading("Mata Kuliah", text="Mata Kuliah")
    tabel.heading("Dosen", text="Dosen")
    tabel.heading("Ruangan", text="Ruangan")
    tabel.heading("Kelas", text="Kelas")
    
    tabel.column("ID", width=80)
    tabel.column("Hari", width=80)
    tabel.column("Jam", width=100)
    tabel.column("Mata Kuliah", width=150)
    tabel.column("Dosen", width=120)
    tabel.column("Ruangan", width=80)
    tabel.column("Kelas", width=80)
    
    tabel.pack(side="left", fill="both", expand=True)
    scroll_y.pack(side="right", fill="y")
    scroll_x.pack(side="bottom", fill="x")
    
    def refresh_tabel():
        for item in tabel.get_children():
            tabel.delete(item)
        
        hari_dipilih = combo_filter.get()
        if hari_dipilih == "Semua":
            data = ambil_semua_jadwal()
        else:
            data = filter_jadwal_hari(hari_dipilih)
        
        for j in data:
            jam = f"{j.jam_mulai} - {j.jam_selesai}"
            tabel.insert("", "end", values=(j.id_jadwal, j.hari, jam, j.mata_kuliah, j.dosen, j.ruangan, j.kelas))
    
    def aksi_hapus():
        pilihan = tabel.selection()
        if not pilihan:
            messagebox.showwarning("Tidak Ada Pilihan", "Pilih jadwal yang ingin dihapus")
            return
        
        item = tabel.item(pilihan[0])
        id_jadwal = item["values"][0]
        
        konfirm = messagebox.askyesno("Konfirmasi", f"Hapus jadwal {id_jadwal}?")
        if konfirm:
            if hapus_jadwal(id_jadwal):
                messagebox.showinfo("Sukses", "Jadwal berhasil dihapus")
                refresh_tabel()
            else:
                messagebox.showerror("Error", "Gagal menghapus jadwal")
    
    btn_hapus = tk.Button(frame, text="Hapus Jadwal Terpilih", command=aksi_hapus, bg="#f44336", fg="white")
    btn_hapus.pack(pady=5)
    
    refresh_tabel()
    
    return frame
