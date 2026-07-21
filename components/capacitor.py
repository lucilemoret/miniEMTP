from .component import Component

# Convention :
# v = V(n1) - V(n2)
# i > 0 : courant de n1 vers n2
#
# Le modèle compagnon est :
# i = g*v + hist
#
# avec
# hist = i_prev + g*v_prev

class Capacitor(Component):

    def __init__(self, n1, n2, C, v0 = 0.0):

        self.n1 = n1
        self.n2 = n2
        self.C = C
        self.mna_index = 0
        self.nb_unknowns = 0

        self.v_prev = v0
        self.i_prev = 0

    def stamp(self, G, I, t, dt ):

        g = 2*self.C/dt

        hist = (self.i_prev + g*self.v_prev)
        # hist = self.i_prev

        if self.n1 != 0:
            i = self.n1-1
            G[i,i] += g
            I[i] += hist

        if self.n2 != 0:
            j = self.n2-1
            G[j,j] += g
            I[j] -= hist

        if self.n1 != 0 and self.n2 != 0:
            G[i,j] -= g
            G[j,i] -= g

        # print("----------------")
        # print("v_prev =", self.v_prev)
        # print("i_hist =", i_hist)


    def update(self, V, dt):

        vn1 = 0 if self.n1 == 0 else V[self.n1-1]
        vn2 = 0 if self.n2 == 0 else V[self.n2-1]

        v = vn1 - vn2

        g = 2*self.C/dt

        i = g*(v - self.v_prev) - self.i_prev
        #  i = g*v + (-(self.i_prev + g*self.v_prev))

        self.v_prev = v
        self.i_prev = i

    def voltage(self):
        return self.v_prev

    def current(self):
        return self.i_prev