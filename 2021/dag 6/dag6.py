import sys
import time


class Dag6:
  def __init__(self, lines):
    self.values = self.dag_read_input(lines)

  def dag_read_input(self, lines):
    return [int(x) for x in lines]
  
  def fishcounter(self, days):
    fishes = self.values
    fishes_count = [0]*10
    for fish in fishes:
      fishes_count[fish] += 1
    for time in range(days):
      for i, fish in enumerate(fishes_count):
        if i == 0:
          fishes_count[7] += fish
          fishes_count[9] += fish
        else:
          fishes_count[i-1] = fish
      fishes_count[9] = 0
    return sum(fishes_count)

  def part1(self):
    return self.fishcounter(80)

  def part2(self):
    return self.fishcounter(256)


def main():
  start_time = time.time()
  filename = sys.argv[1]

  with open(filename, "r") as file:
    lines = list(map(int, file.read().split(',')))

  dag = Dag6(lines)
  print("part 1:", dag.part1())
  print("part 2:", dag.part2())
  print("Execution time: %s seconds" % (time.time() - start_time))


if __name__ == "__main__":
  main()