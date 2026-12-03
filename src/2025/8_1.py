from utils import file
import math

filepath = 'input/8.txt'

def to_int_list(l):
  return list(map(lambda x: int(x), l))

def sort_by_distance(obj):
  return obj["d"]

def exec():
  lines = []
  def process(line):
    nonlocal lines
    if line == "\n":
      return
    lines.append(line)

  file.processFile(filepath, process)

  jboxes = list(map(lambda x: to_int_list(x.split(",")), lines))

  distances = []
  for i in range(0, len(jboxes) - 1):
    (x1, y1, z1) = jboxes[i]
    for j in range(i + 1, len(jboxes)):
      (x2, y2, z2) = jboxes[j]
      distances.append({
        "points": (i, j),
        "d": math.pow(x1-x2, 2) + math.pow(y1-y2, 2) + math.pow(z1-z2, 2)
      })

  s_distances = sorted(distances, key=sort_by_distance)

  #  child => parent
  connections = []
  # parent => child
  adj_list = {}
  for i in range(len(jboxes)):
    connections.append(i)
    adj_list[i] = set()

  # print(list(map(lambda x: x["points"], s_distances[:10])))

  for item in s_distances[:1000]:
    new_parent = min(list(map(lambda x: connections[x], item["points"])))
    (i, j) = item["points"]
    children = set(item["points"]) | adj_list[connections[i]] | adj_list[connections[j]] | { connections[i] } | { connections[j] }
    if new_parent in children:
      children.remove(new_parent)

    for child in children:
      connections[child] = new_parent
      adj_list[child] = set()

    adj_list[new_parent] |= children

  result = []
  for k, v in adj_list.items():
    if len(v) > 0:
      result.append(v | {k})
  # print(connections)
  # print(adj_list)
  largest = sorted(result, key=lambda x : len(x), reverse=True)
  print(len(largest[0]) * len(largest[1]) * len(largest[2]))
exec()
