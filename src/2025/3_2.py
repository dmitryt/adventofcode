from utils import file
import math

filepath = 'input/3.txt'

def get_max(battery, start, end):
  slc = battery[start:end]
  value = max(battery[start:end])
  return (value, slc.index(value) + start)

def get_max_joltage(battery, digits):
  result = 0
  i_battery = list(map(lambda x: int(x), list(battery)))
  start = 0
  while digits > 0:
    (value, index) = get_max(i_battery, start, len(i_battery) - digits + 1)
    digits -= 1
    start = index + 1
    result += int(value * math.pow(10, digits))
    # print(battery, value, index, result)

  return int(result)

def exec():
  lines = []
  def process(line):
    nonlocal lines
    if line == "\n":
      return
    lines.append(line.replace("\n", ""))

  file.processFile(filepath, process)

  voltages = []
  for line in lines:
    max_joltage = get_max_joltage(line, 12)
    print(line, max_joltage)
    voltages.append(max_joltage)

  print(sum(voltages))
exec()
