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
  state = item['state'].copy()
  for idx in item['button']:
    state[idx] = "." if state[idx] == "#" else "#"
  return state

def queue_items_factory(buttons):
  def get_items(state, actions = []):
    f_buttons = list(filter(lambda x: x not in actions, buttons))
    return list(map(lambda x: { 'state': state.copy(), 'actions': actions, "button": x }, f_buttons))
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
    lights = machine['lights']
    get_items = queue_items_factory(machine['buttons'])
    queue = get_items(lights)

    print("processing", i)
    min_clicks = None
    while min_clicks is None:
      # print(len(queue), min_clicks)
      item = queue.pop(0)
      new_state = get_new_state(item)
      if "#" not in new_state:
        if min_clicks is None or min_clicks > len(item['actions']) + 1:
          min_clicks = len(item['actions']) + 1
          machines[i]['min_clicks'] = min_clicks
        continue

      if min_clicks is not None and min_clicks < len(item['actions']):
        continue

      queue.extend(get_items(new_state, item['actions'] + [item['button']]))

    print("processed", i, min_clicks)
  print(sum(list(map(lambda x: x['min_clicks'], machines))))
exec()
