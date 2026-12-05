import sys
import time


class Dag:
  def __init__(self, lines):
    self.values = self.dag_read_input(lines)

  def dag_read_input(self, lines):
    return lines[1:-1].split("] [")

  def action(self, total, value):
    if len(value) == 1 and value in "0123456789":
        if total == "0":
            return value
        return str(total)+str(value)
    if value.startswith("*"):
        return str(int(total) * int(value[1:]))

    if value.startswith("/"):
        return str(int(total) // int(value[1:]))
    if value[1:3] == "->":
        new = ""
        for char in str(total):
            if char == value[0]:
                new += value[3]
            else:
                new += char
        return str(new)
    if value == "oct":
        return str(format(int(total), "o"))
    if value == "bksp":
        total = total[:-1]
        if total == "" :
            return "0"
        else:
            return total 
    return total


  def part1(self):
    huidig = {"0"}
    bereikbaar = {"0"}

    for _ in range(3):
        huidig = {
            self.action(total, knop)
            for total in huidig
            for knop in self.values
        }
        bereikbaar.update(huidig)
    print(bereikbaar)
    return sum({int(getal) for getal in bereikbaar})

  def part2(self):
    bereikbaar = {"0"}
    nog_te_verwerken = ["0"]

    while nog_te_verwerken:
        total = nog_te_verwerken.pop()

        for knop in self.values:
            resultaat = self.action(total, knop)

            if len(resultaat) > 4:
                continue

            if resultaat not in bereikbaar:
                bereikbaar.add(resultaat)
                nog_te_verwerken.append(resultaat)

    return sum({int(getal) for getal in bereikbaar})


def main():
  start_time = time.time()
  filename = sys.argv[1]

  with open(filename, "r") as file:
    lines = file.read()

  dag = Dag(lines)
  print("part 1:", dag.part1())
  print("part 2:", dag.part2())
  print("Execution time: %s seconds" % (time.time() - start_time))


if __name__ == "__main__":
  main()