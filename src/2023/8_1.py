import re
from utils import file

filepath = 'input/8.txt'

def exec():
  store = {}
  rules, content = file.read(filepath).split('\n\n')
  for line in content.split('\n'):
    source, dests = line.split(' = ')
    store[source] = dests[1:-1].split(', ')
  step = 0
  current = 'AAA'
  target = 'ZZZ'
  while current != target:
    direction = rules[step % len(rules)]
    current = store[current][0] if direction == 'L' else store[current][1]
    step += 1
  print("Result:", step)

exec()