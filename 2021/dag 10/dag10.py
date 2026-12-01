import sys
import time


class Dag:
  def __init__(self, lines):
    self.values = self.dag_read_input(lines)
    self.opposites = {'(': ')', '[': ']', '{': '}', '<': '>'}
    self.openers = ['(', '[', '{','<']
    self.points = {')': 3, ']': 57, '}': 1197, '>': 25137}
    self.points2 = {'(': 1, '[': 2, '{': 3, '<': 4}
    self.values_uncorupted = []

  def dag_read_input(self, lines):
    return lines

  def part1(self):
    score = 0
    stack = []
    corrupted = False
    for line in self.values:
      stack = []
      corrupted = False

      for char in line:
        if char in self.openers:
          stack.append(char)
        else:
          top = stack.pop()
          if self.opposites[top] != char:
            score += self.points[char]
            corrupted = True
            break

      if not corrupted:
        self.values_uncorupted.append(line)
    return score

  def part2(self):
    scores = []
    score = 0
    for line in self.values_uncorupted:
      line += '$'
      stack = []
      for char in line:
        if char == '$':
          stack.reverse()
          for char in stack:
            score *= 5 
            score += self.points2[char]
          scores.append(score)
          score = 0
          break
        if char in self.openers:
          stack.append(char)
        else:
          top = stack.pop()
    scores.sort()
    
    return scores[len(scores)//2]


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