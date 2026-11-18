import enum

import librosa
import numpy
import pygame

TEST_MUSIC_PATH = 'E:\\Users\\Suseranul\\Downloads\\(3DS Music) Find Mii II - Title.mp3'
SAMPLE_RATE = 44100

class SongState(enum.Enum):
    STOPPED = 0
    PLAYING = 1
    PAUSED = 2

current_song = None
current_song_path = None
song_state = SongState.STOPPED


def load_audio(file_path, sample_rate=SAMPLE_RATE):
    sound, sr = librosa.load(file_path, sr=sample_rate)
    return sound, sr


def compute_pyin(sound, sr):
    pyin_f0, voiced_flag, voiced_probs = librosa.pyin(y=sound, sr=sr, fmin=45, fmax=20000)
    return pyin_f0, voiced_flag, voiced_probs

def clean_pyin(pyin_f0): # replace NaN values with the last known not-NaN value in the array
    last_known_freq = 0
    for i in range(len(pyin_f0)):
        if numpy.isnan(pyin_f0[i]):
            if last_known_freq != 0: # skip if last_known_freq is still 0, meaning we haven't found a valid frequency yet
                pyin_f0[i] = last_known_freq
        else:
            if last_known_freq == 0: # first valid frequency found
                for j in range(i, -1, -1): # backfill the frequencies
                    if numpy.isnan(pyin_f0[j]):
                        pyin_f0[j] = pyin_f0[i]
            last_known_freq = pyin_f0[i] # set last known frequency to new value
    return pyin_f0

def hz_to_notes(pyin_f0_clean):
    notes = librosa.hz_to_note(pyin_f0_clean)
    return notes

# combine everything into a function with a single input parameter for the file path
# and the fundamental note data as output
def get_fundamental_notes(file_path, sample_rate=SAMPLE_RATE):
    sound, sr = load_audio(file_path, sample_rate)
    print(f"Sound length: {len(sound)}, Sample rate: {sr}")
    pyin_f0, voiced_flag, voiced_probs = compute_pyin(sound, sr)
    print(f"pyin_f0 length: {len(pyin_f0)}")
    pyin_f0_clean = clean_pyin(pyin_f0)
    print(f"pyin_f0_clean length: {len(pyin_f0_clean)}")
    notes = hz_to_notes(pyin_f0_clean)
    print(f"notes length: {len(notes)}")
    # the soundwave itself for plotting, the fundamental notes and the sample rate for refreshing values on the app
    return notes, sound, sr   

def play_audio(file_path):
    pygame.mixer.init()  # Initialize the mixer module

    global current_song
    current_song = pygame.mixer.Sound(file_path)
    current_song.play()
    global song_state
    song_state = SongState.PLAYING  # Update the song state to PLAYING

def pause_audio():
    pygame.mixer.pause()  # Pause the current song if it's playing
    global song_state
    song_state = SongState.PAUSED  # Update the song state to PAUSED

def unpause_audio():
    pygame.mixer.unpause()  # Unpause the current song if it's paused
    global song_state
    song_state = SongState.PLAYING  # Update the song state to PLAYING

def stop_audio():
    global current_song
    if current_song is not None:
        current_song.stop()  # Stop the current song if it's playing
    global song_state
    song_state = SongState.STOPPED  # Update the song state to STOPPED