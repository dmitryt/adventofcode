from utils import file
import math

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

  stack = ["you"]
  counter = 0
  while len(stack) > 0:
    node = stack.pop()
    if node == "out":
      counter += 1
      continue
    stack.extend(nodes[node])

  print(counter)

exec()
