import sys
import time


class Dag:
  def __init__(self, lines):
    self.values = self.dag_read_input(lines)

  def dag_read_input(self, lines):
    return lines

  def kortste_sequence(self, s):
    for lengte in range(1, len(s) + 1):
        patroon = [None] * lengte
        geldig = True

        for i, teken in enumerate(s):
            if teken == "?":
                continue

            positie = i % lengte
            if patroon[positie] is None:
                patroon[positie] = teken
            elif patroon[positie] != teken:
                geldig = False
                break

        if geldig:
            return "".join(teken if teken is not None else "?" for teken in patroon)

    return s

  def part1(self):
    total = 0
    for value in self.values:
        total += len(self.kortste_sequence(value))
    return total

  def part2(self):
    total = ""
    for value in self.values:
        total+=value
    return len(self.kortste_sequence(total))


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