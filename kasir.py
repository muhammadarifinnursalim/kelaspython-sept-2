import tkinter as tk
from tkinter import ttk, messagebox

# ------------------------
# Fungsi untuk aplikasi
# ------------------------
keranjang = []
total = 0

def tambah_barang():
    global total
    nama = entry_nama.get()
    try:
        harga = int(entry_harga.get())
        jumlah = int(entry_jumlah.get())
    except ValueError:
        messagebox.showerror("Error", "Harga dan jumlah harus angka!")
        return
    
    subtotal = harga * jumlah
    keranjang.append((nama, harga, jumlah, subtotal))
    total += subtotal
    
    # tampilkan di text area
    text_area.insert(tk.END, f"{nama} x{jumlah} = Rp{subtotal}\n")
    label_total.config(text=f"Total: Rp{total}")
    
    # reset entry
    entry_nama.delete(0, tk.END)
    entry_harga.delete(0, tk.END)
    entry_jumlah.delete(0, tk.END)

def reset():
    global total, keranjang
    keranjang = []
    total = 0
    text_area.delete(1.0, tk.END)
    label_total.config(text="Total: Rp0")

# ------------------------
# GUI Tkinter
# ------------------------
window = tk.Tk()
window.title("Aplikasi Kasir Sederhana")
window.geometry("400x400")

# Input barang
ttk.Label(window, text="Nama Barang:").pack(pady=2)
entry_nama = ttk.Entry(window)
entry_nama.pack(pady=2)

ttk.Label(window, text="Harga (Rp):").pack(pady=2)
entry_harga = ttk.Entry(window)
entry_harga.pack(pady=2)

ttk.Label(window, text="Jumlah:").pack(pady=2)
entry_jumlah = ttk.Entry(window)
entry_jumlah.pack(pady=2)

# Tombol tambah
btn_tambah = ttk.Button(window, text="Tambah", command=tambah_barang)
btn_tambah.pack(pady=5)

# Area keranjang
text_area = tk.Text(window, height=10, width=40)
text_area.pack(pady=10)

# Label total
label_total = ttk.Label(window, text="Total: Rp0", font=("Helvetica", 12, "bold"))
label_total.pack(pady=5)

# Tombol reset
btn_reset = ttk.Button(window, text="Reset", command=reset)
btn_reset.pack(pady=5)

window.mainloop()
