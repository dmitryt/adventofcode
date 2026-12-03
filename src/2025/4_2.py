from utils import file

filepath = 'input/4.txt'

def is_forklift(matrix, i, j):
  cnt = 0
  coords = (
    (i - 1, j - 1),
    (i - 1, j),
    (i - 1, j + 1),
    (i, j - 1),
    (i, j + 1),
    (i + 1, j - 1),
    (i + 1, j),
    (i + 1, j + 1),
  )
  for (i, j) in coords:
    is_out_of_range = i < 0 or i >= len(matrix) or j < 0 or j >= len(matrix[i])
    if is_out_of_range:
      continue
    if matrix[i][j] == "@":
      cnt += 1
    if cnt >= 4:
      return False

  return True

def find_forklifts(matrix):
  forklifts = []
  for i, row in enumerate(matrix):
    for j, v in enumerate(row):
      if v == "@" and is_forklift(matrix, i, j):
        forklifts.append((i, j))

  return forklifts

def clean_forklifts(matrix, forklifts):
  for (i, j) in forklifts:
    matrix[i][j] = "."

def exec():
  matrix = file.readIntoMatrix(filepath)
  forklifts = find_forklifts(matrix)
  removed = 0

  while (len(forklifts) > 0):
    removed += len(forklifts)
    print(forklifts, removed)
    clean_forklifts(matrix, forklifts)
    forklifts = find_forklifts(matrix)

exec()
