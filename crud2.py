import tkinter as tk
from tkinter import ttk, messagebox

# ------------------------
# Data Dummy (List of Tuple)
# ------------------------
data_barang = [
    ("001", "Indomie", "Makanan", 3500, 100),
    ("002", "Aqua 600ml", "Minuman", 4000, 50),
    ("003", "Kopi ABC", "Minuman", 2000, 30),
]

# ------------------------
# Fungsi CRUD
# ------------------------
def tampilkan_data():
    tabel.delete(*tabel.get_children())  # Hapus isi tabel
    for item in data_barang:
        tabel.insert("", "end", values=item)

def tambah_barang():
    def simpan():
        idb = entry_id.get()
        nama = entry_nama.get()
        kategori = entry_kategori.get()
        try:
            harga = int(entry_harga.get())
            stok = int(entry_stok.get())
        except ValueError:
            messagebox.showerror("Error", "Harga dan Stok harus angka!")
            return

        data_barang.append((idb, nama, kategori, harga, stok))
        tampilkan_data()
        top.destroy()

    top = tk.Toplevel(window)
    top.title("Tambah Barang")

    tk.Label(top, text="ID Barang:").grid(row=0, column=0, sticky="w", pady=2)
    entry_id = tk.Entry(top); entry_id.grid(row=0, column=1, pady=2)

    tk.Label(top, text="Nama Barang:").grid(row=1, column=0, sticky="w", pady=2)
    entry_nama = tk.Entry(top); entry_nama.grid(row=1, column=1, pady=2)

    tk.Label(top, text="Kategori:").grid(row=2, column=0, sticky="w", pady=2)
    entry_kategori = tk.Entry(top); entry_kategori.grid(row=2, column=1, pady=2)

    tk.Label(top, text="Harga:").grid(row=3, column=0, sticky="w", pady=2)
    entry_harga = tk.Entry(top); entry_harga.grid(row=3, column=1, pady=2)

    tk.Label(top, text="Stok:").grid(row=4, column=0, sticky="w", pady=2)
    entry_stok = tk.Entry(top); entry_stok.grid(row=4, column=1, pady=2)

    tk.Button(top, text="Simpan", command=simpan).grid(row=5, columnspan=2, pady=10)

def edit_barang():
    selected = tabel.selection()
    if not selected:
        messagebox.showwarning("Peringatan", "Pilih data yang akan diedit!")
        return

    item = tabel.item(selected)["values"]

    def simpan():
        idb = entry_id.get()
        nama = entry_nama.get()
        kategori = entry_kategori.get()
        try:
            harga = int(entry_harga.get())
            stok = int(entry_stok.get())
        except ValueError:
            messagebox.showerror("Error", "Harga dan Stok harus angka!")
            return

        # update di data_barang
        for i, barang in enumerate(data_barang):
            if barang[0] == item[0]:  # cari berdasarkan ID
                data_barang[i] = (idb, nama, kategori, harga, stok)
                break

        tampilkan_data()
        top.destroy()

    top = tk.Toplevel(window)
    top.title("Edit Barang")

    tk.Label(top, text="ID Barang:").grid(row=0, column=0, sticky="w", pady=2)
    entry_id = tk.Entry(top); entry_id.insert(0, item[0]); entry_id.grid(row=0, column=1, pady=2)

    tk.Label(top, text="Nama Barang:").grid(row=1, column=0, sticky="w", pady=2)
    entry_nama = tk.Entry(top); entry_nama.insert(0, item[1]); entry_nama.grid(row=1, column=1, pady=2)

    tk.Label(top, text="Kategori:").grid(row=2, column=0, sticky="w", pady=2)
    entry_kategori = tk.Entry(top); entry_kategori.insert(0, item[2]); entry_kategori.grid(row=2, column=1, pady=2)

    tk.Label(top, text="Harga:").grid(row=3, column=0, sticky="w", pady=2)
    entry_harga = tk.Entry(top); entry_harga.insert(0, item[3]); entry_harga.grid(row=3, column=1, pady=2)

    tk.Label(top, text="Stok:").grid(row=4, column=0, sticky="w", pady=2)
    entry_stok = tk.Entry(top); entry_stok.insert(0, item[4]); entry_stok.grid(row=4, column=1, pady=2)

    tk.Button(top, text="Simpan Perubahan", command=simpan).grid(row=5, columnspan=2, pady=10)

def hapus_barang():
    selected = tabel.selection()
    if not selected:
        messagebox.showwarning("Peringatan", "Pilih data yang akan dihapus!")
        return

    item = tabel.item(selected)["values"]
    konfirmasi = messagebox.askyesno("Konfirmasi", f"Hapus barang {item[1]}?")
    if konfirmasi:
        # hapus dari data_barang
        for i, barang in enumerate(data_barang):
            if barang[0] == item[0]:
                del data_barang[i]
                break
        tampilkan_data()

# ------------------------
# GUI Utama
# ------------------------
window = tk.Tk()
window.title("Aplikasi CRUD Minimarket")
window.geometry("700x400")

# Judul
judul = tk.Label(window, text="Aplikasi CRUD Minimarket",
                 font=("Helvetica", 16, "bold"), bg="#2a73cc", fg="white")
judul.pack(fill="x")

# Frame Tabel
frame_tabel = tk.Frame(window)
frame_tabel.pack(pady=10)

kolom = ("ID", "Nama", "Kategori", "Harga", "Stok")
tabel = ttk.Treeview(frame_tabel, columns=kolom, show="headings", height=8)
for col in kolom:
    tabel.heading(col, text=col)
    tabel.column(col, width=120, anchor="center")
tabel.pack()

# Tombol CRUD
frame_tombol = tk.Frame(window)
frame_tombol.pack(pady=15)

btn_tambah = ttk.Button(frame_tombol, text="Tambah Barang", command=tambah_barang)
btn_lihat = ttk.Button(frame_tombol, text="Lihat Barang", command=tampilkan_data)
btn_edit = ttk.Button(frame_tombol, text="Edit Barang", command=edit_barang)
btn_hapus = ttk.Button(frame_tombol, text="Hapus Barang", command=hapus_barang)

btn_tambah.grid(row=0, column=0, padx=10, pady=5, ipadx=10, ipady=5)
btn_lihat.grid(row=0, column=1, padx=10, pady=5, ipadx=10, ipady=5)
btn_edit.grid(row=1, column=0, padx=10, pady=5, ipadx=10, ipady=5)
btn_hapus.grid(row=1, column=1, padx=10, pady=5, ipadx=10, ipady=5)

# tampilkan data awal
tampilkan_data()

window.mainloop()
