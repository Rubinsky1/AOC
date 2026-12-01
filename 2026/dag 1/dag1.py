import sys
import time
from collections import Counter

def dag1_read_input(lines):
  counts = Counter(lines)
  values = set(counts)
  return values, counts
  
def dag1(values_counts, part2):
  values, counts = values_counts
  answer = counts.most_common(3)
  if part2:
    answer = counts.most_common()[-3:]
  return int(answer[0][0]) * int(answer[1][0]) * int(answer[2][0])

def main():
  start_time = time.time()
  filename = sys.argv[1]
  with open(filename, "r") as file:
    lines = file.read().split('\n')

  
  print("part 1:",dag1(dag1_read_input(lines), False))
  print("part 2:",dag1(dag1_read_input(lines), True))
  print("Execution time: %s seconds" % (time.time() - start_time))

if __name__ == "__main__":
  main()