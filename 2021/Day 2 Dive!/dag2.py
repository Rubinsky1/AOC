import sys
import time

def dag2_read_input(lines):
  values = [line.split() for line in lines]
  return values
  
def dag2(values, part2):
  x = 0
  y = 0
  aim = 0
  if not part2:
    for command, value in values:
        value = int(value)
        if command == "forward":
            x += value
        elif command == "down":
            y += value
        elif command == "up":
            y -= value
    answer = x * y
  if part2:
    for command, value in values:
        value = int(value)
        if command == "forward":
            x += value
            y += aim * value
        elif command == "down":
            aim += value
        elif command == "up":
            aim -= value
    answer = x * y
  return answer

def main():
  start_time = time.time()
  filename = sys.argv[1]
  with open(filename, "r") as file:
    lines = file.read().split('\n')

  print("part 1:",dag2(dag2_read_input(lines), False))
  print("part 2:",dag2(dag2_read_input(lines), True))
  print("Execution time: %s seconds" % (time.time() - start_time))

if __name__ == "__main__":
  main()