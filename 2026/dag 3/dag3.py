import sys
import time
from itertools import combinations


class Dag:
  def __init__(self, lines):
    self.values = self.dag_read_input(lines)

  def dag_read_input(self, lines):
    trees = []
    for line in lines:
        row = []
        for char in line:
            if char == '.':
                row.append(False)
            else:
                row.append(True)
        trees.append(row)
    return trees

  def checksquares(self, i, j):
    res = 0
    x_values = []
    while i < len(self.values):
        if self.values[i][j]:
            x_values.append(i)
        i+=1
    if len(x_values)<=1:
        return 0

    top_row = x_values[0]
    for x_value in x_values[1:]:
      dist = x_value - top_row
      right_col = j + dist
      if right_col < len(self.values[top_row]) and right_col < len(self.values[x_value]):
        if self.values[top_row][right_col] and self.values[x_value][right_col]:
            res+=1

    return res

  def part1(self):
    print(self.values)
    ans = 0
    for i, row in enumerate(self.values):
        for j, value in enumerate(row):
            if value:
                ans += self.checksquares(i,j)
    return ans

  def count_all_squares(self):
    trees = {
      (row, col)
      for row, values in enumerate(self.values)
      for col, is_tree in enumerate(values)
      if is_tree
    }
    squares = set()

    for (row1, col1), (row2, col2) in combinations(trees, 2):
      row_delta = row2 - row1
      col_delta = col2 - col1

      for direction in (1, -1):
        rotated_row = -col_delta * direction
        rotated_col = row_delta * direction
        corner3 = (row1 + rotated_row, col1 + rotated_col)
        corner4 = (row2 + rotated_row, col2 + rotated_col)

        if corner3 in trees and corner4 in trees:
          squares.add(frozenset({
            (row1, col1),
            (row2, col2),
            corner3,
            corner4,
          }))

    return len(squares)

  def part2(self):
    return self.count_all_squares()


def main():
  start_time = time.time()
  filename = sys.argv[1]

  with open(filename, "r") as file:
    lines = file.read().splitlines()

  dag = Dag(lines)
  print("part 1:", dag.part1())
  print("part 2:", dag.part2())
  print("Execution time: %s seconds" % (time.time() - start_time))


if __name__ == "__main__":
  main()