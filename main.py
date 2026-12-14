
"""
Davidson Accessible Routing - CSC 370 final project (skeleton)
 
Compares BFS, DFS, UCS, and A* on the Davidson campus walking graph,
in standard mode and step-free mode (edges flagged is_stairs are removed).
 
Data files (created by map_data.py and add_stairs.py):
  nodes.csv : osmid (index from OSM), y (lat), x (lon)
  edges.csv : u, v, key, length (meters), highway, is_stairs
"""
 
import heapq
import math
import random
import time
from collections import deque
 
import pandas as pd


 
 
# ---------------------------------------------------------------
# 1. LOADING THE GRAPH
# ---------------------------------------------------------------
def load_graph(step_free):
    """
    Return (coords, adj).
 
    coords: dict mapping node id -> (lat, lon)
    adj:    dict mapping node id -> {neighbor id: edge length in meters}
 
    Hints:
      - read nodes.csv with index_col=0, edges.csv normally
      - if step_free is True, skip any edge where is_stairs is True
      - the same (u, v) pair can appear more than once (different "key"),
        so keep the shortest length
      - make sure every node has an entry in adj, even with no edges
    """

    nodes = pd.read_csv("nodes.csv", index_col=0)
    edges = pd.read_csv("edges.csv")

    coords = {}
    for id, row in nodes.iterrows():
        coords[id] = (row['y'], row['x'])

    adj = {node: {} for node in coords}

    for i, row in edges.iterrows():
        u = row["u"]
        v = row["v"]
        length = row["length"]
        is_stairs = row["is_stairs"]
        #if its a stair on step_free, don't need it, skip
        if step_free and is_stairs == True:
            continue
        #add edge if we haven't seen it.
        if v not in adj[u]:
            adj[u][v] = length
        elif length < adj[u][v]:
            #sometimes we can have two or more paths, write the shortest one 
            adj[u][v] = length

    return coords, adj
 
