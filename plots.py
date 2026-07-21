import matplotlib.pyplot as plt

class plots:

    def __init__(self, nodes):
        self.n = nodes

    def run(self, t, voltages) : 
        fig, ax = plt.subplots(self.n, 1)
        for i in self.n: 

        # V1 = [v[0] for v in voltages]
        # V2 = [v[1] for v in voltages]
        # V3 = [v[2] for v in voltages]

            ax[0].plot(t, [v[i] for v in voltages])
            ax[0].set_xlabel("Time (s)")
            ax[0].set_ylabel("Tension source (V)")
           
        
        # Optimise l'espacement entre les sous-graphiques
        plt.tight_layout() 

        plt.show()

