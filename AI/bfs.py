def bfs_path(adj_matrix, start, goal):

    if start == goal:
        return [start]
    
    
    
    queue = [(start, [start])]
    visited = {start}
    
    while queue:
        current_node, path = queue.pop(0)  
        
        
        for neighbor in range(len(adj_matrix)):
            
            if adj_matrix[current_node][neighbor] == 1 and neighbor not in visited:
                new_path = path + [neighbor]
                
                
                if neighbor == goal:
                    return new_path
                
                
                queue.append((neighbor, new_path))
                visited.add(neighbor)
    
    return None  

def bfs_all_paths_level(adj_matrix, start):
    if start >= len(adj_matrix):
        return {}
    
    levels = {0: [start]}
    visited = {start}
    queue = [(start, 0)]  
    
    while queue:
        current_node, level = queue.pop(0)  
        
        for neighbor in range(len(adj_matrix)):
            if adj_matrix[current_node][neighbor] == 1 and neighbor not in visited:
                next_level = level + 1
                if next_level not in levels:
                    levels[next_level] = []
                levels[next_level].append(neighbor)
                
                queue.append((neighbor, next_level))
                visited.add(neighbor)
    
    return levels

def get_adjacency_matrix():
    print("Enter the adjacency matrix:")
    n = int(input("Enter the number of nodes: "))
    
    adj_matrix = []
    print(f"Enter {n}x{n} adjacency matrix (row by row, space-separated):")
    print("Use 1 for connected nodes, 0 for disconnected nodes")
    
    for i in range(n):
        row = list(map(int, input(f"Row {i+1}: ").split()))
        if len(row) != n:
            raise ValueError(f"Row {i+1} must have exactly {n} elements")
        adj_matrix.append(row)
    
    return adj_matrix

def display_matrix(matrix):
    print("\nAdjacency Matrix:")
    print("   ", end="")
    for i in range(len(matrix)):
        print(f"{i:2}", end=" ")
    print()
    
    for i, row in enumerate(matrix):
        print(f"{i}: ", end="")
        for val in row:
            print(f"{val:2}", end=" ")
        print()

def display_level_traversal(levels):
    print("\nBFS Level-by-Level Traversal:")
    for level, nodes in levels.items():
        print(f"Level {level}: {nodes}")

def main():
    try:
        
        adj_matrix = get_adjacency_matrix()
        
        
        display_matrix(adj_matrix)
        
        
        n = len(adj_matrix)
        print(f"\nNodes are numbered from 0 to {n-1}")
        
        start = int(input("Enter the start node: "))
        goal = int(input("Enter the goal node: "))
        
        
        if start < 0 or start >= n or goal < 0 or goal >= n:
            print("Error: Node indices must be between 0 and", n-1)
            return
        
        
        print(f"\nSearching for shortest path from node {start} to node {goal}...")
        path = bfs_path(adj_matrix, start, goal)
        
        
        if path:
            print(f"Shortest path found: {' -> '.join(map(str, path))}")
            print(f"Path length: {len(path)} nodes")
            print(f"Distance (edges): {len(path) - 1}")
        else:
            print(f"No path exists from node {start} to node {goal}")
        
        
        print(f"\nBFS traversal from node {start}:")
        levels = bfs_all_paths_level(adj_matrix, start)
        display_level_traversal(levels)
            
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    
    main()