import tkinter as tk
from tkinter import ttk, messagebox
from fitur_perkuliahan.hitung_ipk import *

# buat frame untuk tab kalkulator IPK
def buat_tab_ipk(parent):
    frame = tk.Frame(parent, bg="#f0f0f0")
    
    judul = tk.Label(frame, text="Kalkulator IPK & Simulasi Nilai", font=("Arial", 16, "bold"), bg="#f0f0f0")
    judul.pack(pady=10)
    
    notebook = ttk.Notebook(frame)
    notebook.pack(fill="both", expand=True, padx=10, pady=10)
    
    frame_ip = tk.Frame(notebook, bg="#f0f0f0")
    notebook.add(frame_ip, text="Hitung IP Semester")
    
    frame_input_ip = tk.Frame(frame_ip, bg="#f0f0f0")
    frame_input_ip.pack(pady=10)
    
    tk.Label(frame_input_ip, text="Mata Kuliah:", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    entry_matkul = tk.Entry(frame_input_ip, width=20)
    entry_matkul.grid(row=0, column=1, padx=5, pady=5)
    
    tk.Label(frame_input_ip, text="SKS:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    entry_sks = tk.Entry(frame_input_ip, width=20)
    entry_sks.grid(row=1, column=1, padx=5, pady=5)
    
    tk.Label(frame_input_ip, text="Nilai:", bg="#f0f0f0").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    combo_nilai = ttk.Combobox(frame_input_ip, values=["A", "A-", "B+", "B", "B-", "C+", "C", "D", "E"], state="readonly", width=18)
    combo_nilai.grid(row=2, column=1, padx=5, pady=5)
    combo_nilai.current(0)
    
    list_matkul_ip = []
    
    text_daftar_ip = tk.Text(frame_ip, width=50, height=10, state="disabled")
    text_daftar_ip.pack(pady=10)
    
    def update_daftar_ip():
        text_daftar_ip.config(state="normal")
        text_daftar_ip.delete(1.0, tk.END)
        for i, item in enumerate(list_matkul_ip):
            text_daftar_ip.insert(tk.END, f"{i+1}. {item[0]} - {item[1]} SKS - Nilai {item[2]}\n")
        text_daftar_ip.config(state="disabled")
    
    def aksi_tambah_matkul():
        matkul = entry_matkul.get().strip()
        sks_str = entry_sks.get().strip()
        nilai = combo_nilai.get()
        
        if not matkul or not sks_str:
            messagebox.showwarning("Input Kosong", "Mata kuliah dan SKS harus diisi")
            return
        
        try:
            sks = int(sks_str)
            if sks <= 0:
                messagebox.showwarning("SKS Tidak Valid", "SKS harus lebih dari 0")
                return
        except:
            messagebox.showerror("Error", "SKS harus berupa angka bulat")
            return
        
        list_matkul_ip.append((matkul, sks, nilai))
        entry_matkul.delete(0, tk.END)
        entry_sks.delete(0, tk.END)
        update_daftar_ip()
    
    btn_tambah_ip = tk.Button(frame_input_ip, text="Tambah Mata Kuliah", command=aksi_tambah_matkul, bg="#4CAF50", fg="white")
    btn_tambah_ip.grid(row=3, column=0, columnspan=2, pady=5)
    
    label_hasil_ip = tk.Label(frame_ip, text="", font=("Arial", 14, "bold"), bg="#f0f0f0", fg="#4CAF50")
    label_hasil_ip.pack(pady=20)
    
    def aksi_hitung_ip():
        if len(list_matkul_ip) == 0:
            messagebox.showwarning("Data Kosong", "Tambahkan minimal 1 mata kuliah")
            return
        
        ip = hitung_ip_semester(list_matkul_ip)
        label_hasil_ip.config(text=f"IP Semester: {ip:.2f}")
    
    def aksi_reset_ip():
        list_matkul_ip.clear()
        update_daftar_ip()
        label_hasil_ip.config(text="")
    
    frame_btn_ip = tk.Frame(frame_ip, bg="#f0f0f0")
    frame_btn_ip.pack(pady=5)
    
    btn_hitung_ip = tk.Button(frame_btn_ip, text="Hitung IP", command=aksi_hitung_ip, bg="#2196F3", fg="white")
    btn_hitung_ip.grid(row=0, column=0, padx=5)
    
    btn_reset_ip = tk.Button(frame_btn_ip, text="Reset", command=aksi_reset_ip, bg="#FF9800", fg="white")
    btn_reset_ip.grid(row=0, column=1, padx=5)
    
    frame_simulasi = tk.Frame(notebook, bg="#f0f0f0")
    notebook.add(frame_simulasi, text="Simulasi IPK")
    
    frame_data_lama = tk.Frame(frame_simulasi, bg="#f0f0f0")
    frame_data_lama.pack(pady=10)
    
    tk.Label(frame_data_lama, text="IPK Saat Ini:", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    entry_ipk_lama = tk.Entry(frame_data_lama, width=20)
    entry_ipk_lama.grid(row=0, column=1, padx=5, pady=5)
    
    tk.Label(frame_data_lama, text="Total SKS yang Ditempuh:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    entry_sks_lama = tk.Entry(frame_data_lama, width=20)
    entry_sks_lama.grid(row=1, column=1, padx=5, pady=5)
    
    separator = ttk.Separator(frame_simulasi, orient="horizontal")
    separator.pack(fill="x", pady=10, padx=20)
    
    frame_input_baru = tk.Frame(frame_simulasi, bg="#f0f0f0")
    frame_input_baru.pack(pady=10)
    
    tk.Label(frame_input_baru, text="Mata Kuliah Baru:", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=5, pady=5)
    entry_matkul_baru = tk.Entry(frame_input_baru, width=20)
    entry_matkul_baru.grid(row=0, column=1, padx=5, pady=5)
    
    tk.Label(frame_input_baru, text="SKS:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=5, pady=5)
    entry_sks_baru = tk.Entry(frame_input_baru, width=20)
    entry_sks_baru.grid(row=1, column=1, padx=5, pady=5)
    
    tk.Label(frame_input_baru, text="Nilai:", bg="#f0f0f0").grid(row=2, column=0, sticky="w", padx=5, pady=5)
    combo_nilai_baru = ttk.Combobox(frame_input_baru, values=["A", "A-", "B+", "B", "B-", "C+", "C", "D", "E"], state="readonly", width=18)
    combo_nilai_baru.grid(row=2, column=1, padx=5, pady=5)
    combo_nilai_baru.current(0)
    
    list_matkul_baru = []
    
    text_daftar_baru = tk.Text(frame_simulasi, width=50, height=8, state="disabled")
    text_daftar_baru.pack(pady=10)
    
    def update_daftar_baru():
        text_daftar_baru.config(state="normal")
        text_daftar_baru.delete(1.0, tk.END)
        for i, item in enumerate(list_matkul_baru):
            text_daftar_baru.insert(tk.END, f"{i+1}. {item[0]} - {item[1]} SKS - Nilai {item[2]}\n")
        text_daftar_baru.config(state="disabled")
    
    def aksi_tambah_matkul_baru():
        matkul = entry_matkul_baru.get().strip()
        sks_str = entry_sks_baru.get().strip()
        nilai = combo_nilai_baru.get()
        
        if not matkul or not sks_str:
            messagebox.showwarning("Input Kosong", "Mata kuliah dan SKS harus diisi")
            return
        
        try:
            sks = int(sks_str)
            if sks <= 0:
                messagebox.showwarning("SKS Tidak Valid", "SKS harus lebih dari 0")
                return
        except:
            messagebox.showerror("Error", "SKS harus berupa angka bulat")
            return
        
        list_matkul_baru.append((matkul, sks, nilai))
        entry_matkul_baru.delete(0, tk.END)
        entry_sks_baru.delete(0, tk.END)
        update_daftar_baru()
    
    btn_tambah_baru = tk.Button(frame_input_baru, text="Tambah Mata Kuliah", command=aksi_tambah_matkul_baru, bg="#4CAF50", fg="white")
    btn_tambah_baru.grid(row=3, column=0, columnspan=2, pady=5)
    
    label_hasil_simulasi = tk.Label(frame_simulasi, text="", font=("Arial", 14, "bold"), bg="#f0f0f0", fg="#4CAF50")
    label_hasil_simulasi.pack(pady=20)
    
    def aksi_simulasi():
        ipk_str = entry_ipk_lama.get().strip()
        sks_lama_str = entry_sks_lama.get().strip()
        
        if not ipk_str or not sks_lama_str:
            messagebox.showwarning("Input Kosong", "IPK dan SKS lama harus diisi")
            return
        
        try:
            ipk_lama = float(ipk_str)
            sks_lama = int(sks_lama_str)
            
            if ipk_lama < 0 or ipk_lama > 4:
                messagebox.showwarning("IPK Tidak Valid", "IPK harus antara 0 dan 4")
                return
            
            if sks_lama < 0:
                messagebox.showwarning("SKS Tidak Valid", "SKS tidak boleh negatif")
                return
        except:
            messagebox.showerror("Error", "IPK dan SKS harus berupa angka yang valid")
            return
        
        if len(list_matkul_baru) == 0:
            messagebox.showwarning("Data Kosong", "Tambahkan minimal 1 mata kuliah baru")
            return
        
        ipk_baru = simulasi_ipk(ipk_lama, sks_lama, list_matkul_baru)
        label_hasil_simulasi.config(text=f"Prediksi IPK Baru: {ipk_baru:.2f}")
    
    def aksi_reset_simulasi():
        list_matkul_baru.clear()
        update_daftar_baru()
        label_hasil_simulasi.config(text="")
        entry_ipk_lama.delete(0, tk.END)
        entry_sks_lama.delete(0, tk.END)
    
    frame_btn_simulasi = tk.Frame(frame_simulasi, bg="#f0f0f0")
    frame_btn_simulasi.pack(pady=5)
    
    btn_simulasi = tk.Button(frame_btn_simulasi, text="Simulasi IPK", command=aksi_simulasi, bg="#2196F3", fg="white")
    btn_simulasi.grid(row=0, column=0, padx=5)
    
    btn_reset_simulasi = tk.Button(frame_btn_simulasi, text="Reset", command=aksi_reset_simulasi, bg="#FF9800", fg="white")
    btn_reset_simulasi.grid(row=0, column=1, padx=5)
    
    return frame
