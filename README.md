# miniEMTP
Basic electronic simulation 

The code is based on Dommel's work on Electro-Magnetic Transient Program

Basics components are available : resitor, inductor, capacitor, DC and sine voltage source. 

It uses nodal analysis and companion model with trapezoidal integration 

Circuit is created by user in main.py. Network.py constructs the matrix for each time step and solver.py resolve the matrix equation GX = I. In simulation.py the sequence is : for each steps, network build the matrix, solver resolve it and return voltages, network update components value. 




An environement was created with mini conda. To activate the environement : 
conda env create -f environment.yml
conda activate circuits_sim
python main.py
