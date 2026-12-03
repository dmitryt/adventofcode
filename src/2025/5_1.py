from utils import file

filepath = 'input/5.txt'

def to_int_list(l):
  return list(map(lambda x: int(x), l))

def exec():
  (fresh_ingredients_ranges, all_ingredients) = list(map(lambda x: x.split("\n"), file.read(filepath)[:-1].split("\n\n")))
  fresh_ingredients_ranges = list(map(
    lambda x: to_int_list(x.split('-')),
    fresh_ingredients_ranges
  ))
  all_ingredients = sorted(to_int_list(all_ingredients))

  result = []
  for ingredient in all_ingredients:
    for ing_range in fresh_ingredients_ranges:
      if ingredient >= ing_range[0] and ingredient <= ing_range[1]:
        result.append(ingredient)
        break

  print(result, len(result))

exec()
