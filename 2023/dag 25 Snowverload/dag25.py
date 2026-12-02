import sys
import time
import matplotlib.pyplot as plt
import networkx as nx
from collections import defaultdict, deque

class Dag25:
  def __init__(self, lines):
    self.values = self.dag_read_input(lines)

  def dag_read_input(self, lines):
    nodes = {}
    for line in lines:
      if not line.strip():
        continue
      node, neighbors = line.split(': ')
      nodes.setdefault(node, set())
      for neighbor in neighbors.split():
        nodes[node].add(neighbor)
        nodes.setdefault(neighbor, set()).add(node)
    return nodes

  def show_nodes(self, filename="nodes.png"):
    graph = nx.Graph()
    for node, neighbors in self.values.items():
      graph.add_edges_from((node, neighbor) for neighbor in neighbors)

    positions = nx.spring_layout(graph, seed=42)
    plt.figure(figsize=(16, 12))
    nx.draw(
      graph,
      positions,
      with_labels=True,
      node_size=500,
      node_color="lightblue",
      font_size=8,
      edge_color="gray",
    )
    plt.savefig(filename, dpi=200, bbox_inches="tight")
    plt.close()
    print(f"Graaf opgeslagen als {filename}")
  
  def edge_betweenness(self):
    scores = defaultdict(float)
    nodes = list(self.values)

    for source in nodes:
      stack = []
      predecessors = {node: [] for node in nodes}
      paths = dict.fromkeys(nodes, 0)
      paths[source] = 1
      distance = dict.fromkeys(nodes, -1)
      distance[source] = 0
      queue = deque([source])

      # Vind kortste paden vanaf deze bron en tel hoeveel paden naar elke node leiden.
      while queue:
        node = queue.popleft()
        stack.append(node)

        for neighbor in self.values[node]:
          if distance[neighbor] == -1:
            distance[neighbor] = distance[node] + 1
            queue.append(neighbor)

          if distance[neighbor] == distance[node] + 1:
            paths[neighbor] += paths[node]
            predecessors[neighbor].append(node)

      # Verdeel de score van elke node terug over de edges van kortste paden.
      dependency = dict.fromkeys(nodes, 0.0)
      while stack:
        node = stack.pop()
        for parent in predecessors[node]:
          contribution = (
            paths[parent] / paths[node]
          ) * (1 + dependency[node])
          edge = tuple(sorted((parent, node)))
          scores[edge] += contribution
          dependency[parent] += contribution

    # Elke ongerichte edge is vanaf beide kanten geteld.
    return {edge: score / 2 for edge, score in scores.items()}

  def cut_connection(self, node1, node2):
    self.values.get(node1, set()).discard(node2)
    self.values.get(node2, set()).discard(node1)

  def countgroups(self):
    unvisited = set(self.values)
    groups = []
    while unvisited:
        start = unvisited.pop()
        group = {start}
        stack = [start]

        while stack:
            node = stack.pop()
            for neighbor in self.values[node]:
                if neighbor in unvisited:
                    stack.append(neighbor)
                    unvisited.remove(neighbor)
                    group.add(neighbor)
        groups.append(group)
    return len(groups[0])*len(groups[1])

  def part1(self):
    for _ in range(3):
        scores = self.edge_betweenness()
        top_edge = max(scores.items(), key=lambda item: item[1])
        print(top_edge)
        self.cut_connection(top_edge[0][0], top_edge[0][1])
    return self.countgroups()

  def part2(self):
    return 0


def main():
  start_time = time.time()
  filename = sys.argv[1]

  with open(filename, "r") as file:
    lines = file.read().split('\n')

  dag = Dag25(lines)
  print("part 1:", dag.part1())
  print("part 2:", dag.part2())
  print("Execution time: %s seconds" % (time.time() - start_time))


if __name__ == "__main__":
  main()