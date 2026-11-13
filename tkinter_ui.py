from tkinter import *
from tkinter import ttk

def run():
    root = Tk()
    root.geometry("640x480")
    root.title("Proiect PSA")
    frm = ttk.Frame(root, padding=10)
    frm.grid()
    frm.grid_columnconfigure(0, weight=1)
    frm.grid_columnconfigure(1, weight=1)
    frm.grid_rowconfigure(0, weight=1)
    ttk.Label(frm, text="Hello World!").grid(column=0, row=0)
    ttk.Button(frm, text="Quit", command=root.destroy).grid(column=1, row=0)
    root.mainloop()
