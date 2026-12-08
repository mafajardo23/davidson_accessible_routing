import osmnx as ox

G = ox.load_graphml("davidson_tagged.graphml",
                    edge_dtypes={"is_stairs": lambda x: x == "True"})
#Standard graph
standard = G.copy()

# Step-free graph
step_free = G.copy()
stairs_edges = [(start, end, key) for start, end, key, data in G.edges(keys=True, data=True) if data["is_stairs"]]
step_free.remove_edges_from(stairs_edges)

print("Standard edges:", standard.number_of_edges())
print("Step-free edges:", step_free.number_of_edges())