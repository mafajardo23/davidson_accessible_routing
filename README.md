# Davidson Accessible Routing

CSC 370 Final Project · Mali White & Maria Fajardo

We mapped the walking paths at Davidson College and compared the shortest standard route with the shortest **step-free** route (no stairs) between places on campus, to see how much longer the accessible way really is. Along the way, we compared four search algorithms: BFS, DFS, UCS, and A*.

## How it works

1. **Get the map.** `map_data.py` downloads campus walking paths from OpenStreetMap using OSMnx and saves them as a graph (`davidson.graphml`, `nodes.csv`, `edges.csv`).
2. **Add the stairs.** OpenStreetMap only had one staircase tagged on campus, so we added nine more by hand in `stairs.csv`. `add_stairs.py` marks those paths as stairs.
3. **Make two maps.** The standard map has every path. The step-free map is the same map with every stair path removed.
4. **Search.** `main.py` has our own BFS, DFS, UCS, and A*. A* uses the straight-line distance to the goal as its guess, which never overestimates, so it still finds the shortest route.
5. **Run the experiments.**
   - **Experiment 1:** 100 random routes × 6 methods × 2 maps = 1,200 searches.
   - **Experiment 2:** every pair of 15 campus buildings (`buildings.csv`) = 105 real trips, compared with UCS.

## Findings

**Algorithms (Experiment 1)**
- UCS and A* found the shortest route every time, and A* did it with about a third of the work (107 vs 361 points explored).
- Weighted A* (1.5× guess) was fastest but gave longer routes in 150 of 200 runs.
- BFS routes were 14% longer on average, and DFS routes were about 7× longer.

**Accessibility (Experiment 2)**
- **42% of trips between buildings are longer without stairs.**
- The typical extra distance is +28 m (median), the average is +45 m, and the longest is +108 m.
- Short trips are hit hardest
- From Belk, 12 of 14 trips get longer, six of them by the same 93 m because of the Belk pathway stairs.

**Limitations:** we only removed stairs. Slopes, curbs, surfaces, doors, elevators, and accessible entrances aren't in the map, and we may have missed some staircases. So these numbers are a best case.

## Setup

```bash
# Mac
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate

pip install osmnx matplotlib pandas
```

Then select the venv interpreter in VS Code: `Cmd/Ctrl+Shift+P` → **Python: Select Interpreter** → the one with `venv`.

## Running it

```bash
python3 map_data.py   # download the map
python3 add_stairs.py   # tag the stairs
python3 main.py     # run the experiments
```

## Troubleshooting

| Problem | Fix |
|---|---|
| `Import "osmnx" could not be resolved` | Activate the venv, then select the venv interpreter |
| `python: command not found` (Mac) | Use `python3` |
| `ModuleNotFoundError: No module named 'osmnx'` | Run `python3 -m pip install osmnx` with the venv active |
| `map_data.py` seems stuck | Close the map window that pops up so the script can finish |

## References

- Boeing, G. (2017). OSMnx: New methods for acquiring, constructing, analyzing, and visualizing complex street networks. *Computers, Environment and Urban Systems, 65*, 126–139.
- Hart, P. E., Nilsson, N. J., & Raphael, B. (1968). A formal basis for the heuristic determination of minimum cost paths. *IEEE Transactions on Systems Science and Cybernetics, 4*(2), 100–107.
- OpenStreetMap contributors. (2026). *OpenStreetMap* [Data set]. https://www.openstreetmap.org
- Saha, M., et al. (2019). Project Sidewalk: A web-based crowdsourcing tool for collecting sidewalk accessibility data at scale. *CHI 2019*.