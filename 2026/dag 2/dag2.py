import sys
import time


class Dag2:
  def __init__(self, lines):
    self.values = self.dag_read_input(lines)
    self.pattern = ['r','o','y','g','b','v']
    self.pattern_index = {color: index for index, color in enumerate(self.pattern)}

  def dag_read_input(self, lines):
    values = []
    for char in lines:
        values.append(char)
    return values

  def part1(self):
    total = 0
    current_index = self.pattern_index['r']

    for color in self.values:
      target_index = self.pattern_index[color]
      distance = (target_index - current_index) % len(self.pattern)

      if distance == 0:
        distance = len(self.pattern)

      total += distance
      current_index = target_index

    return total

  def part2(self):
    remaining = self.values.copy()
    current_index = self.pattern_index['r']
    total = 0

    def distance_to(color):
      distance = (self.pattern_index[color] - current_index) % len(self.pattern)
      return distance or len(self.pattern)

    while remaining:
      color = max(remaining, key=distance_to)
      distance = distance_to(color)
      total += distance
      current_index = self.pattern_index[color]
      remaining.remove(color)

    return total


def main():
  start_time = time.time()
  filename = sys.argv[1]

  with open(filename, "r") as file:
    lines = file.read()

  dag = Dag2(lines)
  print("part 1:", dag.part1())
  print("part 2:", dag.part2())
  print("Execution time: %s seconds" % (time.time() - start_time))


if __name__ == "__main__":
  main()