def get_odd_degree_vertices(graph):
    """Return a list of all vertices that have an odd number of connected edges."""
    odd_vertices = []

    for vertex, neighbors in graph.items():
        degree = len(neighbors)
        if degree % 2 != 0:
            odd_vertices.append(vertex)

    return odd_vertices


if __name__ == "__main__":
    # Undirected weighted graph representing a 4-intersection street map:
    # A square (A-B-C-D-A) with one diagonal shortcut between A and C.
    sample_map = {
        "A": {"B": 4, "D": 2, "C": 5},  # 3 roads connected -> Odd
        "B": {"A": 4, "C": 3},          # 2 roads connected -> Even
        "C": {"B": 3, "D": 6, "A": 5},  # 3 roads connected -> Odd
        "D": {"A": 2, "C": 6},          # 2 roads connected -> Even
    }

    odd_nodes = get_odd_degree_vertices(sample_map)
    print(f"Total intersections: {len(sample_map)}")
    print(f"Odd-degree intersections: {odd_nodes}")