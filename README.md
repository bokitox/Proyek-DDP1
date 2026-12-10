# Proyek-DDP1
===================================================================
APLIKASI MANAJEMEN KEUANGAN DAN AKTIVITAS PERKULIAHAN MAHASISWA
Proyek Mata Kuliah Dasar-Dasar Pemrograman (DDP)
===================================================================

CARA MENJALANKAN APLIKASI:
1. Pastikan Python sudah terinstall di komputer
2. Buka terminal/command prompt di folder proyek_ddp
3. Jalankan command: python main.py
4. Window aplikasi akan terbuka

STRUKTUR APLIKASI:
proyek_ddp/
├── main.py                   (File utama untuk menjalankan aplikasi)
├── data/                     (Folder penyimpanan file .txt otomatis dibuat)
├── models/                   (Class OOP untuk data)
│   ├── transaksi.py
│   ├── utang_piutang.py
│   ├── jadwal.py
│   ├── tugas.py
│   ├── rencana_belajar.py
│   └── aktivitas.py
├── storage/                  (Fungsi baca tulis file)
│   ├── file_helper.py
│   ├── simpan_keuangan.py
│   └── simpan_perkuliahan.py
├── fitur_keuangan/          (Logika fitur keuangan)
│   ├── kelola_transaksi.py
│   ├── kelola_utang.py
│   ├── hitung_split_bill.py
│   ├── hitung_daily_limit.py
│   └── ringkasan_bulanan.py
├── fitur_perkuliahan/       (Logika fitur perkuliahan)
│   ├── kelola_jadwal.py
│   ├── kelola_tugas.py
│   ├── hitung_ipk.py
│   ├── kelola_study_planner.py
│   └── kelola_activity.py
└── gui/                     (Tampilan interface)
    ├── app_window.py
    ├── tab_transaksi.py
    ├── tab_utang.py
    ├── tab_split_bill.py
    ├── tab_daily_limit.py
    ├── tab_ringkasan.py
    ├── tab_jadwal.py
    ├── tab_tugas.py
    ├── tab_ipk.py
    ├── tab_study_planner.py
    └── tab_activity.py

FITUR-FITUR APLIKASI:

A. MODUL KEUANGAN
1. Tab Transaksi
   - Tambah pemasukan dan pengeluaran
   - Filter berdasarkan kategori
   - Hapus transaksi
   - Lihat total pemasukan, pengeluaran, dan saldo

2. Tab Utang & Piutang
   - Catat utang dan piutang
   - Tandai status lunas
   - Hapus data
   - Lihat total utang dan piutang yang belum lunas

3. Tab Split Bill
   - Mode Bagi Rata: input total tagihan dan jumlah orang
   - Mode Bagi per Orang: input nama dan nominal per orang dengan pajak/ongkir

4. Tab Daily Limit
   - Hitung batas pengeluaran harian
   - Gunakan saldo otomatis dari transaksi atau input saldo manual

5. Tab Ringkasan Bulanan
   - Lihat ringkasan keuangan per bulan
   - Kategori pengeluaran terbesar
   - Grafik bar pengeluaran per kategori
   - Bandingkan kondisi keuangan antara 2 bulan

B. MODUL PERKULIAHAN
6. Tab Jadwal Kuliah
   - Tambah jadwal kuliah (hari, jam, mata kuliah, dosen, ruangan, kelas)
   - Filter berdasarkan hari
   - Hapus jadwal

7. Tab Tugas & Deadline
   - Catat tugas, proyek kelompok, kuis, ujian
   - Filter berdasarkan status
   - Urutkan berdasarkan prioritas
   - Tandai tugas selesai
   - Hapus tugas

8. Tab Kalkulator IPK
   - Hitung IP Semester: input mata kuliah, SKS, dan nilai
   - Simulasi IPK: masukkan IPK dan SKS lama, tambah mata kuliah baru untuk prediksi IPK

9. Tab Study Planner
   - Buat rencana belajar (tanggal, mata kuliah, materi, durasi, prioritas)
   - Filter berdasarkan status
   - Tandai rencana selesai
   - Hapus rencana

10. Tab Activity Planner
    - Catat aktivitas di luar kuliah (organisasi, kepanitiaan, pribadi, olahraga)
    - Filter berdasarkan kategori atau status
    - Tandai aktivitas selesai
    - Hapus aktivitas

VALIDASI INPUT:
- Semua field wajib divalidasi
- Nominal dan SKS harus berupa angka
- Tidak boleh input negatif atau nol pada nominal/SKS
- Karakter | (pipe) otomatis diganti dengan - untuk menjaga format file
- Format tanggal: DD-MM-YYYY

PENYIMPANAN DATA:
- Semua data disimpan di folder data/ dalam format file .txt
- Pemisah data menggunakan karakter | (pipe)
- Folder data/ otomatis dibuat jika belum ada
- Data tetap tersimpan setelah aplikasi ditutup

TEKNOLOGI YANG DIGUNAKAN:
- Python 3 (built-in libraries only)
- Tkinter untuk GUI
- File .txt untuk penyimpanan data
- OOP untuk struktur data
- Modular design (setiap fitur di file terpisah)

CATATAN:
- Aplikasi tidak menggunakan library eksternal
- Tidak menggunakan database (sqlite3, SQL)
- Tidak menggunakan JSON
- Semua fitur dibuat dengan konsep Python tingkat DDP

===================================================================