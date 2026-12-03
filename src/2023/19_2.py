import re
from pprint import pprint
from functools import reduce
from utils import file

filepath = 'input/19_dev.txt'

class Rule:
  def __init__(self, expr: str) -> None:
    pairs = expr.split(':')
    self.result = pairs.pop()
    self.condition = self.prepare_condition(pairs[0]) if len(pairs) > 0 else None

  def prepare_condition(self, input: str) -> dict:
    if input is None:
      return None
    idx = re.search(r'[<=>]', input).start()
    return {
      'key': input[:idx],
      'oper': input[idx],
      'value': int(input[idx + 1:]),
    }

  def gen_ranges(self, ranges: dict) -> dict:
    oper = self.condition['oper']
    key = self.condition['key']
    rule_ranges = ranges[key]

    if oper == '>':
      start = self.condition['value'] + 1
      end = rule_ranges[1]
      return None if start > end else {**ranges, **{key: [start, end]}}

    elif oper == '<':
      start = rule_ranges[0]
      end = self.condition['value'] - 1
      return None if start > end else {**ranges, **{key: [start, end]}}

    return None

  def exec(self, ranges: dict) -> str:
    if self.condition is None:
      return (self.result, ranges.copy())

    ranges = self.gen_ranges(ranges)
    if ranges is not None:
      return (self.result, ranges)

    return None

  def __repr__(self) -> str:
    return "Rule: " + self.result + " " + str(self.condition)

class Workflow:
  def __init__(self, expr: str) -> None:
    self.name, self.rules = self.prepare(expr)

  def prepare(self, expr: str) -> list:
    idx = expr.index('{')
    return expr[:idx], [Rule(input) for input in expr[idx + 1:-1].split(',')]

  def exec(self, ranges: dict) -> list:
    result = []
    for rule in self.rules:
      res = rule.exec(ranges)
      if res is not None:
        result.append(res)

    return result

  def __repr__(self) -> str:
    return "Workflow: " + self.name + " " + str(self.rules)

def exec():
  result = 0
  store = {}
  workflows = file.read(filepath).split('\n\n')[0]

  for input in workflows.split('\n'):
    wf = Workflow(input)
    store[wf.name] = wf

  input_ranges = {
    'x': [1, 4000],
    'm': [1, 4000],
    'a': [1, 4000],
    's': [1, 4000],
  }

  queue = [('in', input_ranges)]
  while len(queue) > 0:
    step, ranges = queue.pop()
    if step == 'A':
      result += reduce(lambda x, y: x * y, [r[1] - r[0] + 1 for r in ranges.values()])
      continue
    if step == 'R':
      continue
    if step not in store:
      print("Unacceptable key", step)
      break
    queue += store[step].exec(ranges)
  print("Result:", result)

exec()