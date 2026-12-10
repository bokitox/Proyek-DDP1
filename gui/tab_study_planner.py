import tkinter as tk
from tkinter import ttk, messagebox
from fitur_perkuliahan.kelola_study_planner import *
import datetime

# buat frame untuk tab study planner
def buat_tab_study_planner(parent):
    frame = tk.Frame(parent, bg="#f0f0f0")
    
    judul = tk.Label(frame, text="Study Planner", font=("Arial", 16, "bold"), bg="#f0f0f0")
    judul.pack(pady=10)
    
    frame_form = tk.Frame(frame, bg="#f0f0f0")
    frame_form.pack(pady=10)
    
    tk.Label(frame_form, text="Tanggal (DD-MM-YYYY):", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    entry_tanggal = tk.Entry(frame_form, width=20)
    entry_tanggal.grid(row=0, column=1, padx=5, pady=5)
    tanggal_hari_ini = datetime.datetime.now().strftime("%d-%m-%Y")
    entry_tanggal.insert(0, tanggal_hari_ini)
    
    tk.Label(frame_form, text="Mata Kuliah:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    entry_matkul = tk.Entry(frame_form, width=20)
    entry_matkul.grid(row=1, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Materi:", bg="#f0f0f0").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    entry_materi = tk.Entry(frame_form, width=20)
    entry_materi.grid(row=2, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Target Durasi:", bg="#f0f0f0").grid(row=3, column=0, sticky="w", padx=5, pady=5)
    entry_durasi = tk.Entry(frame_form, width=20)
    entry_durasi.grid(row=3, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Prioritas:", bg="#f0f0f0").grid(row=4, column=0, sticky="w", padx=5, pady=5)
    combo_prioritas = ttk.Combobox(frame_form, values=["Tinggi", "Sedang", "Rendah"], state="readonly", width=18)
    combo_prioritas.grid(row=4, column=1, padx=5, pady=5)
    combo_prioritas.current(1)
    
    def aksi_tambah():
        tanggal = entry_tanggal.get().strip()
        matkul = entry_matkul.get().strip()
        materi = entry_materi.get().strip()
        durasi = entry_durasi.get().strip()
        prioritas = combo_prioritas.get()
        
        if not tanggal or not matkul or not materi:
            messagebox.showwarning("Input Kosong", "Tanggal, mata kuliah, dan materi harus diisi")
            return
        
        if tambah_rencana_belajar(tanggal, matkul, materi, durasi, prioritas):
            messagebox.showinfo("Sukses", "Rencana belajar berhasil ditambahkan")
            entry_matkul.delete(0, tk.END)
            entry_materi.delete(0, tk.END)
            entry_durasi.delete(0, tk.END)
            refresh_tabel()
        else:
            messagebox.showerror("Error", "Gagal menyimpan rencana belajar")
    
    btn_tambah = tk.Button(frame_form, text="Tambah Rencana", command=aksi_tambah, bg="#4CAF50", fg="white")
    btn_tambah.grid(row=5, column=0, columnspan=2, pady=10)
    
    frame_filter = tk.Frame(frame, bg="#f0f0f0")
    frame_filter.pack(pady=10)
    
    tk.Label(frame_filter, text="Filter Status:", bg="#f0f0f0").grid(row=0, column=0, padx=5)
    combo_filter = ttk.Combobox(frame_filter, values=["Semua", "Belum Selesai", "Selesai"], state="readonly", width=18)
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
    
    tabel = ttk.Treeview(frame_tabel, columns=("ID", "Tanggal", "Mata Kuliah", "Materi", "Target Durasi", "Prioritas", "Status"), show="headings", yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
    scroll_y.config(command=tabel.yview)
    scroll_x.config(command=tabel.xview)
    
    tabel.heading("ID", text="ID")
    tabel.heading("Tanggal", text="Tanggal")
    tabel.heading("Mata Kuliah", text="Mata Kuliah")
    tabel.heading("Materi", text="Materi")
    tabel.heading("Target Durasi", text="Target Durasi")
    tabel.heading("Prioritas", text="Prioritas")
    tabel.heading("Status", text="Status")
    
    tabel.column("ID", width=80)
    tabel.column("Tanggal", width=100)
    tabel.column("Mata Kuliah", width=120)
    tabel.column("Materi", width=150)
    tabel.column("Target Durasi", width=100)
    tabel.column("Prioritas", width=80)
    tabel.column("Status", width=100)
    
    tabel.pack(side="left", fill="both", expand=True)
    scroll_y.pack(side="right", fill="y")
    scroll_x.pack(side="bottom", fill="x")
    
    def refresh_tabel():
        for item in tabel.get_children():
            tabel.delete(item)
        
        status_dipilih = combo_filter.get()
        data = filter_rencana_status(status_dipilih)
        
        for r in data:
            tabel.insert("", "end", values=(r.id_rencana, r.tanggal, r.mata_kuliah, r.materi, r.target_durasi, r.prioritas, r.status))
    
    def aksi_selesai():
        pilihan = tabel.selection()
        if not pilihan:
            messagebox.showwarning("Tidak Ada Pilihan", "Pilih rencana yang ingin ditandai selesai")
            return
        
        item = tabel.item(pilihan[0])
        id_rencana = item["values"][0]
        
        if ubah_status_rencana_selesai(id_rencana):
            messagebox.showinfo("Sukses", "Rencana berhasil ditandai selesai")
            refresh_tabel()
        else:
            messagebox.showerror("Error", "Gagal mengubah status")
    
    def aksi_hapus():
        pilihan = tabel.selection()
        if not pilihan:
            messagebox.showwarning("Tidak Ada Pilihan", "Pilih rencana yang ingin dihapus")
            return
        
        item = tabel.item(pilihan[0])
        id_rencana = item["values"][0]
        
        konfirm = messagebox.askyesno("Konfirmasi", f"Hapus rencana {id_rencana}?")
        if konfirm:
            if hapus_rencana_belajar(id_rencana):
                messagebox.showinfo("Sukses", "Rencana berhasil dihapus")
                refresh_tabel()
            else:
                messagebox.showerror("Error", "Gagal menghapus rencana")
    
    frame_btn = tk.Frame(frame, bg="#f0f0f0")
    frame_btn.pack(pady=5)
    
    btn_selesai = tk.Button(frame_btn, text="Tandai Selesai", command=aksi_selesai, bg="#2196F3", fg="white")
    btn_selesai.grid(row=0, column=0, padx=5)
    
    btn_hapus = tk.Button(frame_btn, text="Hapus Rencana Terpilih", command=aksi_hapus, bg="#f44336", fg="white")
    btn_hapus.grid(row=0, column=1, padx=5)
    
    refresh_tabel()
    
    return frame
