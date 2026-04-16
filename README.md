# Smart Network Logistics Engine (SNLE) 
Name: Pawandeep Kaur  
Student ID: 300221218

#  Project Description
This project implements a "Smart Network Logistics Engine" using core Data Structures and Algorithms.  
It simulates routing, package dispatching, and searching operations in a logistics network.

The system loads data from a structured file (`network.txt`) and provides an interactive CLI interface.

#  How to Run the Program
1. Open terminal (Git Bash)
2. Navigate to project folder: For instance,

cd snle-project

3. Run the program using:

python src/main.py

#  Modules & Data Structures Used

## 1. graph.py
- Implements graph using "Adjacency List"
- Supports:
- Adding weighted edges
- Connected components
- Dijkstra’s algorithm
- Cycle detection (DFS)

## 2. minheap.py
- Custom Min Heap
- Used in Dijkstra’s Algorithm
- Operations used:
- push()
- pop()
- is_empty()

## 3. heap.py (MaxHeap)
- Implements Max Heap
- Used for priority-based package dispatch  
- Packages with highest priority are served first

## 4. hashmap.py
- Custom Hash Map 
- Stores depot information
- Supports:
- insert()
- search()
- delete()
- resize (when load factor > 0.7)

## 5. trie.py
- Implements Trie (Prefix Tree)
- Used for autocomplete search
- Supports:
- insert()
- search_prefix()

## 6. main.py
- CLI-based interface
- Connects all modules
- Loads data from file

#  Algorithms & Complexity Analysis

##  Graph (Adjacency List)
- Space: O(V + E)


##  Dijkstra’s Algorithm (with MinHeap)
- Time: O(E log V)
- Space: O(V)

##  Cycle Detection (DFS)
- Time: O(V + E)
- Space: O(V)


##  Max Heap (Priority Queue)
- Insert: O(log N)
- Delete (pop): O(log N)

##  Hash Map
- Average:
- Insert/Search/Delete: O(1)
- Worst Case: O(N)

##  Trie
- Insert/Search: O(L)
(L = length of word)


#  Sample Run Output

$ python src/main.py

====== Smart Network Logistics Engine ======
1. Display Network Summary
2. Find Shortest Path (Dijkstra)
3. Detect Cycles
4. Dispatch Highest-Priority Package
5. Search Depot by Name (HashMap)
6. Prefix Search (Trie)
7. Exit
==================================
Enter your choice (1-7): 1
Vertices: 6
Edges: 6
Connected Components: 1

====== Smart Network Logistics Engine ======
1. Display Network Summary
2. Find Shortest Path (Dijkstra)
3. Detect Cycles
4. Dispatch Highest-Priority Package
5. Search Depot by Name (HashMap)
6. Prefix Search (Trie)
7. Exit
==================================
Enter your choice (1-7): 2
Enter start node: A
Enter destination node: C
Destination not reachable.

====== Smart Network Logistics Engine ======
1. Display Network Summary
2. Find Shortest Path (Dijkstra)
3. Detect Cycles
4. Dispatch Highest-Priority Package
5. Search Depot by Name (HashMap)
6. Prefix Search (Trie)
7. Exit
==================================
Enter your choice (1-7): 3

Cycle Exists: False

====== Smart Network Logistics Engine ======
1. Display Network Summary
2. Find Shortest Path (Dijkstra)
3. Detect Cycles
4. Dispatch Highest-Priority Package
5. Search Depot by Name (HashMap)
6. Prefix Search (Trie)
7. Exit
==================================
Enter your choice (1-7): 4

Dispatching: {'id': 'PKG003', 'priority': 10, 'destination': 'DepotC', 'weight': 0.8}

====== Smart Network Logistics Engine ======
1. Display Network Summary
2. Find Shortest Path (Dijkstra)
3. Detect Cycles
4. Dispatch Highest-Priority Package
5. Search Depot by Name (HashMap)
6. Prefix Search (Trie)
7. Exit
==================================
Enter your choice (1-7): 5
Enter depot name: DepotB
Result: {'type': 'Location'}

====== Smart Network Logistics Engine ======
1. Display Network Summary
2. Find Shortest Path (Dijkstra)
3. Detect Cycles
4. Dispatch Highest-Priority Package
5. Search Depot by Name (HashMap)
6. Prefix Search (Trie)
7. Exit
==================================
Enter your choice (1-7): 6
Enter prefix: 1
Matches: []

====== Smart Network Logistics Engine ======
1. Display Network Summary
2. Find Shortest Path (Dijkstra)
3. Detect Cycles
4. Dispatch Highest-Priority Package
5. Search Depot by Name (HashMap)
6. Prefix Search (Trie)
7. Exit
==================================
Enter your choice (1-7): 7
Exiting program...


#  Bonus Features

##  1. Interactive CLI Menu
- Clean user interface

##  2. Integrated Multi-Data Structures
- Graph + Heap + HashMap + Trie working together

##  3. Custom Implementations (No built-in shortcuts)
- MinHeap (for Dijkstra)
- MaxHeap (for dispatch)
- HashMap (with resizing)
- Trie (for prefix search)

#  Conclusion
This project demonstrates the practical use of:
- Graph algorithms (routing)
- Heaps (priority systems)
- Hashing (fast lookup)
- Tries (search optimization)
