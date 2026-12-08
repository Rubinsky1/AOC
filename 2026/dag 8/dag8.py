import sys
import time
from math import isqrt

class Dag:
  def __init__(self, lines):
    self.string, self.start, self.length = self.dag_read_input(lines)

  def dag_read_input(self, lines):
    string = lines[0].split("Seed: ")[1]
    start = int(lines[1].split("Password start: ")[1])
    length = int(lines[2].split("Password length: ")[1])
    return string, start, length


  def teken_op(self, seed, p):
    n = len(seed)

    while p >= n:
        t = p - n + 1                       #bereken het aantal tekens toegevoegd na de input
        k = (isqrt(8 * t - 7) + 1) // 2     #bereken in welk blok dat teken zit

        blok_begin = n + k * (k - 1) // 2   #bereken hoeveel tekens er voor blok k al bestaan
        offset = p - blok_begin             #bereken welke positie van het blok we moeten zijn
        p = 2 * k - 2 - offset              #spiegel de index binnen het blok

    return seed[p]

  def substring(self, seed, start, length):
    return "".join(self.teken_op(seed, p) for p in range(start, start + length))

  def part1(self):
    return self.substring(self.string, self.start-1, self.length)

  def part2(self):
    return self.substring(self.string, self.start-1+100000000000000, self.length)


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