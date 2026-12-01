import sys
import time
from bisect import bisect_left, bisect_right



class Dag7:
  def __init__(self, lines):
    self.values = self.dag_read_input(lines)
    self.costs = [1]*len(self.values)
  def dag_read_input(self, lines):
    return [int(x) for x in lines]

  def part1(self):
    sorted_values = sorted(self.values)
    target = sorted_values[len(sorted_values) // 2]
    return sum(abs(value - target) for value in self.values)

  def part2(self):
    total = sum(self.values)
    count = len(self.values)
    lower_target = total // count
    upper_target = (total + count - 1) // count

    def fuel_to(target):
      fuel = 0
      for value in self.values:
        distance = abs(value - target)
        fuel += distance * (distance + 1) // 2
      return fuel

    return min(fuel_to(lower_target), fuel_to(upper_target))




def main():
  start_time = time.time()
  filename = sys.argv[1]

  with open(filename, "r") as file:
    lines = list(map(int, file.read().split(',')))

  dag = Dag7(lines)
  print("part 1:", dag.part1())
  print("part 2:", dag.part2())
  print("Execution time: %s seconds" % (time.time() - start_time))


if __name__ == "__main__":
  main()