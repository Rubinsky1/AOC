import sys
import time


class Dag4:
  def __init__(self, lines):
    self.sequence, self.boards, self.marked_boards = self.dag_read_input(lines)
    self.won_boards = [False] * len(self.boards)
  def dag_read_input(self, lines):
    sequence = lines[0].split(',')
    boards = [line.split('\n') for line in lines[1:]]
    boards = [[row.split() for row in board] for board in boards]
    marked_boards = [[[False for _ in row] for row in board] for board in boards]
    return sequence, boards, marked_boards

  def check_winner(self, marked_board):
    for row in marked_board:
      if all(row):
        return True
    for col_index in range(len(marked_board[0])):
      if all(marked_board[row_index][col_index] for row_index in range(len(marked_board))):
        return True
    return False

  def count_unmarked(self, board, marked_board):
    sum = 0
    for row_index, row in enumerate(marked_board):
        for col_index, value in enumerate(row):
            if not value:
                sum+= int(board[row_index][col_index])
    return sum

  def part1(self):
    for number in self.sequence:
      for board_index, board in enumerate(self.boards):
        for row_index, row in enumerate(board):
          for col_index, value in enumerate(row):
            if value == number:
              self.marked_boards[board_index][row_index][col_index] = True
              if self.check_winner(self.marked_boards[board_index]):
                sum = self.count_unmarked(self.boards[board_index], self.marked_boards[board_index])
                return sum * int(number)
    return 0

  def part2(self):
    for number in self.sequence:
      for board_index, board in enumerate(self.boards):
        for row_index, row in enumerate(board):
          for col_index, value in enumerate(row):
            if value == number:
              self.marked_boards[board_index][row_index][col_index] = True
              if self.check_winner(self.marked_boards[board_index]):
                self.won_boards[board_index] = True
                if all(self.won_boards):
                    sum = self.count_unmarked(self.boards[board_index], self.marked_boards[board_index])
                    return sum * int(number)
    return 0


def main():
  start_time = time.time()
  filename = sys.argv[1]

  with open(filename, "r") as file:
    lines = file.read().split('\n\n')

  dag = Dag4(lines)
  print("part 1:", dag.part1())
  print("part 2:", dag.part2())
  print("Execution time: %s seconds" % (time.time() - start_time))


if __name__ == "__main__":
  main()