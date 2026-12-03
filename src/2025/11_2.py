from utils import file
import sys

filepath = 'input/11.txt'

def exec():
  lines = []
  def process(line):
    nonlocal lines
    if line == "\n":
      return
    lines.append(line[:-1])

  file.processFile(filepath, process)

  nodes = {}
  for line in lines:
    (node, children) = line.split(": ")
    nodes[node] = children.split(" ")

  stack = [{ "node": "svr", "visited": {}}]
  counter = 0
  while len(stack) > 0:
    args = stack.pop()
    node = args["node"]
    visited = args["visited"].copy()
    if visited.get(node):
      continue
    visited[node] = True
    if node == "out":
      if visited.get("dac") and visited.get("fft"):
        counter += 1
        print(counter, args)
      continue
    stack.extend(list(map(lambda x: { "node": x, "visited": visited }, nodes[node])))

    print(visited)

exec()
