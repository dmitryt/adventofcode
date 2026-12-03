from utils import file
import itertools
from functools import reduce

filepath = 'input/6.txt'

def apply(items, operation):
  if operation == "+":
    return sum(items)
  if operation == "*":
    return reduce(lambda x, y: x * y, items)

  return None

def align_lines(lines):
  max_line_len = max(list(map(lambda l: len(l), lines)))
  for i, line in enumerate(lines):
    lines[i] += ''.join(list(itertools.repeat(' ', max_line_len - len(line))))

def find_delimiters(lines):
  delimiters = []

  for i, char in enumerate(lines[0]):
    if char == ' ':
      delimiters.append(i)

  for line in lines[1:]:
    i = 0
    while i < len(delimiters):
      if len(line) <= delimiters[i] or line[delimiters[i]] != ' ':
        delimiters.pop(i)
        continue
      i += 1

  return delimiters

def preprocess():
  lines = []
  def process(line):
    nonlocal lines
    if line == "\n":
      return
    lines.append(line[:-1])

  file.processFile(filepath, process)

  align_lines(lines)
  delimiters = find_delimiters(lines)

  result = []
  for line in lines:
    tmp = []
    start = 0
    for d in delimiters:
      tmp.append(line[start: d])
      start = d + 1

    tmp.append(line[delimiters[-1] + 1:])
    result.append(tmp)

  return result

def exec():

  lines = preprocess()
  numbers = lines[:-1]
  operations = list(map(lambda x: x.strip(), lines[-1]))
  # print(numbers, operations)

  result = []
  for i, item in enumerate(numbers[0]):
    items = []
    for j, char in enumerate(item):
      tmp = ''
      for row in numbers:
        tmp += row[i][j]

      items.append(int(tmp))

    result.append(apply(items, operations[i]))
  print(result, sum(result))

exec()
