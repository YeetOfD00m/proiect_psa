from ast import Lambda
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
notes_label = None
message_frm = None
message_label = None

notes = None
sound_data = None
sample_rate = None
current_note_index = 0 # tracks the progress in f.note display in between pauses and resumes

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

    # Middle frame - waveform, song state
    global mid_frm
    mid_frm = tkinter.Frame(root, bg=background_color, height=160, width=WIDTH - 20)
    mid_frm.pack(side=TOP, padx=10, pady=10)
    global notes_label
    notes_label = ttk.Label(mid_frm, text="", font=("Arial", 20), 
              background=background_color, foreground="white")
    notes_label.pack()

    # Message frame - error messages, fundamental note
    global message_frm
    message_frm = tkinter.Frame(root, bg=background_color, height=160, width=WIDTH - 20)
    message_frm.pack(side=TOP, padx=10, pady=10)
    global message_label
    message_label = ttk.Label(message_frm, text="No song selected", font=("Arial", 20), 
              background=background_color, foreground="white")
    message_label.pack(pady=10)

    # Button frame - menu options
    bttn_frm = tkinter.Frame(root, bg=background_color, height=60, width=WIDTH - 20)
    bttn_frm.pack(side=TOP, padx=10, pady=10)

    bttn_frm.grid_columnconfigure([0,1,2,3,4], weight=1)

    select_btn = ttk.Button(bttn_frm, text="Select Song", command=select_song).grid(row=0, column=0, padx=10, pady=10)
    play_btn = ttk.Button(bttn_frm, text="Play", command=play_song).grid(row=0, column=1, padx=10, pady=10)
    pause_btn = ttk.Button(bttn_frm, text="Pause", command=pause_song).grid(row=0, column=2, padx=10, pady=10)
    stop_btn = ttk.Button(bttn_frm, text="Stop", command=stop_song).grid(row=0, column=3, padx=10, pady=10)
    quit_btn = ttk.Button(bttn_frm, text="Quit", command=lambda: 
                          [sound.stop_audio(), root.destroy()]).grid(row=0, column=4, padx=10, pady=10)
    
    root.mainloop()

def set_song_text(text):
    global song_text
    song_text.config(text=text)

def set_song_state(text):
    global message_label
    message_label.config(text=text)

def set_fundamental_note_text(note):
    global notes_label
    global mid_frm
    if notes_label != None:
        notes_label.config(text=f"Fundamental Note: {note}")
    else:
        notes_label = ttk.Label(mid_frm, text=f"Fundamental Note: {note}", font=("Arial", 20), 
                      background=background_color, foreground="white")
        notes_label.pack()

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
        global notes, sound_data, sample_rate
        notes, sound_data, sample_rate = sound.get_fundamental_notes(song_path)
        plot_waveform(sound_data, sample_rate)
        set_song_state("Song loaded successfully")
        set_fundamental_note_text(notes[0])  # Display the first fundamental note
        sound.stop_audio() # In case a song was playing already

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

def play_song(): # plays the currently loaded song
    if sound.current_song_path is not None:
        if sound.song_state == sound.SongState.PAUSED:
            sound.unpause_audio()  # Unpause the currently loaded song
        elif sound.song_state == sound.SongState.STOPPED:
            sound.play_audio(sound.current_song_path)  # Play the currently loaded song
        set_song_state("Playing")
        display_fundamental_notes(current_note_index)
    else: # no loaded song, display an error message
        set_song_state("No song loaded to play.")

def pause_song(): # pauses the currently loaded song
    if sound.current_song_path is not None:
        sound.pause_audio()  # Pause the currently loaded song
        set_song_state("Paused")
    else: # no loaded song, display an error message
        set_song_state("No song loaded to pause")

def stop_song(): # stops the currently loaded song
    if sound.current_song_path is not None:
        sound.stop_audio()  # Stop the currently loaded song
        set_song_state("No song playing")
    else: # no loaded song, display an error message
        set_song_state("No song loaded to stop")

def clear_canvas():
    global mid_frm
    global notes_label
    for widget in mid_frm.winfo_children():
        widget.destroy()
    mid_frm.update()
    notes_label = None

def display_fundamental_notes(begin_index=0):
    refresh_rate = 1000
    interrupted = False
    interval = sample_rate // refresh_rate  # Calculate the interval based on the sample rate and refresh rate
    print(f"Notes length: {len(notes)}, Interval: {interval}, Begin index: {begin_index}")
    for i in range(begin_index, len(notes), interval):
        if sound.song_state != sound.SongState.PLAYING:
            interrupted = True
            break  # Stop updating if the song is not playing
        current_note_index = i  # Update the current note index
        current_note = notes[i]
        set_fundamental_note_text(current_note)
        mid_frm.update()
        # for whatever reason the pyin_f0 array is about 1/510 the length of the waveform array
        # so we have to compensate
        # wait 1/refresh_rate * 510 (pyin_f0 compensation) * 1000 (to ms)
        mid_frm.after(510000//refresh_rate)  # Wait for the specified refresh rate before updating the note
    if not interrupted:
        current_note_index = 0  # Reset the current note index for the next play
        sound.stop_audio()  # Stop the audio when the song finishes
        set_song_state("Song finished")  # Display a message when the song finishes