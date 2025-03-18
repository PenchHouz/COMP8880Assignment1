import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.ticker as ticker


#Q1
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

# Compute basic properties
num_nodes = G.number_of_nodes()
num_edges = G.number_of_edges()

# Get all nodes in graph G
graph_nodes = list(G.nodes())

print(f"The network contains {num_nodes} nodes and {num_edges} undirected edges.")





# Q2
# Compute all connected components
connected_components = list(nx.connected_components(G))

# Compute the number of connected components
num_components = len(connected_components)

# Compute the largest connected component
GC_nodes = max(connected_components, key=len)
G_GC = G.subgraph(GC_nodes)

print(f"The network has {num_components} connected components.")
print(f"The largest connected component contains {G_GC.number_of_nodes()} nodes and {G_GC.number_of_edges()} edges.")






# Q3
# Compute the top 10 nodes with the highest degree
print(G_GC.degree())
top_10 = sorted(G.degree(), key=lambda x: x[1], reverse=True)[:10]
for id, edge in top_10:
    print(f"{airport_names[id]}: {edge} nodes connected with.")





# Q4
# Compute degree distribution
degree_sequence = [d for _, d in G.degree()]
max_degree = max(degree_sequence)  # Find max degree
min_degree = min(degree_sequence)  # Find min degree
degree_counts = np.bincount(degree_sequence)  # Count occurrences of each degree
x_vals = np.nonzero(degree_counts)[0]  # Retain nonzero degrees
y_vals = degree_counts[x_vals] / G.number_of_nodes()  # Normalize

plt.figure(figsize=(8,6))
plt.scatter(x_vals, y_vals, marker='o', s=50)
plt.xlabel("Degree (k)")
plt.ylabel("Fraction of Nodes P(k)")
plt.title("Degree Distribution (Log-Log Scale)")
plt.xscale("log")  # Log scale for x-axis
plt.yscale("log")  # Log scale for y-axis
plt.grid(True, which="both", ls="-", alpha=0.2)
plt.tick_params(axis='both', which='major', labelsize=10)

# Set major and minor ticks for x-axis
plt.gca().xaxis.set_major_formatter(ticker.ScalarFormatter())
plt.gca().xaxis.set_minor_formatter(ticker.ScalarFormatter())
plt.gca().xaxis.set_major_locator(ticker.LogLocator(base=10.0, numticks=10))
plt.gca().xaxis.set_minor_locator(ticker.LogLocator(base=10.0, subs=(0.2, 0.4, 0.6, 0.8), numticks=10))

# Set major and minor ticks for y-axis
plt.gca().yaxis.set_major_formatter(ticker.ScalarFormatter())
plt.gca().yaxis.set_minor_formatter(ticker.ScalarFormatter())
plt.gca().yaxis.set_major_locator(ticker.LogLocator(base=10.0, numticks=10))
plt.gca().yaxis.set_minor_locator(ticker.LogLocator(base=10.0, subs=(0.2, 0.4, 0.6, 0.8), numticks=10))

# Add grid
plt.grid(True, which='major', linestyle='-', linewidth=0.5, alpha=0.5)
plt.grid(True, which='minor', linestyle='--', linewidth=0.3, alpha=0.3)

# Improve readability of tick labels
plt.tick_params(axis='both', which='major', labelsize=10)
plt.tick_params(axis='both', which='minor', labelsize=8)

plt.tight_layout()  # Ensure labels are not cut off
# plt.show()