# ---------------------------------------------------------------
# 2. HELPERS
# ---------------------------------------------------------------
def haversine(a, b):
    """
    Straight-line distance in meters (on a sphere) between a=(lat, lon) and b=(lat, lon).
    This is your A* heuristic (admissible: never overestimates walking distance).
 
    Hint: look up the haversine formula; Earth radius is about 6,371,000 m.
    """
    TWO = 2
    EARTH_RADIUS = 6371000  # Earth radius in meters

    #convert measurments to radians so python can do sin and cos
    lat1 = math.radians(a[0])
    lon1 = math.radians(a[1])
    lat2 = math.radians(b[0])
    lon2 = math.radians(b[1])
    diff_lat = lat2 - lat1
    diff_lon = lon2 - lon1

    calc = math.sin(diff_lat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(diff_lon / 2) ** 2

    return TWO * EARTH_RADIUS * math.asin(math.sqrt(calc))
 
 
def build_path(parent, node):
    """Walk the parent dict backward from node to the start; 
    return the path as a list start -> node."""
    # TODO
    path = []
    while node is not None:
        path.append(node)
        node = parent[node]
    return path [: : -1]
 
def path_cost(adj, path):
    """Total length in meters of a path (a list of node ids)."""
    # TODO
    counter = 0

    for i in range(len(path) - 1):
        counter = counter + adj[path[i]][path[i + 1]]

    return counter

def nearest_node(coords, lat, lon):
    """
    Find the map node closest to a (lat, lon) point.
    """
    closest = None
    closest_dist = None
    for node in coords:
        dist = haversine(coords[node], (lat, lon))
        if closest is None or dist < closest_dist:
            closest = node
            closest_dist = dist
    return closest

# ---------------------------------------------------------------
# 3. SEARCH ALGORITHMS
# Each returns (path or None, nodes_expanded)
# ---------------------------------------------------------------
def bfs(adj, start, goal):
    """
    Breadth-first search (queue / deque).
    Finds the path with the fewest edges, NOT the shortest distance.
    Count a node as "expanded" when you pop it from the frontier.
    """
    frontier = []
    frontier.append(start)
    expanded = 0

    parent = {}
    # the start came from nowhere.
    parent[start] = None

    while len(frontier) > 0:
        current = frontier.pop(0)
        expanded = expanded + 1

        if current == goal:
            path = build_path(parent, current)
            return path, expanded

        for adjacent in adj[current]:
            if adjacent not in parent:
                parent[adjacent] = current
                frontier.append(adjacent)

    #break if no path was found
    return None, expanded
 
 
def dfs(adj, start, goal):
    """
    Depth-first search (stack / list).
    Finds some path, with no optimality guarantee.
    Use a visited/parent dict so you don't loop forever.
    """
    parent = {start : None}
    stack = [start]
    expanded = 0

    while stack:
        n = stack.pop()
        expanded = expanded + 1
        if n == goal:
            return build_path(parent, n), expanded
        for adjacents in adj[n]:
            if adjacents not in parent:
                parent[adjacents] = n
                stack.append(adjacents)
    return None, expanded
 
 
def ucs(adj, start, goal):
    """
    Uniform-cost search (priority queue ordered by cost so far, g).
    Optimal. Hint: heapq with (cost, node) tuples; skip nodes you've
    already finalized when you pop a stale entry.
    """
    
    return astar(adj, start, goal, lambda n: 0)
 
 
def astar(adj, start, goal, h):
    """
    A* search: like UCS but order by f = g + h(node).
    h is a function: h(node) -> estimated distance to goal.
    With h = lambda n: 0, A* behaves exactly like UCS (nice sanity check).
    """

    num_nodes = 0
    g = {start: 0}            #cheapest cost that is known so far from start to each node -> f(n) = g(n) + h(n)
    parent = {start: None}    #rebuilds path
    pq = [] 
    heapq.heappush(pq, (h(start), start))   # (f (used to order the pq), node)
    visited = set()     #tracks all nodes already visited 

    while pq:
        f, current = heapq.heappop(pq)

        if current in visited:    #visited so skip. we already found a cheaper way here
            continue
        visited.add(current)
        num_nodes += 1

        if current == goal:
            return build_path(parent, current), num_nodes

        for neighbor, w in adj[current].items():
            new_g = g[current] + w
            if neighbor not in g or new_g < g[neighbor]:
                g[neighbor] = new_g
                parent[neighbor] = current
                heapq.heappush(pq, (new_g + h(neighbor), neighbor))

    return None, num_nodes
 
# ---------------------------------------------------------------
# 4. EXPERIMENTS
# ---------------------------------------------------------------
def run_experiments(num_pairs=50, seed=1):
    """
    For each random (start, goal) pair, in both standard and step-free mode,
    run every method and record one row per trial:
      start, goal, mode, method, found (bool), cost_m, expanded, ms
 
    Hints:
      - random.seed(seed) so results are reproducible
      - skip pairs with no route even in standard mode (use ucs to check)
      - time each run with time.perf_counter()
      - for A*, the heuristic is lambda n: haversine(coords[n], coords[goal])
      - save the results DataFrame to results.csv and return it
    """
    coords, adj_std = load_graph(step_free=False)
    _, adj_sf = load_graph(step_free=True)
    random.seed(seed)
    rows = []
    pairs = 0
    attempts = 0
    while pairs < num_pairs and attempts < 10000:
        attempts += 1
        s, t = random.sample(list(coords), 2)
        if ucs(adj_std, s, t)[0] is None:
            continue
        pairs += 1

        heuristics = {
            "a* haversine": lambda n: haversine(coords[n], coords[t]),    #admissible
            "a* half":      lambda n: 0.5 * haversine(coords[n], coords[t]), #admissible
            "a* weighted":  lambda n: 1.5 * haversine(coords[n], coords[t]), #overestimates and is not admissible
        }
        
        for mode, adj in (("standard", adj_std), ("step_free", adj_sf)):
            methods = {
                "BFS": lambda: bfs(adj, s, t),
                "DFS": lambda: dfs(adj, s, t),
                "UCS": lambda: ucs(adj, s, t),
            }

            for hname, hfn in heuristics.items():
                methods[hname] = lambda hfn=hfn: astar(adj, s, t, hfn)

            for name, fn in methods.items():
                t0 = time.perf_counter()
                path, expanded = fn()
                rows.append({
                    "start": s, "goal": t, "mode": mode, "method": name,
                    "found": path is not None,
                    "cost_m": path_cost(adj, path) if path else None,
                    "expanded": expanded,
                    "ms": (time.perf_counter() - t0) * 1000,
                })
    df = pd.DataFrame(rows)
    df.to_csv("results.csv", index=False)
    return df

def building_detours():
    """
    For every pair of buildings, compare the standard and step-free shortest routes.
    """
    coords, adj_std = load_graph(step_free=False)
    _, adj_sf = load_graph(step_free=True)
    buildings = pd.read_csv("freq_locations.csv", skipinitialspace=True)

    # find each  closest point on the map
    nodes = {}
    for _, row in buildings.iterrows():
        nodes[row["name"]] = nearest_node(coords, row["lat"], row["lon"])

    names = list(nodes)
    longer = 0
    total = 0

    # every pair of buildings once
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a = names[i]
            b = names[j]
            path_std, _ = ucs(adj_std, nodes[a], nodes[b])
            path_sf, _ = ucs(adj_sf, nodes[a], nodes[b])
            standard = path_cost(adj_std, path_std)
            total += 1

            if path_sf is None:
                print(f"{a} -> {b}: NO step-free route")
                longer += 1
            else:
                step_free = path_cost(adj_sf, path_sf)
                if step_free > standard + 0.01:
                    print(f"{a} -> {b}: {standard:.0f} m vs {step_free:.0f} m step-free (+{step_free - standard:.0f} m)")
                    longer += 1

    print(f"\n{longer} of {total} trips are longer without stairs")
  
 
if __name__ == "__main__":
    # sanity_check()
    # df = run_experiments()
    # print(df.groupby(["mode", "method"])[["found", "cost_m", "expanded", "ms"]].mean())

    df = run_experiments(num_pairs=100)   # make this number bigger/change it
    print(df.groupby(["mode", "method"])[["found", "cost_m", "expanded", "ms"]].mean())

    building_detours()

    ### coords, adj = load_graph(step_free=False)
     #start, goal = random.sample(list(coords), 2)
    # h = lambda n: haversine(coords[n], coords[goal])

#for name, result in [("BFS", bfs(adj, start, goal)),
                         #("DFS", dfs(adj, start, goal)),
                      #   ("UCS", ucs(adj, start, goal)),
                        # ("A*", astar(adj, start, goal, h))]:
        #path, expanded = result
      #  cost = path_cost(adj, path) if path else None
       # print(name, "| found:", path is not None, "| cost:", cost, "| expanded:", expanded)