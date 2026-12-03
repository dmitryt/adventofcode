import re
from pprint import pprint
from utils import file

filepath = 'input/17_dev.txt'

def exec():
  matrix = file.readIntoMatrix(filepath)
  for i in range(len(matrix)):
    for j in range(len(matrix[i])):
      matrix[i][j] = [int(matrix[i][j]), None, None]

  queue = [(0, 0, 0, 0, 0, 0)]
  while len(queue) > 0:
    i, j, val, di, dj, steps = queue.pop(0)
    if i < 0 or j < 0 or i > len(matrix) - 1 or j > len(matrix[0]) - 1:
      continue

    if matrix[i][j][1] is not None and matrix[i][j][1] <= val:
      continue

    matrix[i][j][1] = val + matrix[i][j][0]
    matrix[i][j][2] = steps
    new_val = matrix[i][j][1]
    directions = [
      (1, 0),
      (-1, 0),
      (0, 1),
      (0, -1),
    ]
    for d in directions:
      new_steps = steps + 1 if d[0] == di and d[1] == dj else 1
      if new_steps <= 3:
        queue.append(
          (i + d[0], j + d[1], new_val, d[0], d[1], new_steps)
        )

  print(matrix)

exec()