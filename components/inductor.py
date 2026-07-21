from .component import Component

class Inductor(Component):

    def __init__(self,n1,n2,L):

        self.n1 = n1
        self.n2 = n2
        self.L = L
        self.mna_index = 0
        self.nb_unknowns = 0

        self.v_prev = 0
        self.i_prev = 0

    def stamp(self, G, I, t, dt):

        g = dt/(2*self.L)

        hist = self.i_prev + g*self.v_prev

        if self.n1!=0:
            i = self.n1-1
            G[i,i] += g
            I[i] -= hist

        if self.n2!=0:
            j = self.n2-1
            G[j,j] += g
            I[j] += hist

        if self.n1!=0 and self.n2!=0:

            G[i,j] -= g
            G[j,i] -= g

    def update(self,V,dt):

        vn1 = 0 if self.n1 == 0 else V[self.n1-1]
        vn2 = 0 if self.n2 == 0 else V[self.n2-1]

        v = vn1 - vn2

        g = dt/(2*self.L)

        i = g*(v + self.v_prev) + self.i_prev

        self.v_prev = v
        self.i_prev = i