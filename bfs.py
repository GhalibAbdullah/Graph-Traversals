from collections import deque

def bfs(graph, start, target):
    visited = set() 
    queue = deque([start]) 
    path_traversed = []  

    while queue:
        node = queue.popleft()  
        
        if node not in visited:
            visited.add(node)  
            path_traversed.append(node)  
        
            if node == target:
                return path_traversed 
            
            for neighbor in graph.get(node, []):  
                if neighbor not in visited:
                    queue.append(neighbor)

    return None  


graph = {
    'Lahore': ['Kasur', 'Jazira'],  
    'Kasur': ['Lahore', 'Sahiwal'],  
    'Jazira': [],
    'Bakhar': [],
    'Okara': ['Kasur', 'Jhang'],
    'Jhang': ['Okara', 'Khousab'],
    'Khousab': ['Jhang'],
    'Sahiwal': ['Kasur']
}

start_node3 = 'Lahore'
target_node3 = 'Sahiwal'
path3 = bfs(graph, start_node3, target_node3)
print("Path:", path3)
