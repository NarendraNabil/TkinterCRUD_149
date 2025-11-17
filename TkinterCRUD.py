import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

def koneksi():
    return sqlite3.connect("nilai_siswa.db")

def create_table():
    con = koneksi()
    con.execute("""
        CREATE TABLE IF NOT EXISTS nilai_siswa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_siswa TEXT NOT NULL,
            biologi INTEGER NOT NULL,
            fisika INTEGER NOT NULL,
            inggris INTEGER NOT NULL,
            prediksi_fakultas TEXT NOT NULL
        )
    """)
    con.commit()
    con.close()

def tentukan_prediksi(b, f, i):
    if b >= f and b >= i: return 'Kedokteran'
    if f >= b and f >= i: return 'Teknik'
    return 'Bahasa'

create_table()

class PrediksiFakultas(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Prediksi Fakultas Siswa")
        self.geometry("800x400")
        
        # Frame utama
        frm = tk.Frame(self, padx=10, pady=10)
        frm.pack(fill="both", expand=True)
        
        # Entries
        tk.Label(frm, text="Nama Siswa:").grid(row=0, column=0, sticky="w")
        self.ent_nama = tk.Entry(frm, width=30)
        self.ent_nama.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(frm, text="Biologi:").grid(row=1, column=0, sticky="w")
        self.ent_bio = tk.Entry(frm, width=30)
        self.ent_bio.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(frm, text="Fisika:").grid(row=2, column=0, sticky="w")
        self.ent_fis = tk.Entry(frm, width=30)
        self.ent_fis.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(frm, text="Inggris:").grid(row=3, column=0, sticky="w")
        self.ent_ing = tk.Entry(frm, width=30)
        self.ent_ing.grid(row=3, column=1, padx=5, pady=5)
        
        # Buttons
        btn_frm = tk.Frame(frm)
        btn_frm.grid(row=4, column=0, columnspan=2, pady=10)
        tk.Button(btn_frm, text="Submit", command=self.submit).pack(side="left", padx=5)
        tk.Button(btn_frm, text="Refresh", command=self.load_data).pack(side="left", padx=5)
        
        # Treeview
        cols = ("id", "nama", "bio", "fis", "ing", "pred")
        self.tree = ttk.Treeview(frm, columns=cols, show="headings", height=10)
        for c, w in zip(cols, [50, 150, 80, 80, 80, 150]):
            self.tree.heading(c, text=c.title())
            self.tree.column(c, width=w, anchor="center" if c != "nama" else "w")
        self.tree.grid(row=5, column=0, columnspan=2, sticky="nsew", padx=5, pady=5)
        
        self.load_data()
    
    def submit(self):
        nama = self.ent_nama.get().strip()
        try:
            bio = int(self.ent_bio.get())
            fis = int(self.ent_fis.get())
            ing = int(self.ent_ing.get())
        except ValueError:
            messagebox.showerror("Error", "Nilai harus angka!")
            return
        if not nama:
            messagebox.showerror("Error", "Nama tidak boleh kosong!")
            return
        
        pred = tentukan_prediksi(bio, fis, ing)
        con = koneksi()
        con.execute("INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas) VALUES (?, ?, ?, ?, ?)", (nama, bio, fis, ing, pred))
        con.commit()
        con.close()
        
        messagebox.showinfo("Sukses", f"Data disimpan. Prediksi: {pred}")
        for e in [self.ent_nama, self.ent_bio, self.ent_fis, self.ent_ing]:
            e.delete(0, tk.END)
        self.load_data()
    
    def load_data(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        con = koneksi()
        rows = con.execute("SELECT * FROM nilai_siswa").fetchall()
        con.close()
        for r in rows:
            self.tree.insert("", tk.END, values=r)

if __name__ == "__main__":
    app = PrediksiFakultas()
    app.mainloop()

    