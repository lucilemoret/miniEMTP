# Demande au Network de construire le systeme d'equation
# Assembler -> Résoudre -> Mettre à jour -> Recommencer
class Simulation:

    def __init__(self, network, solver):

        self.network = network
        self.solver = solver

    def run(self, tmax, dt):
        time = []
        voltages = []
        t = 0

        while t < tmax:

            G, I = self.network.assemble(t, dt)
            
            print("I =")
            print(I)

            print("G =")
            print(G)

            V = self.solver.solve(G, I)
            # print("V =")
            # print(V)

            self.network.update(V, dt)

            time.append(t)

            voltages.append(V.copy())

            t += dt

        return time, voltages