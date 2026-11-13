import sound
import tkinter_ui
import subprocess
import matplotlib.pyplot as plt

#subprocess.Popen('explorer C:\\Users\\User\\Documents', shell=True)

#y_dft = numpy.fft.rfft(sound)
#frequencies = numpy.fft.rfftfreq(len(sound), d=1 / sr)

#soundwave, sr = sound.load_audio(sound.TEST_MUSIC_PATH)
#pyin_f0, voiced_flag, voiced_probs = sound.compute_pyin(soundwave, sr)
"""
# Construct a figure and axes object:

#fig, ax = plt.subplots(nrows=2)
#librosa.display.waveshow(sound, sr=sr, ax=ax[0])
#ax[0].set(title="Time-domain")
#ax[1].plot(frequencies, numpy.abs(y_dft), color="C1")
#ax[1].set(title="Frequency domain",
#          xlabel="Frequency (Hz)",
#         ylabel="Magnitude")





#stft = librosa.stft(sound)

#times = librosa.times_like(pyin_f0)

fig, ax = plt.subplots()
librosa.display.specshow(stft, vscale="dBFS",
                         x_axis="time", y_axis="log", ax=ax)
hl = librosa.display.highlight(ax=ax, alpha=0.8, linewidth=4)
ax.plot(times, pyin_f0, label="pyin f0 estimate", path_effects=hl)
ax.legend(loc="upper right")

#plt.show()

# test frequency-to-pitch display
# clean up the pyin_f0 array by removing NaN values
"""

#pyin_f0_clean = sound.clean_pyin(pyin_f0)

#notes, soundwave, sr = sound.get_fundamental_notes(sound.TEST_MUSIC_PATH)
#print(pyin_f0_clean)
#sound_data = []
#for i in range(len(notes)):
#    sound_data.append([soundwave[i], notes[i]])
#print(sound_data)

tkinter_ui.run()