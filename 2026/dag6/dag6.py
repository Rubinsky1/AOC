import sys
import time
from collections import defaultdict, deque
from math import isqrt

class Dag:
  def __init__(self, lines):
    self.values = self.dag_read_input(lines)

  def dag_read_input(self, lines):
    values = {}
    for line in lines:
        numbers = line.split('-')
        values[numbers[0]] = numbers[1].split(',')

    buren = defaultdict(set)

    for licht, verbindingen in values.items():
        for ander in verbindingen:
            buren[licht].add(ander)
            buren[ander].add(licht)
    return buren


  def part1(self):
    buren = {
        licht: verbindingen.copy()
        for licht, verbindingen in self.values.items()
    }

    while len(buren)>1:
        
        te_verwijderen = [
            licht for licht, verbindingen in buren.items()
            if len(verbindingen) in (2, 3)
        ]
        for licht in te_verwijderen:
            for buur in list(buren[licht]):
                buren[buur].discard(licht)  
            buren[licht].clear()
            del buren[licht]
            
    return next(iter(buren))

  def buitenkant(self, buren):
    zijde = isqrt(len(buren))

    hoeken = {licht for licht, verbindingen in buren.items()
              if len(verbindingen) == 2}
    randen = {licht for licht, verbindingen in buren.items()
              if len(verbindingen) == 3}

    buiten = hoeken | randen
    start = min(hoeken)
    pad = [start]
    vorige = None
    huidig = start

    while True:
        kandidaten = (buren[huidig] & buiten) - {vorige}
        volgende = min(kandidaten)

        if volgende == start:
            break

        pad.append(volgende)
        vorige, huidig = huidig, volgende


    grid = [["." for _ in range(zijde)] for _ in range(zijde)]

    posities = (
        [(0, kolom) for kolom in range(zijde)]
        + [(rij, zijde - 1) for rij in range(1, zijde)]
        + [(zijde - 1, kolom) for kolom in range(zijde - 2, -1, -1)]
        + [(rij, 0) for rij in range(zijde - 2, 0, -1)]
    )

    for licht, (rij, kolom) in zip(pad, posities):
        grid[rij][kolom] = licht

    return grid

  def printgrid(self, grid):
    breedte = max(len(str(waarde)) for rij in grid for waarde in rij)
    for rij in grid:
        print(" ".join(str(waarde).rjust(breedte) for waarde in rij))

  def vul_grid(self, grid, buren):
    gebruikt = {licht for rij in grid for licht in rij if licht != "."}

    for rij in range(1, len(grid) - 1):
        for kolom in range(1, len(grid[rij]) - 1):
            if grid[rij][kolom] != ".":
                continue

            boven = grid[rij - 1][kolom]
            links = grid[rij][kolom - 1]
            kandidaten = (buren[boven] & buren[links]) - gebruikt

            licht = kandidaten.pop()
            grid[rij][kolom] = licht
            gebruikt.add(licht)

    return grid

  def bereken_posities(self, grid):
    posities = {
        licht: (kolom, rij)
        for rij, waarden in enumerate(grid)
        for kolom, licht in enumerate(waarden)
    }

    doelen = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

    for wissel in (False, True):
        for teken_x in (1, -1):
            for teken_y in (1, -1):
                def draai(p):
                    x, y = p
                    if wissel:
                        x, y = y, x
                    return teken_x * x, teken_y * y

                x1, y1 = draai(posities["1"])
                dx = doelen["1"][0] - x1
                dy = doelen["1"][1] - y1

                nieuwe_posities = {}
                for licht, positie in posities.items():
                    x, y = draai(positie)
                    nieuwe_posities[licht] = (x + dx, y + dy)

                if all(nieuwe_posities[licht] == doel
                       for licht, doel in doelen.items()):
                    return nieuwe_posities


  def part2(self):
    buren = self.values.copy()
    grid = self.buitenkant(buren)
    self.vul_grid(grid, buren)
    posities = self.bereken_posities(grid)
    x, y = posities["2026"]
    return f"{x},{y}"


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