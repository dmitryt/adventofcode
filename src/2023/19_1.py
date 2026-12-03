import re
from pprint import pprint
from utils import file

filepath = 'input/19.txt'

# {x=787,m=2655,a=1222,s=2876}
def process_entry(s: str) -> list:
  res = {}
  for pair in s[1:-1].split(','):
    k,v = pair.split('=')
    res[k] = int(v)
  return res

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
  
  def check_entry(self, entry: dict) -> bool:
    oper = self.condition['oper']
    incoming_value = entry[self.condition['key']]
    if oper == '>':
      return incoming_value > self.condition['value']
    elif oper == '<':
      return incoming_value < self.condition['value']
    
    return incoming_value == self.condition['value']

  def exec(self, entry: dict) -> str:
    if self.condition is None or self.check_entry(entry):
      return self.result

  def __repr__(self) -> str:
    return "Rule: " + self.result + " " + str(self.condition)

class Workflow:
  def __init__(self, expr: str) -> None:
    self.name, self.rules = self.prepare(expr)

  def prepare(self, expr: str) -> list:
    idx = expr.index('{')
    return expr[:idx], [Rule(input) for input in expr[idx + 1:-1].split(',')]

  def exec(self, entry: list) -> str:
    for rule in self.rules:
      res = rule.exec(entry)
      if res is not None:
        return res
      
    return None

  def __repr__(self) -> str:
    return "Workflow: " + self.name + " " + str(self.rules)

def exec():
  result = 0
  store = {}
  workflows, entries = file.read(filepath).split('\n\n')
  
  for input in workflows.split('\n'):
    wf = Workflow(input)
    store[wf.name] = wf

  for input in entries.split('\n'):
    entry = process_entry(input)
    step = 'in'
    while step != 'A' and step != 'R':
      if step not in store:
        print("Unacceptable key", step)
        break
      step = store[step].exec(entry)
    if step == 'A':
      result += sum(entry.values())
  print("Result:", result)

exec()