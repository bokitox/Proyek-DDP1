import tkinter as tk
from tkinter import ttk, messagebox
from fitur_perkuliahan.kelola_tugas import *
import datetime

# buat frame untuk tab tugas dan deadline
def buat_tab_tugas(parent):
    frame = tk.Frame(parent, bg="#f0f0f0")
    
    judul = tk.Label(frame, text="Task & Deadline Tracker", font=("Arial", 16, "bold"), bg="#f0f0f0")
    judul.pack(pady=10)
    
    frame_form = tk.Frame(frame, bg="#f0f0f0")
    frame_form.pack(pady=10)
    
    tk.Label(frame_form, text="Judul Tugas:", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    entry_judul = tk.Entry(frame_form, width=20)
    entry_judul.grid(row=0, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Mata Kuliah:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    entry_matkul = tk.Entry(frame_form, width=20)
    entry_matkul.grid(row=1, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Jenis:", bg="#f0f0f0").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    combo_jenis = ttk.Combobox(frame_form, values=["Tugas", "Proyek Kelompok", "Kuis", "Ujian", "Lainnya"], state="readonly", width=18)
    combo_jenis.grid(row=2, column=1, padx=5, pady=5)
    combo_jenis.current(0)
    
    tk.Label(frame_form, text="Deadline (DD-MM-YYYY):", bg="#f0f0f0").grid(row=3, column=0, sticky="w", padx=5, pady=5)
    entry_deadline = tk.Entry(frame_form, width=20)
    entry_deadline.grid(row=3, column=1, padx=5, pady=5)
    tanggal_hari_ini = datetime.datetime.now().strftime("%d-%m-%Y")
    entry_deadline.insert(0, tanggal_hari_ini)
    
    tk.Label(frame_form, text="Prioritas:", bg="#f0f0f0").grid(row=4, column=0, sticky="w", padx=5, pady=5)
    combo_prioritas = ttk.Combobox(frame_form, values=["Tinggi", "Sedang", "Rendah"], state="readonly", width=18)
    combo_prioritas.grid(row=4, column=1, padx=5, pady=5)
    combo_prioritas.current(1)
    
    def aksi_tambah():
        judul = entry_judul.get().strip()
        matkul = entry_matkul.get().strip()
        jenis = combo_jenis.get()
        deadline = entry_deadline.get().strip()
        prioritas = combo_prioritas.get()
        
        if not judul or not matkul or not deadline:
            messagebox.showwarning("Input Kosong", "Judul, mata kuliah, dan deadline harus diisi")
            return
        
        if tambah_tugas(judul, matkul, jenis, deadline, prioritas):
            messagebox.showinfo("Sukses", "Tugas berhasil ditambahkan")
            entry_judul.delete(0, tk.END)
            entry_matkul.delete(0, tk.END)
            refresh_tabel()
        else:
            messagebox.showerror("Error", "Gagal menyimpan tugas")
    
    btn_tambah = tk.Button(frame_form, text="Tambah Tugas", command=aksi_tambah, bg="#4CAF50", fg="white")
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
    
    var_urut = tk.IntVar(value=0)
    check_urut = tk.Checkbutton(frame_filter, text="Urutkan berdasarkan Prioritas", variable=var_urut, bg="#f0f0f0", command=aksi_filter)
    check_urut.grid(row=0, column=3, padx=10)
    
    frame_tabel = tk.Frame(frame, bg="#f0f0f0")
    frame_tabel.pack(pady=10, fill="both", expand=True)
    
    scroll_y = tk.Scrollbar(frame_tabel, orient="vertical")
    scroll_x = tk.Scrollbar(frame_tabel, orient="horizontal")
    
    tabel = ttk.Treeview(frame_tabel, columns=("ID", "Judul", "Mata Kuliah", "Jenis", "Deadline", "Prioritas", "Status"), show="headings", yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
    scroll_y.config(command=tabel.yview)
    scroll_x.config(command=tabel.xview)
    
    tabel.heading("ID", text="ID")
    tabel.heading("Judul", text="Judul")
    tabel.heading("Mata Kuliah", text="Mata Kuliah")
    tabel.heading("Jenis", text="Jenis")
    tabel.heading("Deadline", text="Deadline")
    tabel.heading("Prioritas", text="Prioritas")
    tabel.heading("Status", text="Status")
    
    tabel.column("ID", width=80)
    tabel.column("Judul", width=150)
    tabel.column("Mata Kuliah", width=120)
    tabel.column("Jenis", width=100)
    tabel.column("Deadline", width=100)
    tabel.column("Prioritas", width=80)
    tabel.column("Status", width=100)
    
    tabel.pack(side="left", fill="both", expand=True)
    scroll_y.pack(side="right", fill="y")
    scroll_x.pack(side="bottom", fill="x")
    
    def refresh_tabel():
        for item in tabel.get_children():
            tabel.delete(item)
        
        status_dipilih = combo_filter.get()
        
        if var_urut.get() == 1:
            data = urutkan_tugas_prioritas()
            if status_dipilih != "Semua":
                data_filtered = []
                for t in data:
                    if t.status == status_dipilih:
                        data_filtered.append(t)
                data = data_filtered
        else:
            data = filter_tugas_status(status_dipilih)
        
        for t in data:
            tabel.insert("", "end", values=(t.id_tugas, t.judul, t.mata_kuliah, t.jenis, t.deadline, t.prioritas, t.status))
    
    def aksi_selesai():
        pilihan = tabel.selection()
        if not pilihan:
            messagebox.showwarning("Tidak Ada Pilihan", "Pilih tugas yang ingin ditandai selesai")
            return
        
        item = tabel.item(pilihan[0])
        id_tugas = item["values"][0]
        
        if ubah_status_selesai(id_tugas):
            messagebox.showinfo("Sukses", "Tugas berhasil ditandai selesai")
            refresh_tabel()
        else:
            messagebox.showerror("Error", "Gagal mengubah status")
    
    def aksi_hapus():
        pilihan = tabel.selection()
        if not pilihan:
            messagebox.showwarning("Tidak Ada Pilihan", "Pilih tugas yang ingin dihapus")
            return
        
        item = tabel.item(pilihan[0])
        id_tugas = item["values"][0]
        
        konfirm = messagebox.askyesno("Konfirmasi", f"Hapus tugas {id_tugas}?")
        if konfirm:
            if hapus_tugas(id_tugas):
                messagebox.showinfo("Sukses", "Tugas berhasil dihapus")
                refresh_tabel()
            else:
                messagebox.showerror("Error", "Gagal menghapus tugas")
    
    frame_btn = tk.Frame(frame, bg="#f0f0f0")
    frame_btn.pack(pady=5)
    
    btn_selesai = tk.Button(frame_btn, text="Tandai Selesai", command=aksi_selesai, bg="#2196F3", fg="white")
    btn_selesai.grid(row=0, column=0, padx=5)
    
    btn_hapus = tk.Button(frame_btn, text="Hapus Tugas Terpilih", command=aksi_hapus, bg="#f44336", fg="white")
    btn_hapus.grid(row=0, column=1, padx=5)
    
    refresh_tabel()
    
    return frame
