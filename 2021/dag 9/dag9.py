import sys
import time


class Dag9:
  def __init__(self, lines):
    self.values, self.lowest = self.dag_read_input(lines)

  def dag_read_input(self, lines):
    terrain = []
    lowest = []
    for line in lines:
      row = []
      lrow = []
      for i in line:
        row.append(int(i))
        lrow.append(False)
      terrain.append(row)
      lowest.append(lrow)
    return terrain, lowest
  
  def is_low_point(self, row, col):
    height = len(self.values)
    width = len(self.values[0])
    value = self.values[row][col]

    for row_delta, col_delta in ((-1, 0), (1, 0), (0, -1), (0, 1)):
      neighbor_row = row + row_delta
      neighbor_col = col + col_delta

      if 0 <= neighbor_row < height and 0 <= neighbor_col < width:
        if self.values[neighbor_row][neighbor_col] <= value:
          return False

    return True

  def part1(self):
    total = 0
    for i, row in enumerate(self.values):
      for j, value in enumerate(row):
        if self.is_low_point(i,j):
          total+=value+1
    return total

  def part2rec(self, posx, posy):
    height = len(self.values)
    width = len(self.values[0])
    if posx < 0 or posx >= height or posy < 0 or posy >=width or self.values[posx][posy]==9 or self.lowest[posx][posy]:
      return 0
    self.lowest[posx][posy] = True
    return self.part2rec(posx+1, posy) + self.part2rec(posx-1, posy) + self.part2rec(posx, posy+1) +self.part2rec(posx, posy-1) + 1
    

  def part2(self):
    size = []
    for i, row in enumerate(self.values):
      for j, value in enumerate(row):
        s = self.part2rec(i,j)
        if s > 0:
          size.append(s)
    size.sort(reverse=True)
    return size[0]*size[1]*size[2]


def main():
  start_time = time.time()
  filename = sys.argv[1]

  with open(filename, "r") as file:
    lines = file.read().split('\n')

  dag = Dag9(lines)
  print("part 1:", dag.part1())
  print("part 2:", dag.part2())
  print("Execution time: %s seconds" % (time.time() - start_time))


if __name__ == "__main__":
  main()