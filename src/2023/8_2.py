import re
from utils import file

filepath = 'input/8.txt'

def exec():
  store = {}
  current = []
  rules, content = file.read(filepath).split('\n\n')
  for line in content.split('\n'):
    source, dests = line.split(' = ')
    store[source] = dests[1:-1].split(', ')
    if source[2] == 'A':
      current.append(source)
  print(current)
  step = 0
  idx = 0
  while True:
    direction = rules[step % len(rules)]
    level_len = len(current)
    is_reached_end = True
    while level_len != 0:
      el = current[idx]
      new_el = store[el][0] if direction == 'L' else store[el][1]
      current.append(new_el)
      level_len -= 1
      idx += 1
      if new_el[2] != 'Z':
        is_reached_end = False
    step += 1
    current = current[-(len(current) - idx):]
    idx = 0
    if step > 0 and step % 1000000 == 0:
      print(step)
    if is_reached_end:
      break

  print("Result:", step)

exec()