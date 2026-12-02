import sys
import time


class Dag:
  def __init__(self, lines):
    self.values = self.dag_read_input(lines)

  def dag_read_input(self, lines):
    self.grid = []
    for line in lines:
      self.grid.append([int(char) for char in line])
    return self.grid

  def flash(self):
  def step1(self):
    for i in range(len(self.grid)):
      for j in range(len(self.grid[i])):
        self.grid[i][j] += 1

  def step2(self):
    for i in range(len(self.grid)):
      for j in range(len(self.grid[i])):
        if self.grid[i][j]>=9:
            self.flash()

  def part1(self):
    print(self.values)
    return 0

  def part2(self):
    return 0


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