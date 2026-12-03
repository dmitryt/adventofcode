from utils import file
import math

filepath = 'input/2.txt'

def gen_id(base):
  num_digits = int(math.log10(base)) + 1
  return int(base * math.pow(10, num_digits) + base)

def get_base(num):
  num_digits = int(math.log10(num)) + 1
  return int(num // math.pow(10, num_digits // 2))

def find_closest_invalid_id(start):
  num_digits = int(math.log10(start)) + 1
  if num_digits % 2 != 0:
    return int(math.pow(10, num_digits) + math.pow(10, num_digits // 2))
  base = get_base(start)
  return gen_id(base)

def exec():
  invalid_ids = []
  ranges = list(map(lambda x: x.replace("\n", ""), file.read(filepath).split(",")))
  for pair in ranges:
    (start, end) = list(map(lambda x: int(x), pair.split("-")))

    invalid_id = find_closest_invalid_id(start)
    while True:
      # print(start, invalid_id)

      if invalid_id > end:
        break
      if invalid_id >= start:
        invalid_ids.append(invalid_id)
      invalid_id = gen_id(get_base(invalid_id) + 1)

  print(invalid_ids)
  print(sum(invalid_ids))
exec()
