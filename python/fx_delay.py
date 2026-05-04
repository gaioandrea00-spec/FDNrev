import numpy as np

#################################################################################
class Delay:
    def __init__(self, max_length):
        self.buffer = np.zeros(max_length)
        self.idx = 0
        self.size = max_length

    def process(self, x, delay):
        
        read_idx = (self.idx - delay) % self.size
        y = self.buffer[read_idx]
        
        self.buffer[self.idx] = x
        self.idx = (self.idx + 1) % self.size

        return y

#################################################################################