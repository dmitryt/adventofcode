def nok(min, max):
  while True:
    nextMin = max % min;
    if (nextMin == 0):
      return min
    min = nextMin

  return 1;

def nthMagicalNumber(n, a, b):
    min,max = sorted((a, b))
    # precise value, which includes values of max
    maxRange = min * n
    # amount of max in this range
    amountOfMax = maxRange // max
    # amount of max overlaped values
    nokValue = nok(min, max)
    nod = min * max / nokValue
    amountOverlaped = maxRange // nod

    cnt = amountOfMax - amountOverlaped
    i = maxRange
    while i > 0 :
        if i % a == 0 or i % b == 0:
            cnt -= 1
        if cnt == -1:
            return i
        i -= nokValue
    return -1

print(nthMagicalNumber(2 , 2 , 3));
