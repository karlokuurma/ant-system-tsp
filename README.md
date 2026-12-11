# ant-system-tsp
Ant System implementation in Python. Written as part of a [bachelor's thesis](https://urn.fi/URN:NBN:fi:tuni-202506036574).

## Project structure
`ant_system_plain.py` plain Python implementation.

`ant_system_plot.py` plotting version of the implementation.

`plotter.py` plotter module for the plotting version.

`instances/` for .tsp problem instances.

## Requirements
-   NumPy
-   NetworkX
-   tsplib95
-   Matplotlib (plotting version)

To install dependencies:
````bash
pip install -r requirements.txt
````

## Usage
Place .tsp instances in the `instances/` directory.
Run either:
```bash
python ant_system_plain.py
```
```bash
python ant_system_plot.py
```
The plotting version adds tour animation and/or convergence visualization.

To run `ant_system_plain.py` first set problem path:
```python
problem = tsplib95.load("instances/problem.tsp")
```

## Configuration
Algorithm parameters can be adjusted in the algorithm files:
```python
initial_pheromone = 0.1               
num_ants = 50                
evaporation_rate = 0.7             
num_iterations = 50
pheromone_constant = 50
alpha = 1               # higher value gives more weight to pheromones
beta = 3                # higher value gives more weight to distance
```

## TSP instances 
TSPLIB instances are not included. Obtain them from [TSPLIB95](http://comopt.ifi.uni-heidelberg.de/software/TSPLIB95/).

## Differences from thesis version

The repository version includes some changes from the implementation in the thesis:
- Variable names and comments changed into English ones.
- NetworkX integration for graph representation.
- TSPLIB integration for loading problem instances.
- Additional **vibe coded** plotting version.

## AI usage
`ant_system_plain.py` is human written implementation of Ant System. 

`ant_system_plot.py` and `plotter.py` add mostly vibe coded plotting utility to `ant_system_plain.py`. Core functionality is still the same as in `ant_system_plain.py`.
