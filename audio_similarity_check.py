import soundfile as sf
import scipy.signal as sps
import numpy as np
  
audio1, fs1 = sf.read('audio_file_1.wav')  # Replace 'audio_file_1.wav' with the path to your first audio file
audio2, fs2 = sf.read('audio_file_2.wav')  # Replace 'audio_file_2.wav' with the path to your second audio file
  
if fs1 != fs2:
    # Resample audio2 to match the sample rate of audio1
    audio2 = sps.resample(audio2, int(len(audio2) * (fs1 / fs2)))

correlation = np.correlate(audio1, audio2, mode='full')


   import matplotlib.pyplot as plt

plt.plot(correlation)
plt.title('Correlation between Audio Files')
plt.xlabel('Sample')
plt.ylabel('Correlation')
plt.show()