from utils import file
from functools import reduce

filepath = 'input/2.txt'
pattern = 'roygbv'

def exec():
  program = file.read(filepath)[0:-1]
  dict = {}
  for i in range(0, len(pattern)):
    dict[pattern[i]] = i

  currentPos = 0
  for i in range(0, len(program)):
    pos = dict[program[i]]
    currentPos += 1
    relativePos = currentPos % len(pattern)
    steps = pos - relativePos if pos >= relativePos else (len(pattern) - (relativePos - pos))
    currentPos += steps
    print(currentPos)

  print(currentPos)

exec()
