import tkinter as tk

# Membuat jendela utama
window = tk.Tk()
window.title("Contoh Label")
window.geometry("300x150")  # ukuran jendela

# Membuat widget Label
label_salam = tk.Label(
    window,
    text="Selamat Datang!",
    font=("Helvetica", 18),
    fg="blue"
)

# Menampilkan widget di jendela
label_salam.pack(pady=20)

# Menjalankan aplikasi
window.mainloop()
