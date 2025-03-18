import networkx as nx

airport_names = {}

G = nx.Graph()

# Read airport ID and name mapping and add nodes
with open("airports/global-cities.dat", "r", encoding="utf-8") as file:
    for line in file:
        parts = line.strip().split("|")
        if len(parts) >= 3:
            airport_id = int(parts[1])  # Airport ID
            airport_name = parts[2]     # Airport name
            airport_names[airport_id] = airport_name
            G.add_node(airport_id)

# Add edges
with open("airports/global-net.dat", "r") as file:
    for line in file:
        node1, node2 = map(int, line.strip().split())
        G.add_edge(node1, node2)  # Add an undirected edge

GC_node = max(nx.connected_components(G), key=len)
GC = G.subgraph(GC_node)

# Compute shortest path lengths between all node pairs
shortest_paths = dict(nx.all_pairs_shortest_path_length(GC))

# Find the longest shortest path
max_distance = 0
longest_pair = (None, None)

for u in shortest_paths:
    for v, distance in shortest_paths[u].items():
        if distance > max_distance:
            max_distance = distance
            longest_pair = (u, v)

print(f"The diameter path is from {airport_names[longest_pair[0]]} to {airport_names[longest_pair[1]]}, with a length of {max_distance}")

# Compute shortest path between two airports
source = "Canberra"
target = "Cape Town"

# Find airport IDs by name
source_id = [k for k, v in airport_names.items() if source in v][0]
target_id = [k for k, v in airport_names.items() if target in v][0]

# Compute shortest path
shortest_path = nx.shortest_path(G, source=source_id, target=target_id)
shortest_path_cities = [airport_names[node] for node in shortest_path]

print(f"The shortest path from {source} to {target} requires {len(shortest_path) - 1} flights.")
print("Flight path: ", " → ".join(shortest_path_cities))

# Compute betweenness centrality
betweenness = nx.betweenness_centrality(GC)

# Find the top 10 airports by betweenness centrality
top_10_central = sorted(betweenness.items(), key=lambda x: x[1], reverse=True)[:10]

print("Top 10 airports by betweenness centrality:")
for node, centrality in top_10_central:
    print(f"{airport_names[node]}: {centrality:.4f}")
