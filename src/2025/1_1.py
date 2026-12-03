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

  for [direction, step] in lines:
    p_step = step % 100
    if direction == "L":
      res = res - p_step
    else:
      res = res + p_step

    res = res % 100

    if res == 0:
      z_dials += 1

    # print(res, z_dials)
  print(z_dials)

exec()
