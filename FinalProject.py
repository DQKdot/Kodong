import tkinter as tk
import os
import re

root = tk.Tk()
root.geometry("1200x500")

nama_file = tk.Label(root, text='Nama File :', font=('calibre', 10, 'bold'))
Textnama_file = tk.Entry(root, font=('calibre', 10, 'normal'))

textisi_file = tk.Label(root, text='Teks :', font=('calibre', 10, 'bold'))
Texttextisi_file = tk.Text(root,  font=('calibre', 10, 'normal'))

tampilantext_file = tk.Label(root, text='Tampilan Isi File :', font=('calibre', 10, 'bold'))
Texttexttampilan_file = tk.Text(root,  font=('calibre', 10, 'normal'))

CariText_file = tk.Label(root, text='Text Yang Dicari :', font=('calibre', 10, 'bold'))
TextCariText_file = tk.Entry(root, font=('calibre', 10, 'normal'))

PerbaruiText_file = tk.Label(root, text='Text Pegganti :', font=('calibre', 10, 'bold'))
TextPerbaruiText_file = tk.Entry(root, font=('calibre', 10, 'normal'))

HapusText_file = tk.Label(root, text='Nama File Yang Akan Dihapus :', font=('calibre', 10, 'bold'))
TextHapusText_file = tk.Entry(root, font=('calibre', 10, 'normal'))


def Buat_File():
    datanama = Textnama_file.get() + ".txt"
    with open(datanama, "w") as f:
        f.write(f"{Texttextisi_file.get("1.0", tk.END).strip()}")

def Tambah_File():
    datanama = Textnama_file.get() + ".txt"
    with open(datanama, "a") as f:
        f.write(f"\n{Texttextisi_file.get("1.0", tk.END).strip()}")

def Baca_File():
    datamama = Textnama_file.get() + ".txt"
    with open(datamama, "r") as f:
        data = f.readlines()
    Texttexttampilan_file.delete("1.0", tk.END)
    for index, line in enumerate(data):
        Texttexttampilan_file.insert(tk.END, line)

def PerbaruiText_File():
    datanama = Textnama_file.get() + ".txt"
    datakatacari = TextCariText_file.get()
    datakataganti = TextPerbaruiText_file.get()

    with open(datanama, 'r+') as f:
        content = f.read()
        words = content.split()

        for word in words:
            if word == datakatacari:
                 content = re.sub(datakatacari, datakataganti, content)

            f.seek(0)
            f.write(content)
            f.truncate() 

def Hapus_File():
    datanamafileh = TextHapusText_file.get() + ".txt"
    os.remove(datanamafileh)

TombolBuat = tk.Button(
    root,
    bd=5,
    text="Buat File",
    font=("calibre",15,"bold"),
    command=Buat_File
)

TombolTambah = tk.Button(
    root,
    bd=5,
    text="Tambah Text",
    font=("calibre",15,"bold"),
    command=Tambah_File
)

TombolBaca = tk.Button(
    root,
    bd=5,
    text="Baca File",
    font=("calibre",15, "bold"),
    command=Baca_File
)

TombolPerbarui = tk.Button(
    root,
    bd=5,
    text="Perbarui Text",
    font=("calibre", 15, "bold"),
    command=PerbaruiText_File
)

TombolHapus = tk.Button(
    root,
    bd=5,
    text="Hapus File",
    font=("calibre", 6, "bold"),
    command=Hapus_File
)

nama_file.place(x=10,y=10,height=20)
Textnama_file.place(x=100,y=10,height=20,width=200)

textisi_file.place(x=10, y=30,height=20)
Texttextisi_file.place(x=10,y=60,height=200,width=400)

tampilantext_file.place(x=580,y=30,height=20)
Texttexttampilan_file.place(x=580,y=60,height=200,width=400)

CariText_file.place(x=10,y=300,height=20)
TextCariText_file.place(x=150,y=300,width=260,height=20)

PerbaruiText_file.place(x=10,y=330,height=20)
TextPerbaruiText_file.place(x=150,y=330,width=260,height=20)

HapusText_file.place(x=10,y=360,height=20)
TextHapusText_file.place(x=220,y=360,width=190,height=20)

TombolBuat.place(x=420,y=60)
TombolTambah.place(x=420,y=120)
TombolBaca.place(x=1000,y=60)
TombolPerbarui.place(x=420,y=300)
TombolHapus.place(x=420,y=360)

root.mainloop()