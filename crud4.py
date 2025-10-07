import tkinter as tk
from tkinter import ttk, messagebox

# Fungsi Tambah Barang
def tambah_barang():
    def simpan():
        tree.insert("", "end", values=(
            entry_id.get(),
            entry_nama.get(),
            entry_kategori.get(),
            entry_harga.get(),
            entry_stok.get()
        ))
        top.destroy()

    top = tk.Toplevel(root)
    top.title("Tambah Barang")

    tk.Label(top, text="ID Barang").grid(row=0, column=0, padx=5, pady=5)
    entry_id = tk.Entry(top); entry_id.grid(row=0, column=1)

    tk.Label(top, text="Nama Barang").grid(row=1, column=0, padx=5, pady=5)
    entry_nama = tk.Entry(top); entry_nama.grid(row=1, column=1)

    tk.Label(top, text="Kategori").grid(row=2, column=0, padx=5, pady=5)
    entry_kategori = tk.Entry(top); entry_kategori.grid(row=2, column=1)

    tk.Label(top, text="Harga").grid(row=3, column=0, padx=5, pady=5)
    entry_harga = tk.Entry(top); entry_harga.grid(row=3, column=1)

    tk.Label(top, text="Stok").grid(row=4, column=0, padx=5, pady=5)
    entry_stok = tk.Entry(top); entry_stok.grid(row=4, column=1)

    tk.Button(top, text="Simpan", command=simpan).grid(row=5, columnspan=2, pady=10)

# Fungsi Lihat Barang
def lihat_barang():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Peringatan", "Pilih data terlebih dahulu!")
        return
    data = tree.item(selected, "values")
    messagebox.showinfo("Detail Barang", f"""
ID: {data[0]}
Nama: {data[1]}
Kategori: {data[2]}
Harga: {data[3]}
Stok: {data[4]}
""")

# Fungsi Edit Barang
def edit_barang():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Peringatan", "Pilih data terlebih dahulu!")
        return
    
    data = tree.item(selected, "values")

    def simpan_edit():
        tree.item(selected, values=(
            entry_id.get(),
            entry_nama.get(),
            entry_kategori.get(),
            entry_harga.get(),
            entry_stok.get()
        ))
        top.destroy()

    top = tk.Toplevel(root)
    top.title("Edit Barang")

    tk.Label(top, text="ID Barang").grid(row=0, column=0, padx=5, pady=5)
    entry_id = tk.Entry(top); entry_id.insert(0, data[0]); entry_id.grid(row=0, column=1)

    tk.Label(top, text="Nama Barang").grid(row=1, column=0, padx=5, pady=5)
    entry_nama = tk.Entry(top); entry_nama.insert(0, data[1]); entry_nama.grid(row=1, column=1)

    tk.Label(top, text="Kategori").grid(row=2, column=0, padx=5, pady=5)
    entry_kategori = tk.Entry(top); entry_kategori.insert(0, data[2]); entry_kategori.grid(row=2, column=1)

    tk.Label(top, text="Harga").grid(row=3, column=0, padx=5, pady=5)
    entry_harga = tk.Entry(top); entry_harga.insert(0, data[3]); entry_harga.grid(row=3, column=1)

    tk.Label(top, text="Stok").grid(row=4, column=0, padx=5, pady=5)
    entry_stok = tk.Entry(top); entry_stok.insert(0, data[4]); entry_stok.grid(row=4, column=1)

    tk.Button(top, text="Simpan", command=simpan_edit).grid(row=5, columnspan=2, pady=10)

# Fungsi Hapus Barang
def hapus_barang():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("Peringatan", "Pilih data terlebih dahulu!")
        return
    
    data = tree.item(selected, "values")
    konfirmasi = messagebox.askyesno("Konfirmasi", f"Apakah yakin ingin menghapus {data[1]}?")
    if konfirmasi:
        tree.delete(selected)

# UI Utama
root = tk.Tk()
root.title("Aplikasi CRUD Minimarket")

# Judul
judul = tk.Label(root, text="Aplikasi CRUD Minimarket", bg="blue", fg="white", font=("Arial", 14, "bold"))
judul.pack(fill=tk.X)

# Table
columns = ("ID", "Nama", "Kategori", "Harga", "Stok")
tree = ttk.Treeview(root, columns=columns, show="headings", height=8)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=100)

tree.pack(pady=10)

# Data awal
data_awal = [
    ("001", "Indomie", "Makanan", "3500", "100"),
    ("002", "Aqua 600ml", "Minuman", "4000", "50"),
    ("003", "Kopi ABC", "Minuman", "2000", "30"),
]
for item in data_awal:
    tree.insert("", "end", values=item)

# Tombol
frame_btn = tk.Frame(root)
frame_btn.pack(pady=10)

tk.Button(frame_btn, text="Tambah Barang", command=tambah_barang, width=15).grid(row=0, column=0, padx=5, pady=5)
tk.Button(frame_btn, text="Lihat Barang", command=lihat_barang, width=15).grid(row=0, column=1, padx=5, pady=5)
tk.Button(frame_btn, text="Edit Barang", command=edit_barang, width=15).grid(row=1, column=0, padx=5, pady=5)
tk.Button(frame_btn, text="Hapus Barang", command=hapus_barang, width=15).grid(row=1, column=1, padx=5, pady=5)

root.mainloop()
