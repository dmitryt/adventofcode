from utils import file

filepath = 'input/3_dev.txt'

def exec():
  squares = 0
  input = file.readIntoMatrix(filepath)

  def check(i, j):
    nonlocal input
    return input[i][j] == '#'

  for i in range(0, len(input)):
    vertices = []
    for j in range(0, len(input[i])):
      if input[i][j] != '#':
        continue
      vertices.append(j)
      if len(vertices) > 1:
        for lj in vertices[:-1]:
          d = j - lj
          ti = i - d
          if ti < 0:
            continue
          if check(i, lj) and check(ti, j) and check(ti, lj):
            squares += 1

  print(squares)

exec()
