import tkinter as tk
from tkinter import ttk, messagebox
from fitur_perkuliahan.kelola_activity import *
import datetime

# buat frame untuk tab activity planner
def buat_tab_activity(parent):
    frame = tk.Frame(parent, bg="#f0f0f0")
    
    judul = tk.Label(frame, text="Activity Planner", font=("Arial", 16, "bold"), bg="#f0f0f0")
    judul.pack(pady=10)
    
    frame_form = tk.Frame(frame, bg="#f0f0f0")
    frame_form.pack(pady=10)
    
    tk.Label(frame_form, text="Kategori:", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    combo_kategori = ttk.Combobox(frame_form, values=["Organisasi", "Kepanitiaan", "Pribadi", "Olahraga", "Lainnya"], state="readonly", width=18)
    combo_kategori.grid(row=0, column=1, padx=5, pady=5)
    combo_kategori.current(0)
    
    tk.Label(frame_form, text="Nama Kegiatan:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    entry_nama = tk.Entry(frame_form, width=20)
    entry_nama.grid(row=1, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Tanggal (DD-MM-YYYY):", bg="#f0f0f0").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    entry_tanggal = tk.Entry(frame_form, width=20)
    entry_tanggal.grid(row=2, column=1, padx=5, pady=5)
    tanggal_hari_ini = datetime.datetime.now().strftime("%d-%m-%Y")
    entry_tanggal.insert(0, tanggal_hari_ini)
    
    tk.Label(frame_form, text="Waktu:", bg="#f0f0f0").grid(row=3, column=0, sticky="w", padx=5, pady=5)
    entry_waktu = tk.Entry(frame_form, width=20)
    entry_waktu.grid(row=3, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Lokasi:", bg="#f0f0f0").grid(row=4, column=0, sticky="w", padx=5, pady=5)
    entry_lokasi = tk.Entry(frame_form, width=20)
    entry_lokasi.grid(row=4, column=1, padx=5, pady=5)
    
    def aksi_tambah():
        kategori = combo_kategori.get()
        nama = entry_nama.get().strip()
        tanggal = entry_tanggal.get().strip()
        waktu = entry_waktu.get().strip()
        lokasi = entry_lokasi.get().strip()
        
        if not nama or not tanggal:
            messagebox.showwarning("Input Kosong", "Nama kegiatan dan tanggal harus diisi")
            return
        
        if tambah_aktivitas(kategori, nama, tanggal, waktu, lokasi):
            messagebox.showinfo("Sukses", "Aktivitas berhasil ditambahkan")
            entry_nama.delete(0, tk.END)
            entry_waktu.delete(0, tk.END)
            entry_lokasi.delete(0, tk.END)
            refresh_tabel()
        else:
            messagebox.showerror("Error", "Gagal menyimpan aktivitas")
    
    btn_tambah = tk.Button(frame_form, text="Tambah Aktivitas", command=aksi_tambah, bg="#4CAF50", fg="white")
    btn_tambah.grid(row=5, column=0, columnspan=2, pady=10)
    
    frame_filter = tk.Frame(frame, bg="#f0f0f0")
    frame_filter.pack(pady=10)
    
    tk.Label(frame_filter, text="Filter:", bg="#f0f0f0").grid(row=0, column=0, padx=5)
    
    var_filter_jenis = tk.StringVar(value="kategori")
    radio_kategori = tk.Radiobutton(frame_filter, text="Kategori", variable=var_filter_jenis, value="kategori", bg="#f0f0f0")
    radio_kategori.grid(row=0, column=1, padx=5)
    
    radio_status = tk.Radiobutton(frame_filter, text="Status", variable=var_filter_jenis, value="status", bg="#f0f0f0")
    radio_status.grid(row=0, column=2, padx=5)
    
    combo_filter = ttk.Combobox(frame_filter, values=["Semua"], state="readonly", width=18)
    combo_filter.grid(row=0, column=3, padx=5)
    combo_filter.current(0)
    
    def update_combo_filter():
        jenis = var_filter_jenis.get()
        if jenis == "kategori":
            combo_filter.config(values=["Semua", "Organisasi", "Kepanitiaan", "Pribadi", "Olahraga", "Lainnya"])
        else:
            combo_filter.config(values=["Semua", "Belum Selesai", "Selesai"])
        combo_filter.current(0)
        refresh_tabel()
    
    radio_kategori.config(command=update_combo_filter)
    radio_status.config(command=update_combo_filter)
    
    def aksi_filter():
        refresh_tabel()
    
    btn_filter = tk.Button(frame_filter, text="Filter", command=aksi_filter, bg="#2196F3", fg="white")
    btn_filter.grid(row=0, column=4, padx=5)
    
    frame_tabel = tk.Frame(frame, bg="#f0f0f0")
    frame_tabel.pack(pady=10, fill="both", expand=True)
    
    scroll_y = tk.Scrollbar(frame_tabel, orient="vertical")
    scroll_x = tk.Scrollbar(frame_tabel, orient="horizontal")
    
    tabel = ttk.Treeview(frame_tabel, columns=("ID", "Kategori", "Nama Kegiatan", "Tanggal", "Waktu", "Lokasi", "Status"), show="headings", yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
    scroll_y.config(command=tabel.yview)
    scroll_x.config(command=tabel.xview)
    
    tabel.heading("ID", text="ID")
    tabel.heading("Kategori", text="Kategori")
    tabel.heading("Nama Kegiatan", text="Nama Kegiatan")
    tabel.heading("Tanggal", text="Tanggal")
    tabel.heading("Waktu", text="Waktu")
    tabel.heading("Lokasi", text="Lokasi")
    tabel.heading("Status", text="Status")
    
    tabel.column("ID", width=80)
    tabel.column("Kategori", width=100)
    tabel.column("Nama Kegiatan", width=150)
    tabel.column("Tanggal", width=100)
    tabel.column("Waktu", width=80)
    tabel.column("Lokasi", width=100)
    tabel.column("Status", width=100)
    
    tabel.pack(side="left", fill="both", expand=True)
    scroll_y.pack(side="right", fill="y")
    scroll_x.pack(side="bottom", fill="x")
    
    def refresh_tabel():
        for item in tabel.get_children():
            tabel.delete(item)
        
        jenis = var_filter_jenis.get()
        filter_value = combo_filter.get()
        
        if jenis == "kategori":
            data = filter_aktivitas_kategori(filter_value)
        else:
            data = filter_aktivitas_status(filter_value)
        
        for a in data:
            tabel.insert("", "end", values=(a.id_aktivitas, a.kategori, a.nama_kegiatan, a.tanggal, a.waktu, a.lokasi, a.status))
    
    def aksi_selesai():
        pilihan = tabel.selection()
        if not pilihan:
            messagebox.showwarning("Tidak Ada Pilihan", "Pilih aktivitas yang ingin ditandai selesai")
            return
        
        item = tabel.item(pilihan[0])
        id_aktivitas = item["values"][0]
        
        if ubah_status_aktivitas_selesai(id_aktivitas):
            messagebox.showinfo("Sukses", "Aktivitas berhasil ditandai selesai")
            refresh_tabel()
        else:
            messagebox.showerror("Error", "Gagal mengubah status")
    
    def aksi_hapus():
        pilihan = tabel.selection()
        if not pilihan:
            messagebox.showwarning("Tidak Ada Pilihan", "Pilih aktivitas yang ingin dihapus")
            return
        
        item = tabel.item(pilihan[0])
        id_aktivitas = item["values"][0]
        
        konfirm = messagebox.askyesno("Konfirmasi", f"Hapus aktivitas {id_aktivitas}?")
        if konfirm:
            if hapus_aktivitas(id_aktivitas):
                messagebox.showinfo("Sukses", "Aktivitas berhasil dihapus")
                refresh_tabel()
            else:
                messagebox.showerror("Error", "Gagal menghapus aktivitas")
    
    frame_btn = tk.Frame(frame, bg="#f0f0f0")
    frame_btn.pack(pady=5)
    
    btn_selesai = tk.Button(frame_btn, text="Tandai Selesai", command=aksi_selesai, bg="#2196F3", fg="white")
    btn_selesai.grid(row=0, column=0, padx=5)
    
    btn_hapus = tk.Button(frame_btn, text="Hapus Aktivitas Terpilih", command=aksi_hapus, bg="#f44336", fg="white")
    btn_hapus.grid(row=0, column=1, padx=5)
    
    refresh_tabel()
    
    return frame
