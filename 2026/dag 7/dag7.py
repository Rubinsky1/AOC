import sys
import time
import re
import matplotlib.pyplot as plt
from collections import Counter
from sympy import symbols, linsolve

class Dag:
  def __init__(self, lines):
    self.at, self.between, self.away = self.dag_read_input(lines)
    self.posities = []

  def dag_read_input(self, lines):
    at = []
    between = []
    away = []
    for line in lines:
        if "at" in line:
            at.append((line.split(" is at ")[0], (line.split(" is at ")[1].split(","))))
        if "between" in line:
            between.append((line.split(" is between ")[0],line.split(" is between ")[1].split(" and ")))
        if "from" in line:
            naam, x, y, ander = re.split(r" is |,| from ", line)
            away.append([naam, [int(x), int(y), ander]])
    return at, between, away

  def bereken_posities(self):
    namen = {naam for naam, _ in self.at}
    for naam, (_, _, ander) in self.away:
        namen.update((naam, ander))
    for midden, (eerste, tweede) in self.between:
        namen.update((midden, eerste, tweede))

    namen = sorted(namen)
    variabelen = symbols(f"p0:{len(namen)}")
    punt = dict(zip(namen, variabelen))
    resultaten = []

    for as_index in (0, 1):
        regels = []

        for naam, positie in self.at:
            regels.append(punt[naam] - int(positie[as_index]))

        for naam, (dx, dy, ander) in self.away:
            verschil = (dx, dy)[as_index]
            regels.append(punt[naam] - punt[ander] - verschil)

        for midden, (eerste, tweede) in self.between:
            regels.append(2 * punt[midden] - punt[eerste] - punt[tweede])

        oplossingen = linsolve(regels, variabelen)
        oplossing = next(iter(oplossingen), None)

        resultaten.append(oplossing)
    posities = {}
    onbepaald = []

    for i, naam in enumerate(namen):
        x, y = resultaten[0][i], resultaten[1][i]
        if x.free_symbols or y.free_symbols:
            onbepaald.append(naam)
        else:
            posities[naam] = (x, y)

    if onbepaald:
        print(f"Niet bepaald: {len(onbepaald)} locaties")

    return posities

  def part1(self):
    # print("at", self.at)
    # print("between", self.between)
    # print("away", self.away)
    self.posities = self.bereken_posities()
    self.schrijf_grid(self.posities, "locaties.txt")
    return self.posities["SHOVEL"]

  def schrijf_grid(self, posities, bestandsnaam):
    posities = self.bereken_posities()
    xs = [x for x, y in posities.values()]
    ys = [y for x, y in posities.values()]

    plt.scatter(xs, ys, s=2)
    plt.axis("equal")
    plt.grid()
    plt.savefig("locaties.png", dpi=300)
    plt.close()

  def part2(self):
    print(len(self.posities))

    links = {(x, y) for x, y in self.posities.values() if x < 15000}
    rechts = {(x, y) for x, y in self.posities.values() if x >= 15000}
    verschuivingen = Counter(
        (x2 - x1, y2 - y1)
        for x1, y1 in links
        for x2, y2 in rechts
    )
    print("Meest voorkomende verschuivingen:", verschuivingen.most_common(5))

    return self.posities["X"]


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