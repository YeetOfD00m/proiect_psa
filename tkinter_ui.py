from logging import root
from tkinter import *
from tkinter import ttk
import tkinter
from tkinter import filedialog

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (FigureCanvasTkAgg, 
NavigationToolbar2Tk)

import matplotlib.pyplot as plt
import librosa.display

import sound

WIDTH = 960
HEIGHT = 960
background_color = "navyblue"
song_text = None
mid_frm = None
song_is_playing = False

def run():
    root = Tk()
    root.geometry(f"{WIDTH}x{HEIGHT}")
    root.configure(bg=background_color)
    root.title("Proiect PSA")

    # Top frame - song title / splash text
    top_frm = tkinter.Frame(root, bg=background_color, height=160, width=WIDTH - 20)
    top_frm.pack(side=TOP, padx=10, pady=10)

    global song_text
    song_text = ttk.Label(top_frm, text="Select a song", font=("Arial", 40), 
              background=background_color, foreground="white")
    song_text.pack(pady=20)

    # Middle frame - waveform, fundamental note
    global mid_frm
    mid_frm = tkinter.Frame(root, bg=background_color, height=160, width=WIDTH - 20)
    mid_frm.pack(side=TOP, padx=10, pady=10)

    # Button frame - menu options
    bttn_frm = tkinter.Frame(root, bg=background_color, height=60, width=WIDTH - 20)
    bttn_frm.pack(side=TOP, padx=10, pady=10)

    bttn_frm.grid_columnconfigure([0,1,2,3,4], weight=1)

    select_btn = ttk.Button(bttn_frm, text="Select Song", command=select_song).grid(row=0, column=0, padx=10, pady=10)
    play_btn = ttk.Button(bttn_frm, text="Play", command=play_song).grid(row=0, column=1, padx=10, pady=10)
    pause_btn = ttk.Button(bttn_frm, text="Pause", command=pause_song).grid(row=0, column=2, padx=10, pady=10)
    stop_btn = ttk.Button(bttn_frm, text="Stop", command=stop_song).grid(row=0, column=3, padx=10, pady=10)
    quit_btn = ttk.Button(bttn_frm, text="Quit", command=root.destroy).grid(row=0, column=4, padx=10, pady=10)
    root.mainloop()

def set_song_text(text):
    global song_text
    song_text.config(text=text)

def search_in_file_explorer():
    # Open file dialog to select a song
    song_path = filedialog.askopenfilename(filetypes=[("Audio Files", "*.mp3 *.wav")])
    if song_path:
        sound.current_song_path = song_path  # Store the selected song path in sound.py
        path_split = song_path.split('/')
        return path_split[-1], song_path  # Return the file name and the full path
    return None

def select_song():
    song_name, song_path = search_in_file_explorer()
    if song_path:
        set_song_text(song_name)
        print(f"Selected song: {song_path}")
        notes, sound_data, sample_rate = sound.get_fundamental_notes(song_path)
        plot_waveform(sound_data, sample_rate)
        set_fundamental_note_text(notes[0])  # Display the first fundamental note

def plot_waveform(waveform_data, sample_rate):
    # globals
    global mid_frm
    global waveform_canvas

    # the figure that will contain the plot
    fig, ax = plt.subplots(nrows=1)
    librosa.display.waveshow(waveform_data, sr=sample_rate, ax=ax)
    ax.set(title="Time-domain")

    # creating the Tkinter canvas
    # containing the Matplotlib figure
    clear_canvas()  # Clear previous plots
    canvas = FigureCanvasTkAgg(fig, master = mid_frm)  
    canvas.draw()

    # placing the canvas on the Tkinter window
    canvas.get_tk_widget().pack()


def set_fundamental_note_text(note):
    global mid_frm
    note_label = ttk.Label(mid_frm, text=f"Fundamental Note: {note}", font=("Arial", 20), 
              background=background_color, foreground="white")
    note_label.pack(pady=10)

def play_song(): # plays the currently loaded song
    if sound.current_song_path is not None:
        if sound.song_state == sound.SongState.PAUSED:
            sound.unpause_audio()  # Unpause the currently loaded song
        elif sound.song_state == sound.SongState.STOPPED:
            sound.play_audio(sound.current_song_path)  # Play the currently loaded song
    else: # no loaded song, display an error message
        error_message("No song loaded to play.")

def pause_song(): # pauses the currently loaded song
    if sound.current_song_path is not None:
        sound.pause_audio()  # Pause the currently loaded song
    else: # no loaded song, display an error message
        error_message("No song loaded to pause.")

def stop_song(): # stops the currently loaded song
    if sound.current_song_path is not None:
        sound.stop_audio()  # Stop the currently loaded song
    else: # no loaded song, display an error message
        error_message("No song loaded to stop.")

def error_message(message):
    global mid_frm
    for widget in mid_frm.winfo_children():
        if isinstance(widget, ttk.Label):
            widget.destroy()
    error_label = ttk.Label(mid_frm, text=message, font=("Arial", 20), 
                            background=background_color, foreground="white")
    error_label.pack(pady=10)

def clear_canvas():
    global mid_frm
    for widget in mid_frm.winfo_children():
        widget.destroy()
    mid_frm.update()

