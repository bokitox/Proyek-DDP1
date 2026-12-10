import tkinter as tk
from tkinter import messagebox
from fitur_keuangan.hitung_daily_limit import *
from fitur_keuangan.kelola_transaksi import hitung_saldo

# buat frame untuk tab daily spending limit
def buat_tab_daily_limit(parent):
    frame = tk.Frame(parent, bg="#f0f0f0")
    
    judul = tk.Label(frame, text="Daily Spending Limit", font=("Arial", 16, "bold"), bg="#f0f0f0")
    judul.pack(pady=10)
    
    info = tk.Label(frame, text="Hitung batas pengeluaran harian berdasarkan saldo dan sisa hari dalam bulan", bg="#f0f0f0", font=("Arial", 10))
    info.pack(pady=5)
    
    frame_pilihan = tk.Frame(frame, bg="#f0f0f0")
    frame_pilihan.pack(pady=20)
    
    var_mode = tk.StringVar(value="auto")
    
    radio_auto = tk.Radiobutton(frame_pilihan, text="Gunakan Saldo Otomatis dari Transaksi", variable=var_mode, value="auto", bg="#f0f0f0")
    radio_auto.grid(row=0, column=0, sticky="w", pady=5)
    
    radio_manual = tk.Radiobutton(frame_pilihan, text="Masukkan Saldo Manual", variable=var_mode, value="manual", bg="#f0f0f0")
    radio_manual.grid(row=1, column=0, sticky="w", pady=5)
    
    frame_manual = tk.Frame(frame, bg="#f0f0f0")
    frame_manual.pack(pady=10)
    
    tk.Label(frame_manual, text="Saldo Manual:", bg="#f0f0f0").grid(row=0, column=0, padx=5)
    entry_saldo = tk.Entry(frame_manual, width=20)
    entry_saldo.grid(row=0, column=1, padx=5)
    
    label_hasil = tk.Label(frame, text="", font=("Arial", 14, "bold"), bg="#f0f0f0", fg="#4CAF50")
    label_hasil.pack(pady=20)
    
    label_info = tk.Label(frame, text="", font=("Arial", 10), bg="#f0f0f0", fg="#555")
    label_info.pack(pady=10)
    
    def aksi_hitung():
        mode = var_mode.get()
        
        if mode == "auto":
            saldo = hitung_saldo()
        else:
            saldo_str = entry_saldo.get().strip().replace(".", "")
            if not saldo_str:
                messagebox.showwarning("Input Kosong", "Masukkan saldo manual")
                return
            
            try:
                saldo = float(saldo_str)
            except:
                messagebox.showerror("Error", "Saldo harus berupa angka")
                return
        
        sisa_hari = hitung_sisa_hari()
        batas = hitung_batas_harian(saldo)
        
        if saldo <= 0:
            label_hasil.config(text="Saldo Anda sudah habis atau minus", fg="#f44336")
            label_info.config(text="")
        elif sisa_hari <= 0:
            label_hasil.config(text="Tidak ada sisa hari di bulan ini", fg="#FF9800")
            label_info.config(text="")
        else:
            label_hasil.config(text=f"Batas Pengeluaran Harian: Rp {batas:,.0f}", fg="#4CAF50")
            label_info.config(text=f"Saldo saat ini: Rp {saldo:,.0f} | Sisa hari: {sisa_hari} hari")
    
    btn_hitung = tk.Button(frame, text="Hitung Batas Harian", command=aksi_hitung, bg="#4CAF50", fg="white", font=("Arial", 12))
    btn_hitung.pack(pady=10)
    
    return frame
