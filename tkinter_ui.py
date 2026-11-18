from logging import root
from tkinter import *
from tkinter import ttk
import tkinter
from tkinter import filedialog

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (FigureCanvasTkAgg, 
NavigationToolbar2Tk)

background_color = "navyblue"
song_text = None


def run():
    root = Tk()
    root.geometry("640x480")
    root.configure(bg=background_color)
    root.title("Proiect PSA")

    # Top frame - song title / splash text
    top_frm = tkinter.Frame(root, bg=background_color, height=160, width=640)
    top_frm.pack(side=TOP, padx=10, pady=10)

    global song_text
    song_text = ttk.Label(top_frm, text="Select a song", font=("Arial", 40), 
              background=background_color, foreground="white")
    song_text.pack(pady=20)

    # Middle frame - waveform, fundamental note
    mid_frm = tkinter.Frame(root, bg=background_color, height=160, width=620)
    mid_frm.pack(side=TOP, padx=10, pady=10)

    # Button frame - menu options
    bttn_frm = tkinter.Frame(root, bg=background_color, height=60, width=620)
    bttn_frm.pack(side=TOP, padx=10, pady=10)

    bttn_frm.grid_columnconfigure([0,1,2,3,4], weight=1)

    select_btn = ttk.Button(bttn_frm, text="Select Song", command=select_song).grid(row=0, column=0, padx=10, pady=10)
    play_btn = ttk.Button(bttn_frm, text="Play").grid(row=0, column=1, padx=10, pady=10)
    pause_btn = ttk.Button(bttn_frm, text="Pause").grid(row=0, column=2, padx=10, pady=10)
    quit_btn = ttk.Button(bttn_frm, text="Quit", command=root.destroy).grid(row=0, column=3, padx=10, pady=10)
    root.mainloop()

def set_song_text(text):
    global song_text
    song_text.config(text=text)

def search_in_file_explorer():
    # Open file dialog to select a song
    song_path = filedialog.askopenfilename(filetypes=[("Audio Files", "*.mp3 *.wav")])
    if song_path:
        path_split = song_path.split('/')
        return path_split[-1]  # Return only the file name
    return None

def select_song():
    song_path = search_in_file_explorer()
    if song_path:
        set_song_text(song_path)
        # Here you can add code to load and play the selected song
