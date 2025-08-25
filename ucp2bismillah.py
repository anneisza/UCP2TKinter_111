#Buatlah Aplikasi GUI Python untuk management data menggunakan SQLite
#sesuai data yang diberikan waktu UCP !

#Pilihan Data :
#•⁠ ⁠Data CRUD Pegawai : Nama, alamat, posisi, dan tahun masuk
#•⁠ ⁠Data CRUD Nilai : Nama, kode mata kuliah, kelas, dan nilai
#•⁠ ⁠Data CRUD Iuran rutin : Nama, bulan, tahun, dan nominal
#•⁠ ⁠Data CRUD Kompetisi : Nama, asal kampus, prodi, dan semester
#•⁠ ⁠Data CRUD Makanan : Nama, bahan, kandungan nutrisi, dan jumlah kalori


#•⁠ ⁠Data CRUD Iuran rutin : Nama, bulan, tahun, dan nominal
import tkinter as tk 
from tkinter import messagebox
import sqlite3

root = tk.Tk()
root.title("Data Iuran Rutin")
root.geometry("420x590")
root.configure(bg="#282a36")

title_label = tk.Label(root, text="Data Iuran Rutin",
                       font=("Helvetica", 18, "bold"), fg="#89ff79", bg="#282a36" )
title_label.pack(pady=15)

def create_database():
    conn = sqlite3.connect("Iuran_Rutin.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Iuran_Rutin(
            Nama TEXT NOT NULL,
            Bulan TEXT NOT NULL,
            Tahun INTEGER NOT NULL,
            Nominal FLOAT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

create_database()

def submit_iuran():
    nama = entry_nama.get().strip()
    bulan = entry_bulan.get()
    tahun = entry_tahun.get()
    nominal = entry_nominal.get()

    conn = sqlite3.connect("Iuran_Rutin.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO Iuran_Rutin (Nama, Bulan, Tahun, Nominal)
        VALUES(?, ?, ?, ?)
    """, (nama, bulan, tahun, nominal))
    conn.commit()
    conn.close()

    entry_nama.delete(0, tk.END)
    entry_bulan.delete(0, tk.END)
    entry_tahun.delete(0, tk.END)
    entry_nominal.delete(0, tk.END)

def update_iuran(nama, bulan, tahun, nominal):
    nama = entry_nama.get().strip()
    bulan = entry_bulan.get()
    tahun = entry_tahun.get()
    nominal = entry_nominal.get()

    conn = sqlite3.connect("Iuran_Rutin.db")
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE Iuran_Rutin
        SET Nama = (?), Bulan = (?), Tahun = (?), Nominal = (?)
    """, (nama, bulan, tahun, nominal))
    conn.commit()
    conn.close()

    entry_nama.delete(0, tk.END)
    entry_bulan.delete(0, tk.END)
    entry_tahun.delete(0, tk.END)
    entry_nominal.delete(0, tk.END)

def delete_iuran(nama, bulan, tahun, nominal):
    nama = entry_nama.get().strip()
    bulan = entry_bulan.get()
    tahun = entry_tahun.get()
    nominal = entry_nominal.get()

    conn = sqlite3.connect("Iuran_Rutin.db")
    cursor = conn.cursor()
    cursor.execute("""
        DELETE FROM Iuran_Rutin(Nama, Bulan, Tahun, Nominal)
        VALUES(?, ?, ?, ?)
    """, (nama, bulan, tahun, nominal))
    conn.commit()
    conn.close()

    entry_nama.delete(0, tk.END)
    entry_bulan.delete(0, tk.END)
    entry_tahun.delete(0, tk.END)
    entry_nominal.delete(0, tk.END)
     

form_frame = tk.Frame(root, bg="#282a36")
form_frame.pack(pady=10)

def create_field(label_text):
    label = tk.Label(form_frame, text=label_text, fg="white", bg="#282a36", font=("Helvetica", 11))
    label.pack(pady=(5,0))
    entry = tk.Entry(form_frame, font=("Helvetica", 11),
                     bg="#44475a", fg="white", insertbackground="white", relief="flat", width=30)
    entry.pack(pady=3)
    return entry

entry_nama = create_field("Nama:")
entry_bulan = create_field("Bulan:")
entry_tahun = create_field("Tahun")
entry_nominal = create_field("Nominal")

def on_enter(e):
        btn_submit["bg"] = "#b6c9bb"
        btn_submit["fg"] = "black"

def on_leave(e):
        btn_submit["bg"] = "#44475a"
        btn_submit["fg"] = "black"

btn_submit = tk.Button(root, text="Save Data", command=submit_iuran,
                       bg="#44475a", fg="black", font=("Helvetica", 12, "bold"),
                       relief="flat", width=20, height=1, cursor="hand2")
btn_submit.pack(pady=20)

btn_submit = tk.Button(root, text="Update Data", command=update_iuran,
                       bg="#44475a", fg="black", font=("Helvetica", 12, "bold"),
                       relief="flat", width=20, height=1, cursor="hand2")
btn_submit.pack(pady=22)

btn_submit = tk.Button(root, text="Delete Data", command=delete_iuran,
                       bg="#44475a", fg="black", font=("Helvetica", 12, "bold"),
                       relief="flat", width=20, height=1, cursor="hand2")
btn_submit.pack(pady=24)

btn_submit.bind("<Enter>", on_enter)
btn_submit.bind("<Leave>", on_leave)

footer_label = tk.Label(root, text="© 2025 Data Iuran Rutin",
                        fg="#6272a4", bg="#282a36", font=("Helvetica", 9))
footer_label.pack(side="bottom", pady=5)

root.mainloop()

    


