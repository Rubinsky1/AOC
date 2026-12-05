import sys
import time


class Dag:
  def __init__(self, lines):
    self.values = self.dag_read_input(lines)

  def dag_read_input(self, lines):
    graph = {}
    for line in lines:
      a, b = line.split('-')
      if a not in graph:
        graph[a] = []
      if b not in graph:
        graph[b] = []
      graph[a].append(b)
      graph[b].append(a)
    return graph

  def findroutrec(self, pos, visited):
    total = 0
    if pos.islower():
        visited.add(pos)
    if pos == "end":
        visited.remove(pos)
        return 1
    for nextpos in self.values[pos]:
        if nextpos not in visited:
            total += self.findroutrec(nextpos, visited)
    if pos.islower():
        visited.remove(pos)
    return total

  def findroutrectwice(self, pos, visited, visitedtwice):
    if pos == "end":
        return 1
    total = 0
    for nextpos in self.values[pos]:
      if nextpos == "start":
        continue

      if nextpos.islower() and nextpos in visited:
        if not visitedtwice:
          total += self.findroutrectwice(nextpos, visited, True)
      else:
        next_visited = visited | {nextpos} if nextpos.islower() else visited
        total += self.findroutrectwice(nextpos, next_visited, visitedtwice)

    return total
  
  def part1(self):
    visited = set()
    return self.findroutrec("start", visited)

  def part2(self):
    visited = set()
    visitedtwice = False
    return self.findroutrectwice("start", visited, visitedtwice)


def main():
  start_time = time.time()
  filename = sys.argv[1]

  with open(filename, "r") as file:
    lines = file.read().split('\n')

  dag = Dag(lines)
  print("part 1:", dag.part1())
  print("part 2:", dag.part2())
  print("Execution time: %s seconds" % (time.time() - start_time))


if __name__ == "__main__":
  main()