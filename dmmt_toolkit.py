# Basics of Data Structures (ETCCBD201)
# Lab Assignment-4: Trees & Graphs
# Student Name: Arpita
# Roll No: 2501840015
# Section: A

# =========================
# TASK 1: BINARY SEARCH TREE
# =========================

class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # Insert Node
    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return BSTNode(key)

        if key < node.key:
            node.left = self._insert(node.left, key)
        else:
            node.right = self._insert(node.right, key)

        return node

    # Search Node
    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None:
            return False

        if node.key == key:
            return True

        if key < node.key:
            return self._search(node.left, key)
        else:
            return self._search(node.right, key)

    # Inorder Traversal
    def inorder_traversal(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.key)
            self._inorder(node.right, result)

    # Find Minimum Value Node
    def min_value_node(self, node):
        current = node

        while current.left is not None:
            current = current.left

        return current

    # Delete Node
    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):

        if node is None:
            return node

        # Search for node
        if key < node.key:
            node.left = self._delete(node.left, key)

        elif key > node.key:
            node.right = self._delete(node.right, key)

        else:
            # CASE 1: No Child
            if node.left is None and node.right is None:
                return None

            # CASE 2: One Child
            elif node.left is None:
                return node.right

            elif node.right is None:
                return node.left

            # CASE 3: Two Children
            temp = self.min_value_node(node.right)
            node.key = temp.key
            node.right = self._delete(node.right, temp.key)

        return node


# =========================
# TASK 2: GRAPH USING ADJACENCY LIST
# =========================

class Graph:
    def __init__(self):
        self.graph = {}

    # Add Edge
    def add_edge(self, u, v, w):
        if u not in self.graph:
            self.graph[u] = []

        self.graph[u].append((v, w))

    # Print Graph
    def print_graph(self):
        print("Adjacency List:\n")

        for node in self.graph:
            print(f"{node} -> {self.graph[node]}")

    # BFS Traversal
    def bfs(self, start):
        visited = set()
        queue = [start]

        visited.add(start)

        print("\nBFS Traversal:", end=" ")

        while queue:
            node = queue.pop(0)
            print(node, end=" ")

            for neighbor, weight in self.graph.get(node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        print()

    # DFS Traversal
    def dfs(self, start):
        visited = set()

        print("\nDFS Traversal:", end=" ")
        self._dfs_recursive(start, visited)
        print()

    def _dfs_recursive(self, node, visited):
        visited.add(node)
        print(node, end=" ")

        for neighbor, weight in self.graph.get(node, []):
            if neighbor not in visited:
                self._dfs_recursive(neighbor, visited)


# =========================
# MAIN PROGRAM
# =========================

def main():

    print("======================================")
    print("TASK 1: BINARY SEARCH TREE OPERATIONS")
    print("======================================")

    bst = BST()

    # Insert Elements
    elements = [46, 23, 74, 20, 96, 60, 89]

    print("\nInserting Elements:")
    print(elements)

    for item in elements:
        bst.insert(item)

    print("\nInorder Traversal After Insertion:")
    print(bst.inorder_traversal())

    # Search Operations
    print("\nSearch Operations:")
    print("Search 20:", bst.search(20))
    print("Search 90:", bst.search(90))

    # Delete Leaf Node
    print("\nDelete Leaf Node (20):")
    bst.delete(20)

    print("Inorder Traversal:")
    print(bst.inorder_traversal())

    # Create One Child Case
    print("\nInsert 65 to Create One Child Case")
    bst.insert(65)

    print("Inorder Traversal:")
    print(bst.inorder_traversal())

    # Delete Node with One Child
    print("\nDelete Node with One Child (60):")
    bst.delete(60)

    print("Inorder Traversal:")
    print(bst.inorder_traversal())

    # Delete Node with Two Children
    print("\nDelete Node with Two Children (74):")
    bst.delete(74)

    print("Inorder Traversal:")
    print(bst.inorder_traversal())

    # =========================
    # GRAPH SECTION
    # =========================

    print("\n======================================")
    print("TASK 2: GRAPH BFS & DFS")
    print("======================================")

    g = Graph()

    # Adding Directed Weighted Edges
    g.add_edge("A", "B", 2)
    g.add_edge("A", "C", 4)
    g.add_edge("B", "D", 7)
    g.add_edge("B", "E", 3)
    g.add_edge("C", "E", 1)
    g.add_edge("D", "F", 5)
    g.add_edge("E", "D", 2)
    g.add_edge("E", "F", 6)
    g.add_edge("C", "F", 8)

    # Print Graph
    print()
    g.print_graph()

    # BFS
    g.bfs("A")

    # DFS
    g.dfs("A")


# Run Program
if __name__ == "__main__":
    main()
