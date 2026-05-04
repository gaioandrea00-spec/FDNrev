import numpy as np
from base_classes import AudioEffect
from fx_delay import Delay
import math 

#################################################################################
# Create the class Reverb effect which is a derived class of the AudioEffect class
class Reverb(AudioEffect):
    def __init__(self, reverb_size=0.1, reverb_feedback=0.8, reverb_damp=0, reverb_gain=0.25, reverb_mix=1, sample_rate=44100):
        super().__init__(sample_rate)
        
        self.size = reverb_size
        self.feedback = reverb_feedback
        self.damp = reverb_damp
        self.gain = reverb_gain
        self.mix = reverb_mix 
        self.sr = sample_rate

        # Delay lenghts 
        self.bases = np.array([4217, 4421, 4637, 4871, 5113, 5381, 5659, 5953, 6271, 6607, 6959, 7321, 7703, 8101, 8513, 8933])
        self.delay_lengths = np.maximum((self.bases * self.size).astype(int), 1) #Length in samples

        self.delays = [Delay(44100) for _ in range(16)]
        self.h = np.zeros(16) #Buffers delay


        # Init for the LPFs
        self.lpf = np.zeros(16) #Buffers lpf
        self.spread = np.array([0.8, 0.83, 0.88, 0.9, 0.93, 0.95, 0.98, 1.0, 1.12, 1.14, 1.17, 1.19, 1.21, 1.25, 1.27, 1.3])

        cut_scuro = 1000
        cut_chiaro = 15000

        cut_scuro_array = cut_scuro * self.spread
        cut_chiaro_array = cut_chiaro * self.spread

        # log interpolation
        cutoff = np.exp((1 - self.damp) * np.log(cut_scuro_array) + self.damp * np.log(cut_chiaro_array))

        # LPF one-pole coefficients g
        self.g_lpf = 1.0 - np.exp(-2.0 * math.pi * cutoff / self.sr)
    
    def reset(self):
        #cleaning all buffers for next iteration
        self.lpf = np.zeros(16)
        for delay in self.delays:
            delay.buffer = np.zeros(delay.size)
        

    def hadamard16(self, y):
        g = 0.25

        a1,a2,a3,a4 = y[0]+y[1], y[0]-y[1], y[2]+y[3], y[2]-y[3]
        a5,a6,a7,a8 = y[4]+y[5], y[4]-y[5], y[6]+y[7], y[6]-y[7]
        a9,a10,a11,a12 = y[8]+y[9], y[8]-y[9], y[10]+y[11], y[10]-y[11]
        a13,a14,a15,a16 = y[12]+y[13], y[12]-y[13], y[14]+y[15], y[14]-y[15]

        b1,b2,b3,b4 = a1+a3, a2+a4, a1-a3, a2-a4
        b5,b6,b7,b8 = a5+a7, a6+a8, a5-a7, a6-a8
        b9,b10,b11,b12 = a9+a11, a10+a12, a9-a11, a10-a12
        b13,b14,b15,b16 = a13+a15, a14+a16, a13-a15, a14-a16

        c1,c2,c3,c4 = b1+b5, b2+b6, b3+b7, b4+b8
        c5,c6,c7,c8 = b1-b5, b2-b6, b3-b7, b4-b8
        c9,c10,c11,c12 = b9+b13, b10+b14, b11+b15, b12+b16
        c13,c14,c15,c16 = b9-b13, b10-b14, b11-b15, b12-b16

        return g * np.array([c1+c9, c2+c10, c3+c11, c4+c12,c5+c13, c6+c14, c7+c15, c8+c16, c1-c9, c2-c10, c3-c11, c4-c12, c5-c13, c6-c14, c7-c15, c8-c16])
    
    def process_sample(self, x):

        #Delay network 
        y = np.array([
            self.delays[i].process(self.h[i], self.delay_lengths[i])
            for i in range(16)
        ])

        #Feedback matrix
        fb = self.feedback * self.hadamard16(y)

        #LPFs
        self.lpf += self.g_lpf * (fb - self.lpf)

        #compute next state for the next iteration
        self.h = self.gain * x + self.lpf

        return np.sum(y)




    def _process(self, audio):
        # from stereo to mono
        if len(audio.shape) == 2:
            audio = np.mean(audio, axis=1)
        
        # Process every sample
        out = np.zeros_like(audio)
        for n in range(len(audio)):
            out[n] = self.process_sample(audio[n])

        self.reset()
        
    
        return  self.mix**2 * out

#################################################################################