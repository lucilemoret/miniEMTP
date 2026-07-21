# contient tous les composants
# met a jour les composants apres le solver
import numpy as np

class Network:

    def __init__(self, n):
        self.n = n
        self.nb_voltage_sources = 0
        self.components = []
        self.fixed = {}          # nœud -> tension


    # Add component

    def add(self, component):

        if component.nb_unknowns:

            component.mna_index = self.n + self.nb_voltage_sources
            self.nb_voltage_sources += 1

        self.components.append(component)
                

    # Create matrix
    def assemble(self, t, dt):

        size = self.n + self.nb_voltage_sources

        G = np.zeros((size,size))
        I = np.zeros(size)
        
        for c in self.components:
            c.stamp(G, I, t, dt)
       
        return G, I
    
    def update(self, V, dt):

        for c in self.components:
            c.update(V, dt)