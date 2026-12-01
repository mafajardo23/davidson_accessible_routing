Davidson Accessible Routing

CSC 370 Final Project - Mali White & Maria Fajardo

We plan to map out pathways at Davidson College, with a specific emphasis on
accessibility around campus. Our goal is to find the best walking route between locations
on campus and to compare a standard shortest route against a step-free route that avoids
stairs, so we can see how much longer, if at all, an accessible route is.

Comparing the two shows how much longer, if at all, an accessible route is. We also compare search algorithms (BFS, DFS, UCS, and A*) by nodes expanded, runtime, and path cost.

How it works
- Get the map. We download Davidson's footpaths, sidewalks, and stairs from OpenStreetMap using OSMnx.
- Build the graph. Nodes are decision points (path intersections, entrances, crosswalks, stairs), each with a latitude and longitude. Edges are walkable segments, weighted by distance in meters.
- Make a step-free version. We copy the graph and remove every edge tagged highway=steps.
Search. 
- Then, we implement BFS, DFS, UCS, and A* ourselves. A* uses straight-line distance to the goal as its heuristic. You can never walk shorter than a straight line, so the heuristic never overestimates and A* still finds the shortest path.
- Comparison: We run every algorithm on random start/goal pairs in both modes and record nodes expanded, runtime, and path length.
- Check against reality. We walk a few recommended routes to see if they make sense.
Setup



Troubleshooting
1) Import "osmnx" could not be resolved	Activate the venv, then select the venv interpreter (step 4)

To solve the problem above, we had to activate the virtual environment (venv) doing the following:

Mac

bash
python3 -m venv venv
source venv/bin/activate

Windows

bash
python -m venv venv
venv\Scripts\activate


