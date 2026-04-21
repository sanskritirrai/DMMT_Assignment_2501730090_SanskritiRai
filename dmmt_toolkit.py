# Bst implementation
class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if not node:
            return BSTNode(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        else:
            node.right = self._insert(node.right, key)
        return node

    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if not node:
            return False
        if node.key == key:
            return True
        elif key < node.key:
            return self._search(node.left, key)
        else:
            return self._search(node.right, key)

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if not node:
            return node

        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if not node.left and not node.right:
                return None
            if not node.left:
                return node.right
            if not node.right:
                return node.left
            temp = self._min_value(node.right)
            node.key = temp.key
            node.right = self._delete(node.right, temp.key)

        return node

    def _min_value(self, node):
        while node.left:
            node = node.left
        return node

    def inorder(self):
        self._inorder(self.root)
        print()

    def _inorder(self, node):
        if node:
            self._inorder(node.left)
            print(node.key, end=" ")
            self._inorder(node.right)


# Graph implementation
class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v, w):
        if u not in self.graph:
            self.graph[u] = []
        self.graph[u].append((v, w))

    def print_graph(self):
        for node in self.graph:
            print(f"{node} -> {self.graph[node]}")

    def bfs(self, start):
        visited = set()
        queue = [start]

        print("BFS:", end=" ")

        while queue:
            node = queue.pop(0)
            if node not in visited:
                print(node, end=" ")
                visited.add(node)

                for neighbor, _ in self.graph.get(node, []):
                    queue.append(neighbor)
        print()

    def dfs(self, start):
        visited = set()
        print("DFS:", end=" ")
        self._dfs(start, visited)
        print()

    def _dfs(self, node, visited):
        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            for neighbor, _ in self.graph.get(node, []):
                self._dfs(neighbor, visited)


# Hash table implementation
class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash_function(self, key):
        return key % self.size

    def insert(self, key, value):
        index = self.hash_function(key)
        self.table[index].append((key, value))

    def get(self, key):
        index = self.hash_function(key)
        for k, v in self.table[index]:
            if k == key:
                return v
        return None

    def delete(self, key):
        index = self.hash_function(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index].pop(i)
                return
        print("Key not found")

    def display(self):
        for i, bucket in enumerate(self.table):
            print(f"{i}: {bucket}")


# Main testing
def main():

    print("\nBst")
    bst = BST()

    values = [50, 30, 70, 20, 40, 60, 80]
    for v in values:
        bst.insert(v)

    print("Inorder:", end=" ")
    bst.inorder()

    print("Search 20:", bst.search(20))
    print("Search 90:", bst.search(90))

    print("Delete leaf 20")
    bst.delete(20)
    bst.inorder()

    print("Insert 65 and delete node with one child 60")
    bst.insert(65)
    bst.delete(60)
    bst.inorder()

    print("Delete node with two children 50")
    bst.delete(50)
    bst.inorder()

    print("\nGraph")
    g = Graph()

    edges = [
        ('A','B',2), ('A','C',4), ('B','D',7), ('B','E',3),
        ('C','E',1), ('D','F',5), ('E','D',2), ('E','F',6), ('C','F',8)
    ]

    for u, v, w in edges:
        g.add_edge(u, v, w)

    print("Adjacency list:")
    g.print_graph()

    g.bfs('A')
    g.dfs('A')

    print("\nHash table")
    ht = HashTable(5)

    keys = [10, 15, 20, 7, 12]
    for k in keys:
        ht.insert(k, f"Value{k}")

    print("Hash table:")
    ht.display()

    print("Get 10:", ht.get(10))
    print("Get 15:", ht.get(15))
    print("Get 7:", ht.get(7))

    print("Delete key 15")
    ht.delete(15)

    print("After deletion:")
    ht.display()


if __name__ == "__main__":
    main()