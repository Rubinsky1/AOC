import sys
import time


class Dag8:
  def __init__(self, lines):
    self.values = self.dag_read_input(lines)

  def dag_read_input(self, lines):
    values = []
    for line in lines:
      values.append(line.split(' | '))
    return values

  def part1(self):
    ans = 0
    for value in self.values:
      items = value[1].split(' ')
      for item in items:
        if len(item) in [2, 3, 4, 7]:
          ans += 1
    return ans

  def decoderinit(self, value):
    
    decoder = {}
    items1 = value[0].split(' ')
    items2 = value[1].split(' ')
    for item in items1+items2:
      if len(item) == 2:
        decoder[1] = ''.join(sorted(item))
      if len(item) == 3:
        decoder[7] = ''.join(sorted(item))
      if len(item) == 4:
        decoder[4] = ''.join(sorted(item))
      if len(item) == 7:
        decoder[8] = ''.join(sorted(item))
    return decoder

  def decoder_six(self, decoder, value):
    items1 = value[0].split(' ')
    items2 = value[1].split(' ')
    for item in items1+items2:
      one = True
      four = True
      seven = True
      if len(item) == 6:
        for char in decoder[1]:
          if not char in item:
            one = False

        for char in decoder[4]:
          if not char in item:
            four = False
        for char in decoder[7]:
          if not char in item:
            seven = False
        if one and four and seven:
          decoder[9] = ''.join(sorted(item))
        elif one and not four and seven:
          decoder[0] = ''.join(sorted(item))
        elif not one and not four and not seven:
          decoder[6] = ''.join(sorted(item))
    return decoder

  def decoder_three(self, decoder, value, extra_letter):
    items1 = value[0].split(' ')
    items2 = value[1].split(' ')
    for item in items1+items2:
      one = True
      four = True
      seven = True
      if len(item) == 5:
        for char in decoder[7]:
          if not char in item:
              seven = False
        if seven:
          decoder[3] = ''.join(sorted(item))
    return decoder

  def decoder_five(self, decoder, value, extra_letter):
    items1 = value[0].split(' ')
    items2 = value[1].split(' ')
    for item in items1+items2:
      one = True
      four = True
      seven = True
      if len(item) == 5:
        for char in decoder[7]:
          if not char in item:
              seven = False
        if not seven:
          if extra_letter in item:
            decoder[5]=''.join(sorted(item))
          else:
            decoder[2]=''.join(sorted(item))
    return decoder

  def part2(self):
    total = 0
    for value in self.values:
      ans = ""
      decoder = self.decoderinit(value)
      decoder = self.decoder_six(decoder, value)
      extra_letters = set(decoder[9]) - set(decoder[7]) - set(decoder[4])
      extra_letter = extra_letters.pop()
      decoder = self.decoder_three(decoder, value, extra_letter)
      extra_letters = set(decoder[9]) - set(decoder[3])
      extra_letter = extra_letters.pop()
      decoder = self.decoder_five(decoder, value, extra_letter)
      reverse_decoder = {pattern: digit for digit, pattern in decoder.items()}

      items2 = value[1].split(' ')
      for item in items2:
        
        ans += str(reverse_decoder[''.join(sorted(item))])
      total += int(ans)
    return total

#1 heeft 2 letters
#4 heeft 4 letters
#7 heeft 3 letters
#8 heeft 7 letters
#6 heeft 6 letters, 010mismatcht met 4, mismatch 1, 7
#0 heeft 6 letters, 101match met 1, 7 mismatch met 4
#9 heeft 6 letters, 111match met 1 en 4 7
#2 heeft 5 letters, 000mismatch met 1, 4 en 7
#3 heeft 5 letters, 101match 1, mismatch 4, match 7
#5 heeft 5 letters, 000 mismatch 1,4,7



def main():
  start_time = time.time()
  filename = sys.argv[1]

  with open(filename, "r") as file:
    lines = file.read().split('\n')

  dag = Dag8(lines)
  print("part 1:", dag.part1())
  print("part 2:", dag.part2())
  print("Execution time: %s seconds" % (time.time() - start_time))


if __name__ == "__main__":
  main()