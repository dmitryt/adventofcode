from utils import file
from functools import reduce

filepath = 'input/1.txt'

def exec():
  numbers = []
  def process(line):
    nonlocal numbers
    if line == "\n":
      return
    numbers.append(int(line))

  file.processFile(filepath, process)

  dict = {}
  for num in numbers:
    if num not in dict:
      dict[num] = 0
    dict[num] += 1

  part = sorted(dict.items(), key = lambda x: x[1])[-3:]
  result = reduce(lambda x, y: x * y[0], part, 1)
  print(result)

exec()
