from utils import file

filepath = 'input/7.txt'

def exec():
  matrix = file.readIntoMatrix(filepath)

  start_coords = None
  for i, row in enumerate(matrix):
    for j, el in enumerate(row):
      if el == "S":
        start_coords = (i, j)

  beams = [start_coords]
  counter = 0
  while len(beams) > 0:
    (i, j) = beams.pop()

    is_out_of_range = i < 0 or j < 0 or i >= len(matrix) or j >= len(matrix[i])
    is_reached_end = i == len(matrix) - 1
    if is_reached_end:
      counter += 1
    if is_out_of_range:
      continue

    print("processing", i, j, counter)

    el = matrix[i][j]

    if el == '.' or el == "|":
      matrix[i][j] = '|'
      beams.append((i + 1, j))
    elif el == 'S':
      beams.append((i + 1, j))
    elif el == "^":
      beams.extend([(i, j + 1), (i, j - 1)])

  print(counter)

exec()
