import sys
import time
from collections import Counter

class Dag:
  def __init__(self, lines):
    self.values = self.dag_read_input(lines)

  def dag_read_input(self, lines):
    values = []
    for line in lines:
      start, end = line.split(' -> ')
      x1, y1 = map(int, start.split(','))
      x2, y2 = map(int, end.split(','))
      values.append(((x1, y1), (x2, y2)))
    return values

  def horizontal_vertical(self):
    lines = []
    for a, b in self.values:
      if a[0] == b[0] or a[1] == b[1]:
        lines.append((a,b))
    coordinates = []
    for a, b in lines:
      if a[0] != b[0]:
        x1 = a[0]
        x2 = b[0]
        y = a[1]
        coordinates.append((x1, y))
        while x1 != x2:
          if x1 < x2:
            x1 += 1
          if x1 > x2:
            x1 -=1
          coordinates.append((x1 , y))
      if a[1] != b[1]:
        y1 = a[1]
        y2 = b[1]
        x = a[0]
        coordinates.append((x, y1))
        while y1 != y2:
          if y1 < y2:
            y1 += 1
          if y1 > y2:
            y1 -=1
          coordinates.append((x , y1))
    return coordinates

  def diagonal(self):
    lines = []
    for a, b in self.values:
      if a[0] != b[0] and a[1] != b[1]:
        lines.append((a,b))
    coordinates = []
    for a, b in lines:
      if a[0] != b[0]:
        x1 = a[0]
        x2 = b[0]
        y1 = a[1]
        y2 = b[1]
        coordinates.append((x1, y1))
        while x1 != x2:
          if x1 < x2:
            x1 += 1
            if y1 < y2 :
              y1 +=1
            if y1 > y2:
              y1 -=1
          if x1 > x2:
            x1 -=1
            if y1 < y2 :
              y1 +=1
            if y1 > y2:
              y1 -=1
          coordinates.append((x1 , y1))
    return coordinates

  def part1(self):
    counts = Counter(self.horizontal_vertical())
    return sum(count > 1 for count in counts.values())

  def part2(self):
    coordinates = self.diagonal()
    for coord in self.horizontal_vertical():
      coordinates.append(coord)
    counts = Counter(coordinates)
    return sum(count > 1 for count in counts.values())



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