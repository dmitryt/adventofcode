from utils import file
import math

filepath = 'input/6.txt'

CHARS = {
  'ENTRY': '^',
  'REACTOR': '#',
  'EMPTY': '.',
}

def find_entry_point(matrix):
  for i, row in enumerate(matrix):
    for j, char in enumerate(row):
      if char == CHARS['ENTRY']:
        return (i, j)

  return None

def get_next_coords(matrix, coords, direction):
  i, j = coords[0] + round(math.sin(direction)), coords[1] + round(math.cos(direction))
  if i < 0 or j < 0 or i >= len(matrix) or j >= len(matrix[0]):
    return None

  return (i, j)

def exec():
  matrix = file.readIntoMatrix(filepath)

  visited = {}
  direction = -math.pi / 2
  coords = find_entry_point(matrix)

  while coords is not None:
    char = matrix[coords[0]][coords[1]]

    if char == CHARS['EMPTY'] or char == CHARS['ENTRY']:
      visited[f'{coords[0]},{coords[1]}'] = True

    while True:
      new_coords = get_next_coords(matrix, coords, direction)

      if new_coords is not None and matrix[new_coords[0]][new_coords[1]] == CHARS['REACTOR']:
        direction += math.pi / 2
      else:
        coords = new_coords
        print(new_coords, direction)
        break

  print(len(visited.keys()))
exec()
