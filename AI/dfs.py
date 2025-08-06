def dfs_path(adj_matrix, start, goal, visited=None, path=None):
    
    if visited is None:
        visited = set()
    if path is None:
        path = []
    
    path.append(start)
    visited.add(start)
    
    if start == goal:
        return path.copy()

    for neighbor in range(len(adj_matrix)):
        if adj_matrix[start][neighbor] == 1 and neighbor not in visited:
            result = dfs_path(adj_matrix, neighbor, goal, visited, path)
            if result:  
                return result
    
    path.pop()
    return None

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

def main():
    try:
        
        adj_matrix = get_adjacency_matrix()
    
        n = len(adj_matrix)
        print(f"\nNodes are numbered from 0 to {n-1}")
        
        start = int(input("Enter the start node: "))
        goal = int(input("Enter the goal node: "))
        
        
        if start < 0 or start >= n or goal < 0 or goal >= n:
            print("Error: Node indices must be between 0 and", n-1)
            return
        
        
        print(f"\nSearching for path from node {start} to node {goal}...")
        path = dfs_path(adj_matrix, start, goal)
        
        
        if path:
            print(f"Path found: {' -> '.join(map(str, path))}")
            print(f"Path length: {len(path)} nodes")
        else:
            print(f"No path exists from node {start} to node {goal}")
            
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":

    
    main()