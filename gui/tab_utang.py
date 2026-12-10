import tkinter as tk
from tkinter import ttk, messagebox
from fitur_keuangan.kelola_utang import *
import datetime

# buat frame untuk tab utang piutang
def buat_tab_utang(parent):
    frame = tk.Frame(parent, bg="#f0f0f0")
    
    judul = tk.Label(frame, text="Manajemen Utang & Piutang", font=("Arial", 16, "bold"), bg="#f0f0f0")
    judul.pack(pady=10)
    
    frame_form = tk.Frame(frame, bg="#f0f0f0")
    frame_form.pack(pady=10)
    
    tk.Label(frame_form, text="Jenis:", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    combo_jenis = ttk.Combobox(frame_form, values=["Utang", "Piutang"], state="readonly", width=18)
    combo_jenis.grid(row=0, column=1, padx=5, pady=5)
    combo_jenis.current(0)
    
    tk.Label(frame_form, text="Nama Orang:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    entry_nama = tk.Entry(frame_form, width=20)
    entry_nama.grid(row=1, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Nominal:", bg="#f0f0f0").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    entry_nominal = tk.Entry(frame_form, width=20)
    entry_nominal.grid(row=2, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Tanggal (DD-MM-YYYY):", bg="#f0f0f0").grid(row=3, column=0, sticky="w", padx=5, pady=5)
    entry_tanggal = tk.Entry(frame_form, width=20)
    entry_tanggal.grid(row=3, column=1, padx=5, pady=5)
    tanggal_hari_ini = datetime.datetime.now().strftime("%d-%m-%Y")
    entry_tanggal.insert(0, tanggal_hari_ini)
    
    def aksi_tambah():
        jenis = combo_jenis.get()
        nama = entry_nama.get().strip()
        nominal_str = entry_nominal.get().strip().replace(".", "")
        tanggal = entry_tanggal.get().strip()
        
        if not nama or not nominal_str or not tanggal:
            messagebox.showwarning("Input Kosong", "Semua field harus diisi")
            return
        
        try:
            nominal = float(nominal_str)
            if nominal <= 0:
                messagebox.showwarning("Nominal Tidak Valid", "Nominal harus lebih dari 0")
                return
        except:
            messagebox.showerror("Error", "Nominal harus berupa angka")
            return
        
        if tambah_utang_piutang(jenis, nama, nominal, tanggal):
            messagebox.showinfo("Sukses", f"{jenis} berhasil ditambahkan")
            entry_nama.delete(0, tk.END)
            entry_nominal.delete(0, tk.END)
            refresh_tabel()
        else:
            messagebox.showerror("Error", "Gagal menyimpan data")
    
    btn_tambah = tk.Button(frame_form, text="Tambah Data", command=aksi_tambah, bg="#4CAF50", fg="white")
    btn_tambah.grid(row=4, column=0, columnspan=2, pady=10)
    
    frame_tabel = tk.Frame(frame, bg="#f0f0f0")
    frame_tabel.pack(pady=10, fill="both", expand=True)
    
    scroll_y = tk.Scrollbar(frame_tabel, orient="vertical")
    scroll_x = tk.Scrollbar(frame_tabel, orient="horizontal")
    
    tabel = ttk.Treeview(frame_tabel, columns=("ID", "Jenis", "Nama", "Nominal", "Tanggal", "Status"), show="headings", yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
    scroll_y.config(command=tabel.yview)
    scroll_x.config(command=tabel.xview)
    
    tabel.heading("ID", text="ID")
    tabel.heading("Jenis", text="Jenis")
    tabel.heading("Nama", text="Nama Orang")
    tabel.heading("Nominal", text="Nominal")
    tabel.heading("Tanggal", text="Tanggal")
    tabel.heading("Status", text="Status")
    
    tabel.column("ID", width=80)
    tabel.column("Jenis", width=80)
    tabel.column("Nama", width=120)
    tabel.column("Nominal", width=100)
    tabel.column("Tanggal", width=100)
    tabel.column("Status", width=100)
    
    tabel.pack(side="left", fill="both", expand=True)
    scroll_y.pack(side="right", fill="y")
    scroll_x.pack(side="bottom", fill="x")
    
    def refresh_tabel():
        for item in tabel.get_children():
            tabel.delete(item)
        
        data = ambil_semua_utang_piutang()
        for up in data:
            tabel.insert("", "end", values=(up.id_up, up.jenis, up.nama_orang, f"Rp {up.nominal:,.0f}", up.tanggal, up.status))
    
    def aksi_lunas():
        pilihan = tabel.selection()
        if not pilihan:
            messagebox.showwarning("Tidak Ada Pilihan", "Pilih data yang ingin diubah statusnya")
            return
        
        item = tabel.item(pilihan[0])
        id_up = item["values"][0]
        
        if ubah_status_lunas(id_up):
            messagebox.showinfo("Sukses", "Status berhasil diubah menjadi Lunas")
            refresh_tabel()
            update_total()
        else:
            messagebox.showerror("Error", "Gagal mengubah status")
    
    def aksi_hapus():
        pilihan = tabel.selection()
        if not pilihan:
            messagebox.showwarning("Tidak Ada Pilihan", "Pilih data yang ingin dihapus")
            return
        
        item = tabel.item(pilihan[0])
        id_up = item["values"][0]
        
        konfirm = messagebox.askyesno("Konfirmasi", f"Hapus data {id_up}?")
        if konfirm:
            if hapus_utang_piutang(id_up):
                messagebox.showinfo("Sukses", "Data berhasil dihapus")
                refresh_tabel()
                update_total()
            else:
                messagebox.showerror("Error", "Gagal menghapus data")
    
    frame_btn = tk.Frame(frame, bg="#f0f0f0")
    frame_btn.pack(pady=5)
    
    btn_lunas = tk.Button(frame_btn, text="Tandai Lunas", command=aksi_lunas, bg="#2196F3", fg="white")
    btn_lunas.grid(row=0, column=0, padx=5)
    
    btn_hapus = tk.Button(frame_btn, text="Hapus Data Terpilih", command=aksi_hapus, bg="#f44336", fg="white")
    btn_hapus.grid(row=0, column=1, padx=5)
    
    label_total = tk.Label(frame, text="", font=("Arial", 12, "bold"), bg="#f0f0f0", fg="#f44336")
    label_total.pack(pady=10)
    
    def update_total():
        total_utang = hitung_total_utang_belum_lunas()
        total_piutang = hitung_total_piutang_belum_lunas()
        label_total.config(text=f"Total Utang Belum Lunas: Rp {total_utang:,.0f} | Total Piutang Belum Lunas: Rp {total_piutang:,.0f}")
    
    refresh_tabel()
    update_total()
    
    return frame
