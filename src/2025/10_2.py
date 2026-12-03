from utils import file
import math

filepath = 'input/10_dev.txt'

def to_int_list(l):
  return list(map(lambda x: int(x), l))

def preprocess_item(line):
  [lights, *buttons, joltage] = line.split(" ")
  buttons = list(map(lambda x: to_int_list(x[1:-1].split(",")), buttons))
  return {"lights": list(lights[1:-1]), "buttons": buttons, "joltage": to_int_list(joltage[1:-1].split(','))}

def get_new_state(item):
  state = item['state']
  for idx in item['button']:
    state[idx] += 1
  return state

def queue_items_factory(buttons):
  def get_items(state, clicks = 0, actions = []):
    return list(map(lambda x: { 'state': state.copy(), 'clicks': clicks, "button": x, "actions": actions }, buttons))
  return get_items

def exec():
  lines = []
  def process(line):
    nonlocal lines
    if line == "\n":
      return
    lines.append(line[:-1])

  file.processFile(filepath, process)

  machines = list(map(preprocess_item, lines))

  for i, machine in enumerate(machines):
    get_items = queue_items_factory(machine['buttons'])
    queue = get_items([0 for i in range(len(machine['joltage']))])
    print("processed", machine, queue)
    min_clicks = None
    roundd = 0
    while min_clicks is None:
      # print(len(queue), min_clicks)
      item = queue.pop(0)
      new_state = get_new_state(item)
      print(machine['joltage'], item['button'], new_state, item['actions'])
      if new_state == machine['joltage']:
        min_clicks = item['clicks']

      queue.extend(get_items(new_state, item['clicks'] + 1, item['actions'] + [item['button']]))
      roundd += 1
      if roundd > 200:
        break
    # machine['min_clicks'] = min_clicks
exec()
