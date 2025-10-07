import tkinter as tk
from tkinter import ttk, messagebox

# Data login sederhana
USERNAME = "admin"
PASSWORD = "1234"

def login():
    user = entry_username.get()
    pw = entry_password.get()
    
    if user == USERNAME and pw == PASSWORD:
        messagebox.showinfo("Login Berhasil", f"Selamat datang, {user}!")
        window.destroy()  # Tutup jendela login
    elif user != USERNAME:
        messagebox.showerror("Error", "Username salah!")
    elif pw != PASSWORD:
        messagebox.showerror("Error", "Password salah!")
    else:
        messagebox.showerror("Error", "Login gagal!")

# ------------------------
# GUI Tkinter
# ------------------------
window = tk.Tk()
window.title("Login Sederhana")
window.geometry("300x200")

# Username
ttk.Label(window, text="Username:").pack(pady=5)
entry_username = ttk.Entry(window)
entry_username.pack(pady=5)

# Password
ttk.Label(window, text="Password:").pack(pady=5)
entry_password = ttk.Entry(window, show="*")
entry_password.pack(pady=5)

# Tombol Login
btn_login = ttk.Button(window, text="Login", command=login)
btn_login.pack(pady=15)

window.mainloop()
