from .component import Component
import numpy as np

class DCVoltageSource(Component):

    def __init__(self, n1, n2, Vs):

        self.n1 = n1
        self.n2 = n2
        self.V = Vs
        self.mna_index = 0
        self.nb_unknowns = 1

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

        I[k] += self.V

