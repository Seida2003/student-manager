import tkinter as tk
from tkinter import messagebox
import csv

# ------------------ FUNKCIJE ------------------

def add_student():
    ime = entry_ime.get()
    prezime = entry_prezime.get()
    godine = entry_godine.get()

    if ime and prezime and godine:
        with open("data.csv", "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([ime, prezime, godine])
        messagebox.showinfo("Uspjeh", "Student dodat!")
    else:
        messagebox.showerror("Greška", "Popuni sva polja!")

def show_students():
    listbox.delete(0, tk.END)
    with open("data.csv", "r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            listbox.insert(tk.END, row)

def delete_student():
    selected = listbox.curselection()
    if not selected:
        return

    index = selected[0]

    with open("data.csv", "r") as f:
        rows = list(csv.reader(f))

    header = rows[0]
    data = rows[1:]

    data.pop(index)

    with open("data.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(data)

    show_students()

def update_student():
    selected = listbox.curselection()
    if not selected:
        return

    index = selected[0]

    ime = entry_ime.get()
    prezime = entry_prezime.get()
    godine = entry_godine.get()

    with open("data.csv", "r") as f:
        rows = list(csv.reader(f))

    header = rows[0]
    data = rows[1:]

    data[index] = [ime, prezime, godine]

    with open("data.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(data)

    show_students()

# ------------------ GUI ------------------

root = tk.Tk()
root.title("Student Manager")

# Labels
tk.Label(root, text="Ime").grid(row=0, column=0)
tk.Label(root, text="Prezime").grid(row=1, column=0)
tk.Label(root, text="Godine").grid(row=2, column=0)

# Entry fields
entry_ime = tk.Entry(root)
entry_prezime = tk.Entry(root)
entry_godine = tk.Entry(root)

entry_ime.grid(row=0, column=1)
entry_prezime.grid(row=1, column=1)
entry_godine.grid(row=2, column=1)

# Buttons
tk.Button(root, text="Dodaj", command=add_student).grid(row=3, column=0)
tk.Button(root, text="Prikaži", command=show_students).grid(row=3, column=1)
tk.Button(root, text="Obriši", command=delete_student).grid(row=4, column=0)
tk.Button(root, text="Ažuriraj", command=update_student).grid(row=4, column=1)

# Listbox
listbox = tk.Listbox(root, width=40)
listbox.grid(row=5, column=0, columnspan=2)

root.mainloop()
