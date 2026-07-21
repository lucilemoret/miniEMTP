# Resout GX = I et retourne les tensions a Network

import numpy as np

class Solver:

    def solve(self,G,I):

        return np.linalg.solve(G,I)
    
    # plus tard scipy.parse, SuperLU, UMFPACK