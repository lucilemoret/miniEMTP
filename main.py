from components.resistor import Resistor
from components.capacitor import Capacitor
from components.dcvoltagesource import DCVoltageSource
from components.sinevoltagesource import SineVoltageSource
from components.inductor import Inductor

from network import Network
from solver import Solver
from simulation import Simulation

import matplotlib.pyplot as plt

# Creer le circuit

#     Vs = 10V

# (1) o
#       |
#       R = 1k
#       |
# (2) o------ 
#       |
#       C = 100µF
#       |
# (3) o------ 
#       |
#       L = 100µH
#       |
# (0) GND

network = Network(3)   # nonbre de noeuds sans masse

network.add(Resistor(1, 2, 10))
# network.add(Resistor(2, 0, 3000))
network.add(Capacitor(2, 3, 20e-6, v0 = 0))
network.add(Inductor(3, 0, 0.3))

# source imposée
# network.add(DCVoltageSource(1, 0, 10))
network.add(SineVoltageSource(1, 0, 10, 65))

solver = Solver()
sim = Simulation(network, solver)

t, voltages = sim.run(0.1, 1e-4)

# TODO : Class pour plot, tracer V1-V2
V1 = [v[0] for v in voltages]
V2 = [v[1] for v in voltages]
V3 = [v[2] for v in voltages]

fig1, ax1 = plt.subplots(3, 1)
ax1[0].plot(t, V1)
ax1[0].set_xlabel("Time (s)")
ax1[0].set_ylabel("Tension source (V)")
ax1[1].plot(t, V2)
ax1[1].set_xlabel("Time (s)")
ax1[1].set_ylabel("Tension V2 (V)")
ax1[2].plot(t, V3)
ax1[2].set_xlabel("Time (s)")
ax1[2].set_ylabel("Tension inductance (V)")


# Optimise l'espacement entre les sous-graphiques
plt.tight_layout() 

plt.show()
