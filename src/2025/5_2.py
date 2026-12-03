from utils import file

filepath = 'input/5.txt'

def to_int_list(l):
  return list(map(lambda x: int(x), l))

def exec():
  (fresh_ingredients_ranges, _) = list(map(lambda x: x.split("\n"), file.read(filepath)[:-1].split("\n\n")))
  fresh_ingredients_ranges = sorted(list(map(
    lambda x: to_int_list(x.split('-')),
    fresh_ingredients_ranges
  )), key=lambda x: x[0])

  ranges = []
  base = fresh_ingredients_ranges[0]
  i = 1
  while i < len(fresh_ingredients_ranges):
    if base[1] < fresh_ingredients_ranges[i][0]:
      ranges.append(base)
      base = fresh_ingredients_ranges[i]
      continue
    base = (min(base[0], fresh_ingredients_ranges[i][0]), max(base[1], fresh_ingredients_ranges[i][1]))

    print(i, i == len(fresh_ingredients_ranges) - 1)

    if i == len(fresh_ingredients_ranges) - 1:
      ranges.append(base)

    i += 1

  cnt = 0
  for r in ranges:
    cnt += r[1] - r[0] + 1

  print(cnt)

exec()
