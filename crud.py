import tkinter as tk
from tkinter import ttk

# ------------------------
# Data Dummy
# ------------------------
data_barang = [
    ("001", "Indomie", "Makanan", 3500, 100),
    ("002", "Aqua 600ml", "Minuman", 4000, 50),
    ("003", "Kopi ABC", "Minuman", 2000, 30),
]

# ------------------------
# GUI Tkinter
# ------------------------
window = tk.Tk()
window.title("Aplikasi CRUD Minimarket")
window.geometry("700x400")

# Judul
judul = tk.Label(window, text="Aplikasi CRUD Minimarket",
                 font=("Helvetica", 16, "bold"), bg="#2a73cc", fg="white")
judul.pack(fill="x")

# Frame untuk tabel
frame_tabel = tk.Frame(window)
frame_tabel.pack(pady=10)

# Tabel Treeview
kolom = ("ID", "Nama", "Kategori", "Harga", "Stok")
tabel = ttk.Treeview(frame_tabel, columns=kolom, show="headings", height=8)

for col in kolom:
    tabel.heading(col, text=col)
    tabel.column(col, width=120, anchor="center")

# Tambahkan data dummy ke tabel
for item in data_barang:
    tabel.insert("", "end", values=item)

tabel.pack()

# Frame tombol
frame_tombol = tk.Frame(window)
frame_tombol.pack(pady=15)

btn_tambah = ttk.Button(frame_tombol, text="Tambah Barang")
btn_lihat = ttk.Button(frame_tombol, text="Lihat Barang")
btn_edit = ttk.Button(frame_tombol, text="Edit Barang")
btn_hapus = ttk.Button(frame_tombol, text="Hapus Barang")

btn_tambah.grid(row=0, column=0, padx=10, pady=5, ipadx=10, ipady=5)
btn_lihat.grid(row=0, column=1, padx=10, pady=5, ipadx=10, ipady=5)
btn_edit.grid(row=1, column=0, padx=10, pady=5, ipadx=10, ipady=5)
btn_hapus.grid(row=1, column=1, padx=10, pady=5, ipadx=10, ipady=5)

window.mainloop()
