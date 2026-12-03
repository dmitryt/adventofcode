from utils import file
import re

filepath = 'input/6.txt'

def to_int_list(l):
  return list(map(lambda x: int(x), l))

def apply(n1, n2, operation):
  if operation == "+":
    return n1 + n2
  if operation == "*":
    return n1 * n2

  return None

def exec():
  lines = []
  def process(line):
    nonlocal lines
    if line == "\n":
      return
    lines.append(re.split(r'\s+', line[:-1].strip()))

  file.processFile(filepath, process)

  numbers = list(map(to_int_list, lines[:-1]))
  operations = lines[-1]

  result = numbers[0]

  i = 1
  while i < len(numbers):
    j = 0
    while j < len(result):
      result[j] = apply(result[j], numbers[i][j], operations[j])
      j += 1
    i += 1

  print(numbers, operations, result, sum(result))

exec()
