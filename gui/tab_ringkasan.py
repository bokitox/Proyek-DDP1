import tkinter as tk
from tkinter import ttk, messagebox
from fitur_keuangan.ringkasan_bulanan import *

# buat frame untuk tab ringkasan bulanan
def buat_tab_ringkasan(parent):
    frame = tk.Frame(parent, bg="#f0f0f0")
    
    judul = tk.Label(frame, text="Ringkasan Keuangan Bulanan", font=("Arial", 16, "bold"), bg="#f0f0f0")
    judul.pack(pady=10)
    
    frame_input = tk.Frame(frame, bg="#f0f0f0")
    frame_input.pack(pady=10)
    
    tk.Label(frame_input, text="Bulan-Tahun (MM-YYYY):", bg="#f0f0f0").grid(row=0, column=0, padx=5, pady=5)
    entry_bulan = tk.Entry(frame_input, width=15)
    entry_bulan.grid(row=0, column=1, padx=5, pady=5)
    entry_bulan.insert(0, "12-2026")
    
    frame_ringkasan = tk.Frame(frame, bg="white", relief="solid", borderwidth=1)
    frame_ringkasan.pack(pady=20, padx=20, fill="both", expand=True)
    
    label_pemasukan = tk.Label(frame_ringkasan, text="", font=("Arial", 12), bg="white", anchor="w")
    label_pemasukan.pack(pady=5, padx=10, anchor="w")
    
    label_pengeluaran = tk.Label(frame_ringkasan, text="", font=("Arial", 12), bg="white", anchor="w")
    label_pengeluaran.pack(pady=5, padx=10, anchor="w")
    
    label_saldo = tk.Label(frame_ringkasan, text="", font=("Arial", 12, "bold"), bg="white", anchor="w")
    label_saldo.pack(pady=5, padx=10, anchor="w")
    
    label_kategori = tk.Label(frame_ringkasan, text="", font=("Arial", 12), bg="white", anchor="w")
    label_kategori.pack(pady=5, padx=10, anchor="w")
    
    canvas_frame = tk.Frame(frame_ringkasan, bg="white")
    canvas_frame.pack(pady=10, padx=10, fill="both", expand=True)
    
    canvas = tk.Canvas(canvas_frame, bg="white", height=200)
    canvas.pack(fill="both", expand=True)
    
    def aksi_tampilkan():
        bulan_tahun = entry_bulan.get().strip()
        
        if not bulan_tahun:
            messagebox.showwarning("Input Kosong", "Masukkan bulan dan tahun")
            return
        
        pemasukan = hitung_pemasukan_bulan(bulan_tahun)
        pengeluaran = hitung_pengeluaran_bulan(bulan_tahun)
        saldo = hitung_saldo_bulan(bulan_tahun)
        kat_terbesar, kat_nominal = kategori_terbesar_bulan(bulan_tahun)
        
        label_pemasukan.config(text=f"Total Pemasukan: Rp {pemasukan:,.0f}")
        label_pengeluaran.config(text=f"Total Pengeluaran: Rp {pengeluaran:,.0f}")
        
        if saldo >= 0:
            label_saldo.config(text=f"Saldo: Rp {saldo:,.0f}", fg="#4CAF50")
        else:
            label_saldo.config(text=f"Saldo: Rp {saldo:,.0f}", fg="#f44336")
        
        label_kategori.config(text=f"Kategori Pengeluaran Terbesar: {kat_terbesar} (Rp {kat_nominal:,.0f})")
        
        canvas.delete("all")
        
        kategori_dict = pengeluaran_per_kategori_bulan(bulan_tahun)
        
        if pengeluaran > 0 and len(kategori_dict) > 0:
            y_pos = 10
            for kat, nom in kategori_dict.items():
                persentase = (nom / pengeluaran) * 100
                bar_width = persentase * 3
                
                canvas.create_rectangle(10, y_pos, 10 + bar_width, y_pos + 20, fill="#4CAF50")
                canvas.create_text(15 + bar_width, y_pos + 10, text=f"{kat}: Rp {nom:,.0f} ({persentase:.1f}%)", anchor="w", font=("Arial", 9))
                
                y_pos = y_pos + 30
    
    btn_tampilkan = tk.Button(frame_input, text="Tampilkan Ringkasan", command=aksi_tampilkan, bg="#4CAF50", fg="white")
    btn_tampilkan.grid(row=0, column=2, padx=5, pady=5)
    
    separator = ttk.Separator(frame, orient="horizontal")
    separator.pack(fill="x", pady=20, padx=20)
    
    judul_bandingkan = tk.Label(frame, text="Bandingkan Dua Bulan", font=("Arial", 14, "bold"), bg="#f0f0f0")
    judul_bandingkan.pack(pady=10)
    
    frame_bandingkan = tk.Frame(frame, bg="#f0f0f0")
    frame_bandingkan.pack(pady=10)
    
    tk.Label(frame_bandingkan, text="Bulan 1 (MM-YYYY):", bg="#f0f0f0").grid(row=0, column=0, padx=5, pady=5)
    entry_bulan1 = tk.Entry(frame_bandingkan, width=15)
    entry_bulan1.grid(row=0, column=1, padx=5, pady=5)
    
    tk.Label(frame_bandingkan, text="Bulan 2 (MM-YYYY):", bg="#f0f0f0").grid(row=0, column=2, padx=5, pady=5)
    entry_bulan2 = tk.Entry(frame_bandingkan, width=15)
    entry_bulan2.grid(row=0, column=3, padx=5, pady=5)
    
    text_bandingkan = tk.Text(frame, width=70, height=10, state="disabled")
    text_bandingkan.pack(pady=10)
    
    def aksi_bandingkan():
        bulan1 = entry_bulan1.get().strip()
        bulan2 = entry_bulan2.get().strip()
        
        if not bulan1 or not bulan2:
            messagebox.showwarning("Input Kosong", "Masukkan kedua bulan yang ingin dibandingkan")
            return
        
        hasil = bandingkan_dua_bulan(bulan1, bulan2)
        
        text_bandingkan.config(state="normal")
        text_bandingkan.delete(1.0, tk.END)
        text_bandingkan.insert(tk.END, f"Perbandingan Keuangan: {bulan1} vs {bulan2}\n")
        text_bandingkan.insert(tk.END, "="*60 + "\n\n")
        text_bandingkan.insert(tk.END, f"{bulan1}:\n")
        text_bandingkan.insert(tk.END, f"  Pemasukan: Rp {hasil['pemasukan1']:,.0f}\n")
        text_bandingkan.insert(tk.END, f"  Pengeluaran: Rp {hasil['pengeluaran1']:,.0f}\n")
        text_bandingkan.insert(tk.END, f"  Saldo: Rp {hasil['saldo1']:,.0f}\n\n")
        text_bandingkan.insert(tk.END, f"{bulan2}:\n")
        text_bandingkan.insert(tk.END, f"  Pemasukan: Rp {hasil['pemasukan2']:,.0f}\n")
        text_bandingkan.insert(tk.END, f"  Pengeluaran: Rp {hasil['pengeluaran2']:,.0f}\n")
        text_bandingkan.insert(tk.END, f"  Saldo: Rp {hasil['saldo2']:,.0f}\n\n")
        
        selisih_pemasukan = hasil['pemasukan2'] - hasil['pemasukan1']
        selisih_pengeluaran = hasil['pengeluaran2'] - hasil['pengeluaran1']
        selisih_saldo = hasil['saldo2'] - hasil['saldo1']
        
        text_bandingkan.insert(tk.END, "Selisih:\n")
        text_bandingkan.insert(tk.END, f"  Pemasukan: Rp {selisih_pemasukan:,.0f}\n")
        text_bandingkan.insert(tk.END, f"  Pengeluaran: Rp {selisih_pengeluaran:,.0f}\n")
        text_bandingkan.insert(tk.END, f"  Saldo: Rp {selisih_saldo:,.0f}\n")
        text_bandingkan.config(state="disabled")
    
    btn_bandingkan = tk.Button(frame_bandingkan, text="Bandingkan", command=aksi_bandingkan, bg="#2196F3", fg="white")
    btn_bandingkan.grid(row=0, column=4, padx=5, pady=5)
    
    return frame
