import sys
import time

def countbits(values, index, most_common=True):
  ones = sum(value[index] == '1' for value in values)
  zeros = len(values) - ones

  if most_common:
    return '1' if ones >= zeros else '0'
  return '0' if zeros <= ones else '1'

def filter_rating(values, inverse):
  for i in range(len(values[0])):
    bit = countbits(values, i, most_common=not inverse)
    values = [value for value in values if value[i] == bit]
    if len(values) == 1:
      return values[0]
  return values[0]

def dag3(values, part2):
  if not part2:
    number = ''.join(countbits(values, i) for i in range(len(values[0])))
    invnumber = number.translate(str.maketrans('01', '10'))
  if part2:
    number = filter_rating(values, False)
    invnumber = filter_rating(values, True)
  return int(number, 2) * int(invnumber, 2)

def main():
  start_time = time.time()
  filename = sys.argv[1]
  with open(filename, "r") as file:
    lines = file.read().split('\n')

  print("part 1:",dag3(lines, False))
  print("part 2:",dag3(lines, True))
  print("Execution time: %s seconds" % (time.time() - start_time))

if __name__ == "__main__":
  main()