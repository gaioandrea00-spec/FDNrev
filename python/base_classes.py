

#################################################################################
# Create a Base Class for all audio effects
class AudioEffect:
    def __init__(self, sample_rate=44100):
        self.sample_rate = sample_rate
        self.enabled = True   # By default, when an object is created the AudioEffect is enabled

    def enable(self):
        self.enabled = True     # Effect on

    def disable(self):
        self.enabled = False     # Effect off

    def process(self, samples):
        #Process audio samples
        if not self.enabled:
            return samples
        return self._process(samples)
    
    def _process(self, samples):
        return samples     # Effect-specific processing (override this in the specific effect)
################################################################################# 
    
        


#################################################################################
class EffectChain:
    def __init__(self, sample_rate=44100):
        self.effects = []    # The list of effects of the chain is initialized to an empty list
        self.sample_rate = sample_rate
    
    def add_effect(self, effect):
        #Add an effect to the chain
        if not isinstance(effect, AudioEffect):
            raise ValueError("Effect must be an instance of AudioEffect")
        effect.sample_rate = self.sample_rate  # Each effects added to the chain takes the sample_rate from the Class EffectChain
        self.effects.append(effect)
        return self
    
    def remove_effect(self, index):
        #Remove effect at given index
        if 0 <= index < len(self.effects):
            del self.effects[index]
        return self
    
    def process(self, samples):
        #Process audio through all effects in the chain
        for effect in self.effects:
            samples = effect.process(samples)
        return samples
#################################################################################
    