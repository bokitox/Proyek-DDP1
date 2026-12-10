import tkinter as tk
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gui.app_window import AplikasiUtama

# jalankan aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiUtama(root)
    root.mainloop()
