import numpy as np
from .component import Component

class SineVoltageSource(Component):

    def __init__(self,
                 n1,
                 n2,
                 amplitude,
                 frequency,
                 phase=0,
                 offset=0):

        self.n1 = n1
        self.n2 = n2

        self.A = amplitude
        self.f = frequency
        self.phase = phase
        self.offset = offset

        self.nb_unknowns = 1
        self.mna_index = 0

    def stamp(self, G, I, t, dt):

        k = self.mna_index 

        if self.n1!=0:
            i = self.n1 -1

            G[i,k] += 1
            G[k,i] += 1
            
          
        if self.n2 != 0:

            j = self.n2-1

            G[j,k] -= 1
            G[k,j] -= 1
        Vs = self.offset + self.A*np.sin(
        2*np.pi*self.f*t + self.phase)
        I[k] += Vs

