#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import tkinter as tk
from tkinter import messagebox
from datetime import datetime

def hitung_umur():
    nama = entry_nama.get()
    try:
        tahun_lahir = int(entry_tahun.get())
        tahun_sekarang = datetime.now().year
        umur = tahun_sekarang - tahun_lahir
        messagebox.showinfo("Hasil", f"Halo {nama}, umur kamu adalah {umur} tahun.")
    except ValueError:
        messagebox.showerror("Error", "Tahun lahir harus berupa angka!")

# Setup GUI
root = tk.Tk()
root.title("Hitung Umur Siswa")

tk.Label(root, text="Nama:").pack()
entry_nama = tk.Entry(root)
entry_nama.pack()

tk.Label(root, text="Tahun Lahir:").pack()
entry_tahun = tk.Entry(root)
entry_tahun.pack()

tk.Button(root, text="Hitung Umur", command=hitung_umur).pack()

root.mainloop()


# In[ ]:




