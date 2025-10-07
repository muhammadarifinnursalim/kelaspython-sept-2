import tkinter as tk
from tkinter import ttk

# Fungsi yang akan dijalankan saat tombol diklik
def tampilkan_pesan():
    print("Tombol berhasil diklik! Sebuah aksi sedang berjalan...")

# Membuat jendela utama
window = tk.Tk()
window.title("Contoh Button")
window.geometry("300x150")

# Membuat widget Button
tombol_aksi = ttk.Button(
    window,
    text="Klik Saya!",
    command=tampilkan_pesan
)
tombol_aksi.pack(pady=20)

# Menjalankan aplikasi
window.mainloop()
