from utils import file
import re

filepath = 'input/1.txt'

def exec():
  lines = []
  def process(line):
    nonlocal lines
    if line == "\n":
      return
    lines.append([line[0], int(line[1:])])

  file.processFile(filepath, process)

  res = 50
  z_dials = 0
  z_rounds = 0
  prev_res = None

  for [direction, step] in lines:
    if direction == "L":
      res = res - step
    else:
      res = res + step

    if res != 100 and res != 0:
      # Catching the first zero cross
      if res < 0 and prev_res != 0 and abs(res) % 100 != 0:
        z_rounds += 1

      z_rounds += abs(res) // 100

      if res > 0 and res % 100 == 0:
        z_rounds -= 1

    res = res % 100
    prev_res = res

    if res == 0:
      z_dials += 1

    print(direction, step, res, z_dials, z_rounds)
  print(z_dials + z_rounds)

exec()
