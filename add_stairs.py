import osmnx as ox
import pandas as pd

G = ox.load_graphml("davidson.graphml")
stairs = pd.read_csv("stairs.csv")

# Find the nearest edge to each staircase
nearest = ox.distance.nearest_edges(G, X=stairs["lon"], Y=stairs["lat"])

# Start with everything False, then flag stairs in both directions
for u, v, k, data in G.edges(keys=True, data=True):
    data["is_stairs"] = "steps" in str(data.get("highway"))

for u, v, k in nearest:
    G[u][v][k]["is_stairs"] = True
    if G.has_edge(v, u):
        for kk in G[v][u]:
            G[v][u][kk]["is_stairs"] = True

edges = ox.graph_to_gdfs(G, nodes=False)
edges[["length", "highway", "is_stairs"]].reset_index().to_csv("edges.csv")


colors = ["red" if d["is_stairs"] else "gray" for _, _, _, d in G.edges(keys=True, data=True)]
ox.plot_graph(G, edge_color=colors, show=False, save=True, filepath="stairs_check.png")

#save the graph 
ox.save_graphml(G, "davidson_tagged.graphml")