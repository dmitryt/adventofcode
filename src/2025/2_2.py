from utils import file
from itertools import repeat

filepath = 'input/2.txt'

def gen(start, end, processing_str):
  result = set()
  str_len = len(processing_str)
  for i in range(1, str_len // 2 + 1):
    if str_len % i != 0:
      continue
    repeat_cnt = str_len // i
    for j in range(i, 10**i):
      invalid_id = int("".join(repeat(str(j), repeat_cnt)))
      if invalid_id < start:
        continue
      if invalid_id > end:
        break
      result.add(invalid_id)

  return result

def generate_ids(start, end):
  result = set()
  str_start = str(start)
  str_len_start = len(str_start)

  print("SS", start, end)
  result |= gen(start, end, str_start)

  str_end = str(end)
  str_len_end = len(str_end)

  if str_len_end > str_len_start:
    result |= gen(start, end, str_end)

  print(result)
  return sum(result)

def exec():
  ranges = list(map(lambda x: x.replace("\n", ""), file.read(filepath).split(",")))
  cnt = 0
  for pair in ranges:
    (start, end) = list(map(lambda x: int(x), pair.split("-")))
    cnt += generate_ids(start, end)

  print("RESULT=", cnt)

exec()
