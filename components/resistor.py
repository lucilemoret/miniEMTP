from .component import Component

class Resistor(Component):

    def __init__(self, n1, n2, R):

        self.n1 = n1
        self.n2 = n2
        self.R = R
        self.mna_index = 0
        self.nb_unknowns = 0
 
    def stamp(self, G, I, t, dt):

        g = 1/self.R

        # print("gr =")
        # print(g)

        if self.n1 != 0:
            i = self.n1-1
            G[i,i] += g

        if self.n2 != 0:
            j = self.n2-1
            G[j,j] += g

        if  self.n1 != 0 and self.n2 != 0:
            G[i,j] -= g
            G[j,i] -= g
            
