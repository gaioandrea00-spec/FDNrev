import numpy as np
import scipy
import os
import soundfile as sf #library for reading and writing audio files as numpy arrays
import matplotlib.pyplot as plt
from base_classes import AudioEffect, EffectChain 
from fx_reverb import   Reverb
from t60 import compute_t60


############################################################################################################
os.system('cls' if os.name == 'nt' else 'clear')
#print("os.name =", os.name)
# Take the filename of the current script, convert it to an absolute path, extract the directory of that path
#   and then change into that directory
abspath = os.path.abspath(__file__)
dname = os.path.dirname(abspath)
os.chdir(dname)
print("Current Working Directory: ", dname)
filename_input = 'input_audio.wav'
filename_output = 'output_audio.wav'
input_audio, original_sampling_rate = sf.read(filename_input)
print("sampling rate input audio:", original_sampling_rate)
print("input audio type: ", type(input_audio), "size: ", input_audio.shape)
# Ensure stereo (2D) output, converting mono if needed
if len(input_audio.shape) == 1:
    input_audio = np.column_stack((input_audio, input_audio))


#################################################################################



#################################################################################
#################################################################################
# Select effects and create a class EffectChain
chain = EffectChain(sample_rate=original_sampling_rate)
# Add audio reverb to the chain
chain.add_effect(Reverb(reverb_size=0.5, reverb_feedback=0.9, reverb_damp=1, reverb_mix=1, reverb_gain=0.25))


#################################################################################
# Process the input audio through the chain of effects
output_audio = chain.process(input_audio)
#chain[0].gain_linear = 0.1  # To modify the parameters
print("output audio type: ", type(output_audio), "size: ", output_audio.shape)
sf.write(filename_output, output_audio, original_sampling_rate)
#################################################################################
#################################################################################
 
Fs=original_sampling_rate

plot_impulse_response = True   # True or False
#######################################################################################################
#--------- Plot the Impulse Response
if plot_impulse_response:

    
    x_impulse = np.zeros((100000,))
    x_impulse[0] = 1

    y_impulse = chain.process(x_impulse)  # your system under test
    

    # ----- 2. Compute frequency responses -----
    # rfft = FFT for real signals (keeps only positive freqs)
    X = np.fft.rfft(x_impulse)
    Y = np.fft.rfft(y_impulse)  
    f = np.fft.rfftfreq(len(x_impulse), 1 / Fs)
    # Convert magnitude to dB (add epsilon to avoid log(0))
    eps = 1e-12
    X_db = 20 * np.log10(np.maximum(np.abs(X), eps))
    Y_db = 20 * np.log10(np.maximum(np.abs(Y), eps))
    # ----- 3. Plot time-domain and frequency-domain -----
    fig, axes = plt.subplots(2, 1, figsize=(10, 6))
    fig.suptitle("Impulse Response and Frequency Response", fontsize=14)
    # --- Time domain ---
    axes[0].plot(x_impulse, 'b-', linewidth=1.5, label="Input")
    axes[0].plot(y_impulse, 'r-', linewidth=1.2, label="Output")
    axes[0].set_title("Impulse Response (Time Domain)")
    axes[0].set_xlabel("Sample Index")
    axes[0].set_ylabel("Amplitude")
    axes[0].grid(True)
    axes[0].legend()
    # --- Frequency domain ---
    axes[1].semilogx(f, X_db, 'b--', linewidth=1.2, label="Input (|X(f)|)")
    axes[1].semilogx(f, Y_db, 'r-', linewidth=1.5, label="Output (|Y(f)|)")
    axes[1].set_title("Frequency Response (Magnitude)")
    axes[1].set_xlabel("Frequency [Hz]")
    axes[1].set_ylabel("Magnitude [dB]")
    axes[1].grid(True, which='both', linestyle='--', alpha=0.7)
    axes[1].legend()
    axes[1].set_xlim([20, Fs/2])  # focus on audible range if audio
    plt.tight_layout()


 #Compute t30
T30, T60_est= compute_t60(y_impulse, Fs)
print(f"T30 (da -5 a -35 dB): {T30:.3f} sec")

plt.show()

