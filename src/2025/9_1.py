from utils import file
import math

filepath = 'input/9.txt'

def to_int_list(l):
  return list(map(lambda x: int(x), l))

def exec():
  lines = []
  def process(line):
    nonlocal lines
    if line == "\n":
      return
    lines.append(line)

  file.processFile(filepath, process)

  pairs = list(map(lambda x: to_int_list(x.split(",")), lines))

  max_square = 0

  for i in range(0, len(pairs) - 1):
    for j in range(i + 1, len(pairs)):
      square = int((math.fabs(pairs[i][0] - pairs[j][0]) + 1) * (math.fabs(pairs[i][1] - pairs[j][1]) + 1))
      if max_square < square:
        max_square = square

  print(max_square)

exec()
