from pathlib import Path

from graph import Graph
from heap import MaxHeap
from hashmap import HashMap
from trie import Trie
from minheap import MinHeap


def show_menu():
    print("\n====== Smart Network Logistics Engine ======")
    print("1. Display Network Summary")
    print("2. Find Shortest Path (Dijkstra)")
    print("3. Detect Cycles")
    print("4. Dispatch Highest-Priority Package")
    print("5. Search Depot by Name (HashMap)")
    print("6. Prefix Search (Trie)")
    print("7. Exit")
    print("==================================")


def load_network(filename, graph, trie, hashmap, heap):
    section = None

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            if line == "NODES":
                section = "NODES"
                continue
            elif line == "EDGES":
                section = "EDGES"
                continue
            elif line == "PACKAGES":
                section = "PACKAGES"
                continue

            if section == "NODES":
                nodes = line.split()
                for node in nodes:
                    if hasattr(graph, "add_node"):
                        graph.add_node(node)
                    else:
                        graph.adj.setdefault(node, [])

                    trie.insert(node)
                    hashmap.insert(node, {"type": "Location"})

            elif section == "EDGES":
                u, v, w = line.split()
                graph.add_edge(u, v, int(w))

                trie.insert(u)
                trie.insert(v)
                hashmap.insert(u, {"type": "Location"})
                hashmap.insert(v, {"type": "Location"})

            elif section == "PACKAGES":
                pkg_id, priority, destination, weight = line.split()
                heap.push({
                    "id": pkg_id,
                    "priority": int(priority),
                    "destination": destination,
                    "weight": float(weight)
                })


def get_network_file():
    base_dir = Path(__file__).resolve().parent
    network_path = base_dir.parent / "data" / "network.txt"
    return network_path


def main():
    g = Graph()
    heap = MaxHeap()
    hashmap = HashMap()
    trie = Trie()

    network_file = get_network_file()

    if not network_file.exists():
        print(f"Error: network file not found at:\n{network_file}")
        return

    load_network(network_file, g, trie, hashmap, heap)

    while True:
        show_menu()
        c = input("Enter your choice (1-7): ").strip()

        if c == "1":
            g.summary()

        elif c == "2":
            start = input("Enter start node: ").strip()
            end = input("Enter destination node: ").strip()

            mh = MinHeap()
            distances, parents = g.dijkstra(start, mh)

            if end in distances:
                print("\nShortest Distance:", distances[end])
                print("Path:", g.get_path(parents, end))
            else:
                print("Destination not reachable.")

        elif c == "3":
            has_cycle, nodes = g.detect_cycle()
            print("\nCycle Exists:", has_cycle)
            if has_cycle:
                print("Cycle Nodes:", nodes)

        elif c == "4":
            if hasattr(heap, "is_empty") and heap.is_empty():
                print("\nNo packages to dispatch.")
            else:
                try:
                    print("\nDispatching:", heap.pop())
                except Exception:
                    print("\nNo packages to dispatch.")

        elif c == "5":
            key = input("Enter depot name: ").strip()
            print("Result:", hashmap.search(key))

        elif c == "6":
            prefix = input("Enter prefix: ").strip()
            print("Matches:", trie.search_prefix(prefix))

        elif c == "7":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()