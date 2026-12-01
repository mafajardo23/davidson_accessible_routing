#OSMnx is python library for donwloading OpenStreetMap data 
import osmnx as ox

davidson_graph = ox.graph_from_place("Davidson College, North Carolina, USA", network_type="walk")

