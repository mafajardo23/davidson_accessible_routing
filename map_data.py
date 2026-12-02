import osmnx as ox

# Center on campus; radius in meters
G = ox.graph_from_point((35.4995, -80.8456), dist=800, network_type="walk")

ox.plot_graph(G)  # sanity check that it looks like campus

# Save for use elsewhere
ox.save_graphml(G, "davidson.graphml")
nodes, edges = ox.graph_to_gdfs(G)
nodes[["y", "x"]].to_csv("nodes.csv")             # id, lat, lon
edges[["length", "highway"]].reset_index().to_csv("edges.csv")  # u, v, key, length, type
