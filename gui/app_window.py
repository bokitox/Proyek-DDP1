import tkinter as tk
from tkinter import ttk

from gui.tab_transaksi import buat_tab_transaksi
from gui.tab_utang import buat_tab_utang
from gui.tab_split_bill import buat_tab_split_bill
from gui.tab_daily_limit import buat_tab_daily_limit
from gui.tab_ringkasan import buat_tab_ringkasan
from gui.tab_jadwal import buat_tab_jadwal
from gui.tab_tugas import buat_tab_tugas
from gui.tab_ipk import buat_tab_ipk
from gui.tab_study_planner import buat_tab_study_planner
from gui.tab_activity import buat_tab_activity

# buat window utama aplikasi
class AplikasiUtama:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Manajemen Keuangan & Perkuliahan Mahasiswa")
        self.root.geometry("900x700")
        self.root.configure(bg="#f0f0f0")
        
        judul_utama = tk.Label(root, text="Aplikasi Mahasiswa", font=("Arial", 20, "bold"), bg="#f0f0f0", fg="#2196F3")
        judul_utama.pack(pady=15)
        
        notebook = ttk.Notebook(root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        tab_transaksi = buat_tab_transaksi(notebook)
        notebook.add(tab_transaksi, text="Transaksi")
        
        tab_utang = buat_tab_utang(notebook)
        notebook.add(tab_utang, text="Utang & Piutang")
        
        tab_split = buat_tab_split_bill(notebook)
        notebook.add(tab_split, text="Split Bill")
        
        tab_daily = buat_tab_daily_limit(notebook)
        notebook.add(tab_daily, text="Daily Limit")
        
        tab_ringkasan = buat_tab_ringkasan(notebook)
        notebook.add(tab_ringkasan, text="Ringkasan Bulanan")
        
        tab_jadwal = buat_tab_jadwal(notebook)
        notebook.add(tab_jadwal, text="Jadwal Kuliah")
        
        tab_tugas = buat_tab_tugas(notebook)
        notebook.add(tab_tugas, text="Tugas & Deadline")
        
        tab_ipk = buat_tab_ipk(notebook)
        notebook.add(tab_ipk, text="Kalkulator IPK")
        
        tab_study = buat_tab_study_planner(notebook)
        notebook.add(tab_study, text="Study Planner")
        
        tab_activity = buat_tab_activity(notebook)
        notebook.add(tab_activity, text="Activity Planner")
