import tkinter as tk
from tkinter import ttk, messagebox
from fitur_keuangan.hitung_split_bill import *

# buat frame untuk tab split bill
def buat_tab_split_bill(parent):
    frame = tk.Frame(parent, bg="#f0f0f0")
    
    judul = tk.Label(frame, text="Kalkulator Split Bill", font=("Arial", 16, "bold"), bg="#f0f0f0")
    judul.pack(pady=10)
    
    notebook = ttk.Notebook(frame)
    notebook.pack(fill="both", expand=True, padx=10, pady=10)
    
    frame_rata = tk.Frame(notebook, bg="#f0f0f0")
    notebook.add(frame_rata, text="Bagi Rata")
    
    frame_form_rata = tk.Frame(frame_rata, bg="#f0f0f0")
    frame_form_rata.pack(pady=20)
    
    tk.Label(frame_form_rata, text="Total Tagihan:", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    entry_total = tk.Entry(frame_form_rata, width=20)
    entry_total.grid(row=0, column=1, padx=5, pady=5)
    
    tk.Label(frame_form_rata, text="Jumlah Orang:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    entry_jumlah = tk.Entry(frame_form_rata, width=20)
    entry_jumlah.grid(row=1, column=1, padx=5, pady=5)
    
    label_hasil_rata = tk.Label(frame_rata, text="", font=("Arial", 14, "bold"), bg="#f0f0f0", fg="#4CAF50")
    label_hasil_rata.pack(pady=20)
    
    def aksi_hitung_rata():
        total_str = entry_total.get().strip().replace(".", "")
        jumlah_str = entry_jumlah.get().strip()
        
        if not total_str or not jumlah_str:
            messagebox.showwarning("Input Kosong", "Semua field harus diisi")
            return
        
        try:
            total = float(total_str)
            jumlah = int(jumlah_str)
            
            if total <= 0 or jumlah <= 0:
                messagebox.showwarning("Input Tidak Valid", "Total dan jumlah orang harus lebih dari 0")
                return
            
            hasil = hitung_bagi_rata(total, jumlah)
            label_hasil_rata.config(text=f"Setiap orang membayar: Rp {hasil:,.0f}")
        except ZeroDivisionError:
            messagebox.showerror("Error", "Jumlah orang tidak boleh 0")
        except:
            messagebox.showerror("Error", "Input harus berupa angka yang valid")
    
    btn_hitung_rata = tk.Button(frame_form_rata, text="Hitung", command=aksi_hitung_rata, bg="#4CAF50", fg="white")
    btn_hitung_rata.grid(row=2, column=0, columnspan=2, pady=10)
    
    frame_custom = tk.Frame(notebook, bg="#f0f0f0")
    notebook.add(frame_custom, text="Bagi per Orang")
    
    frame_input_custom = tk.Frame(frame_custom, bg="#f0f0f0")
    frame_input_custom.pack(pady=10)
    
    tk.Label(frame_input_custom, text="Nama:", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    entry_nama = tk.Entry(frame_input_custom, width=20)
    entry_nama.grid(row=0, column=1, padx=5, pady=5)
    
    tk.Label(frame_input_custom, text="Nominal:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    entry_nominal = tk.Entry(frame_input_custom, width=20)
    entry_nominal.grid(row=1, column=1, padx=5, pady=5)
    
    list_belanja = []
    
    text_daftar = tk.Text(frame_custom, width=50, height=10, state="disabled")
    text_daftar.pack(pady=10)
    
    def update_daftar():
        text_daftar.config(state="normal")
        text_daftar.delete(1.0, tk.END)
        for i, item in enumerate(list_belanja):
            text_daftar.insert(tk.END, f"{i+1}. {item[0]} - Rp {item[1]:,.0f}\n")
        text_daftar.config(state="disabled")
    
    def aksi_tambah_orang():
        nama = entry_nama.get().strip()
        nominal_str = entry_nominal.get().strip().replace(".", "")
        
        if not nama or not nominal_str:
            messagebox.showwarning("Input Kosong", "Nama dan nominal harus diisi")
            return
        
        try:
            nominal = float(nominal_str)
            if nominal < 0:
                messagebox.showwarning("Nominal Tidak Valid", "Nominal tidak boleh negatif")
                return
            
            list_belanja.append((nama, nominal))
            entry_nama.delete(0, tk.END)
            entry_nominal.delete(0, tk.END)
            update_daftar()
        except:
            messagebox.showerror("Error", "Nominal harus berupa angka")
    
    btn_tambah_orang = tk.Button(frame_input_custom, text="Tambah ke Daftar", command=aksi_tambah_orang, bg="#4CAF50", fg="white")
    btn_tambah_orang.grid(row=2, column=0, columnspan=2, pady=5)
    
    frame_pajak = tk.Frame(frame_custom, bg="#f0f0f0")
    frame_pajak.pack(pady=10)
    
    tk.Label(frame_pajak, text="Pajak/Ongkir (opsional):", bg="#f0f0f0").grid(row=0, column=0, padx=5)
    entry_pajak = tk.Entry(frame_pajak, width=20)
    entry_pajak.grid(row=0, column=1, padx=5)
    entry_pajak.insert(0, "0")
    
    text_hasil_custom = tk.Text(frame_custom, width=50, height=10, state="disabled")
    text_hasil_custom.pack(pady=10)
    
    def aksi_hitung_custom():
        if len(list_belanja) == 0:
            messagebox.showwarning("Data Kosong", "Tambahkan minimal 1 orang ke daftar")
            return
        
        pajak_str = entry_pajak.get().strip().replace(".", "")
        try:
            pajak = float(pajak_str)
            if pajak < 0:
                messagebox.showwarning("Pajak Tidak Valid", "Pajak tidak boleh negatif")
                return
        except:
            messagebox.showerror("Error", "Pajak harus berupa angka")
            return
        
        hasil = hitung_bagi_custom(list_belanja, pajak)
        
        text_hasil_custom.config(state="normal")
        text_hasil_custom.delete(1.0, tk.END)
        text_hasil_custom.insert(tk.END, "Rincian Tagihan per Orang:\n")
        text_hasil_custom.insert(tk.END, "="*50 + "\n")
        for item in hasil:
            nama = item[0]
            belanja = item[1]
            pajak_bagian = item[2]
            total = item[3]
            text_hasil_custom.insert(tk.END, f"{nama}:\n")
            text_hasil_custom.insert(tk.END, f"  Belanja: Rp {belanja:,.0f}\n")
            text_hasil_custom.insert(tk.END, f"  Pajak/Ongkir: Rp {pajak_bagian:,.0f}\n")
            text_hasil_custom.insert(tk.END, f"  Total Bayar: Rp {total:,.0f}\n")
            text_hasil_custom.insert(tk.END, "-"*50 + "\n")
        text_hasil_custom.config(state="disabled")
    
    def aksi_reset():
        list_belanja.clear()
        update_daftar()
        text_hasil_custom.config(state="normal")
        text_hasil_custom.delete(1.0, tk.END)
        text_hasil_custom.config(state="disabled")
        entry_pajak.delete(0, tk.END)
        entry_pajak.insert(0, "0")
    
    frame_btn_custom = tk.Frame(frame_custom, bg="#f0f0f0")
    frame_btn_custom.pack(pady=5)
    
    btn_hitung_custom = tk.Button(frame_btn_custom, text="Hitung Split Bill", command=aksi_hitung_custom, bg="#2196F3", fg="white")
    btn_hitung_custom.grid(row=0, column=0, padx=5)
    
    btn_reset = tk.Button(frame_btn_custom, text="Reset", command=aksi_reset, bg="#FF9800", fg="white")
    btn_reset.grid(row=0, column=1, padx=5)
    
    return frame
