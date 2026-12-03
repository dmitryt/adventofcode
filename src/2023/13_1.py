import re
from pprint import pprint
from utils import file

filepath = 'input/13.txt'

def check_reflection(iter_len: int, get_seq) -> dict:
  result = None
  # horizontal reflection
  for k in range(1, iter_len - 1):
    has_reflection = True
    for r in range(min(k, iter_len - k)):
      if get_seq(k + r) != get_seq(k - r - 1):
        has_reflection = False
        break

    if has_reflection == True:
      if result is None:
        result = {}
      result['k'] = k

  return result

def analyze(puzzle: str):
  def get_column(j: int) -> str:
    result = ''
    for r in puzzle:
      result += r[j]
    return result

  result = 0
  # horizontal reflection
  hor = check_reflection(len(puzzle), lambda i: puzzle[i])
  if hor is not None:
    result += hor['k'] * 100
  # vertical reflection
  ver = check_reflection(len(puzzle[0]), get_column)
  if ver is not None:
    result += ver['k']

  return result

def exec():
  result = 0
  for puzzle in file.read(filepath).split('\n\n'):
    result += analyze(puzzle.split('\n'))
  print("Result:", result)

exec()