import tkinter as tk
from tkinter import ttk, messagebox

# ------------------------
# Data Dummy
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
    """Refresh isi tabel dari data_barang"""
    tabel.delete(*tabel.get_children())
    for item in data_barang:
        tabel.insert("", "end", values=item)

def lihat_barang():
    """Menampilkan detail barang yang dipilih"""
    selected = tabel.selection()
    if not selected:
        messagebox.showwarning("Peringatan", "Pilih data yang akan dilihat!")
        return
    
    item = tabel.item(selected)["values"]
    pesan = f"""
    ID Barang   : {item[0]}
    Nama Barang : {item[1]}
    Kategori    : {item[2]}
    Harga       : {item[3]}
    Stok        : {item[4]}
    """
    messagebox.showinfo("Detail Barang", pesan)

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

def hapus_barang():
    selected = tabel.selection()
    if not selected:
        messagebox.showwarning("Peringatan", "Pilih data yang akan dihapus!")
        return

    item = tabel.item(selected)["values"]
    konfirmasi = messagebox.askyesno("Konfirmasi", f"Hapus barang {item[1]}?")
    if konfirmasi:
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

judul = tk.Label(window, text="Aplikasi CRUD Minimarket",
                 font=("Helvetica", 16, "bold"), bg="#2a73cc", fg="white")
judul.pack(fill="x")

frame_tabel = tk.Frame(window)
frame_tabel.pack(pady=10)

kolom = ("ID", "Nama", "Kategori", "Harga", "Stok")
tabel = ttk.Treeview(frame_tabel, columns=kolom, show="headings", height=8)
for col in kolom:
    tabel.heading(col, text=col)
    tabel.column(col, width=120, anchor="center")
tabel.pack()

frame_tombol = tk.Frame(window)
frame_tombol.pack(pady=15)

btn_tambah = ttk.Button(frame_tombol, text="Tambah Barang", command=tambah_barang)
btn_lihat = ttk.Button(frame_tombol, text="Lihat Barang", command=lihat_barang)
btn_hapus = ttk.Button(frame_tombol, text="Hapus Barang", command=hapus_barang)

btn_tambah.grid(row=0, column=0, padx=10, pady=5, ipadx=10, ipady=5)
btn_lihat.grid(row=0, column=1, padx=10, pady=5, ipadx=10, ipady=5)
btn_hapus.grid(row=0, column=2, padx=10, pady=5, ipadx=10, ipady=5)

# tampilkan data saat awal
tampilkan_data()

window.mainloop()
