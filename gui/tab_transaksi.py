import tkinter as tk
from tkinter import ttk, messagebox
from fitur_keuangan.kelola_transaksi import *
import datetime

# buat frame untuk tab transaksi
def buat_tab_transaksi(parent):
    frame = tk.Frame(parent, bg="#f0f0f0")
    
    judul = tk.Label(frame, text="Pencatatan Pemasukan & Pengeluaran", font=("Arial", 16, "bold"), bg="#f0f0f0")
    judul.pack(pady=10)
    
    frame_form = tk.Frame(frame, bg="#f0f0f0")
    frame_form.pack(pady=10)
    
    tk.Label(frame_form, text="Tanggal (DD-MM-YYYY):", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    entry_tanggal = tk.Entry(frame_form, width=20)
    entry_tanggal.grid(row=0, column=1, padx=5, pady=5)
    tanggal_hari_ini = datetime.datetime.now().strftime("%d-%m-%Y")
    entry_tanggal.insert(0, tanggal_hari_ini)
    
    tk.Label(frame_form, text="Jenis:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    combo_jenis = ttk.Combobox(frame_form, values=["Pemasukan", "Pengeluaran"], state="readonly", width=18)
    combo_jenis.grid(row=1, column=1, padx=5, pady=5)
    combo_jenis.current(0)
    
    tk.Label(frame_form, text="Kategori:", bg="#f0f0f0").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    combo_kategori = ttk.Combobox(frame_form, values=["Uang Saku", "Beasiswa", "Makanan", "Transportasi", "Kebutuhan Kuliah", "Hiburan", "Lainnya"], state="readonly", width=18)
    combo_kategori.grid(row=2, column=1, padx=5, pady=5)
    combo_kategori.current(0)
    
    tk.Label(frame_form, text="Nominal:", bg="#f0f0f0").grid(row=3, column=0, sticky="w", padx=5, pady=5)
    entry_nominal = tk.Entry(frame_form, width=20)
    entry_nominal.grid(row=3, column=1, padx=5, pady=5)
    
    tk.Label(frame_form, text="Catatan:", bg="#f0f0f0").grid(row=4, column=0, sticky="w", padx=5, pady=5)
    entry_catatan = tk.Entry(frame_form, width=20)
    entry_catatan.grid(row=4, column=1, padx=5, pady=5)
    
    def aksi_tambah():
        tanggal = entry_tanggal.get().strip()
        jenis = combo_jenis.get()
        kategori = combo_kategori.get()
        nominal_str = entry_nominal.get().strip().replace(".", "")
        catatan = entry_catatan.get().strip()
        
        if not tanggal or not nominal_str:
            messagebox.showwarning("Input Kosong", "Tanggal dan Nominal harus diisi")
            return
        
        try:
            nominal = float(nominal_str)
            if nominal <= 0:
                messagebox.showwarning("Nominal Tidak Valid", "Nominal harus lebih dari 0")
                return
        except:
            messagebox.showerror("Error", "Nominal harus berupa angka")
            return
        
        if tambah_transaksi(tanggal, jenis, kategori, nominal, catatan):
            messagebox.showinfo("Sukses", "Transaksi berhasil ditambahkan")
            entry_nominal.delete(0, tk.END)
            entry_catatan.delete(0, tk.END)
            refresh_tabel()
        else:
            messagebox.showerror("Error", "Gagal menyimpan transaksi")
    
    btn_tambah = tk.Button(frame_form, text="Tambah Transaksi", command=aksi_tambah, bg="#4CAF50", fg="white")
    btn_tambah.grid(row=5, column=0, columnspan=2, pady=10)
    
    frame_filter = tk.Frame(frame, bg="#f0f0f0")
    frame_filter.pack(pady=10)
    
    tk.Label(frame_filter, text="Filter Kategori:", bg="#f0f0f0").grid(row=0, column=0, padx=5)
    combo_filter = ttk.Combobox(frame_filter, values=["Semua", "Uang Saku", "Beasiswa", "Makanan", "Transportasi", "Kebutuhan Kuliah", "Hiburan", "Lainnya"], state="readonly", width=18)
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
    
    tabel = ttk.Treeview(frame_tabel, columns=("ID", "Tanggal", "Jenis", "Kategori", "Nominal", "Catatan"), show="headings", yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
    scroll_y.config(command=tabel.yview)
    scroll_x.config(command=tabel.xview)
    
    tabel.heading("ID", text="ID")
    tabel.heading("Tanggal", text="Tanggal")
    tabel.heading("Jenis", text="Jenis")
    tabel.heading("Kategori", text="Kategori")
    tabel.heading("Nominal", text="Nominal")
    tabel.heading("Catatan", text="Catatan")
    
    tabel.column("ID", width=80)
    tabel.column("Tanggal", width=100)
    tabel.column("Jenis", width=100)
    tabel.column("Kategori", width=120)
    tabel.column("Nominal", width=100)
    tabel.column("Catatan", width=150)
    
    tabel.pack(side="left", fill="both", expand=True)
    scroll_y.pack(side="right", fill="y")
    scroll_x.pack(side="bottom", fill="x")
    
    def refresh_tabel():
        for item in tabel.get_children():
            tabel.delete(item)
        
        kategori_dipilih = combo_filter.get()
        if kategori_dipilih == "Semua":
            data = ambil_semua_transaksi()
        else:
            data = filter_transaksi_kategori(kategori_dipilih)
        
        for t in data:
            tabel.insert("", "end", values=(t.id_transaksi, t.tanggal, t.jenis, t.kategori, f"Rp {t.nominal:,.0f}", t.catatan))
    
    def aksi_hapus():
        pilihan = tabel.selection()
        if not pilihan:
            messagebox.showwarning("Tidak Ada Pilihan", "Pilih transaksi yang ingin dihapus")
            return
        
        item = tabel.item(pilihan[0])
        id_transaksi = item["values"][0]
        
        konfirm = messagebox.askyesno("Konfirmasi", f"Hapus transaksi {id_transaksi}?")
        if konfirm:
            if hapus_transaksi(id_transaksi):
                messagebox.showinfo("Sukses", "Transaksi berhasil dihapus")
                refresh_tabel()
            else:
                messagebox.showerror("Error", "Gagal menghapus transaksi")
    
    btn_hapus = tk.Button(frame, text="Hapus Transaksi Terpilih", command=aksi_hapus, bg="#f44336", fg="white")
    btn_hapus.pack(pady=5)
    
    label_saldo = tk.Label(frame, text="", font=("Arial", 12, "bold"), bg="#f0f0f0", fg="#4CAF50")
    label_saldo.pack(pady=10)
    
    def update_saldo():
        saldo = hitung_saldo()
        pemasukan = hitung_total_pemasukan()
        pengeluaran = hitung_total_pengeluaran()
        label_saldo.config(text=f"Total Pemasukan: Rp {pemasukan:,.0f} | Total Pengeluaran: Rp {pengeluaran:,.0f} | Saldo: Rp {saldo:,.0f}")
    
    def refresh_tabel_dan_saldo():
        refresh_tabel()
        update_saldo()
    
    refresh_tabel_dan_saldo()
    
    return frame
