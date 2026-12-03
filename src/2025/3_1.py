from utils import file

filepath = 'input/3.txt'

def get_index(i_battery, number):
  index = i_battery.index(number)
  if index == -1 or index == len(i_battery) - 1:
    return get_index(i_battery, number - 1)

  return (number, index)

def get_max_joltage(battery):
  i_battery = list(map(lambda x: int(x), list(battery)))
  (first, first_index) = get_index(i_battery, max(i_battery))

  return first * 10 + max(i_battery[first_index + 1:])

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
    max_joltage = get_max_joltage(line)
    print(max_joltage)
    voltages.append(max_joltage)

  print(sum(voltages))
exec()
