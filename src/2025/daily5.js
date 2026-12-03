function nok(min, max) {
  while (true) {
    const nextMin = max % min;
    if (nextMin === 0) {
      return min;
    }
    min = nextMin;
  }

  return 1;
}

function nthMagicalNumber(n, a, b) {
  [a, b].sort((a, b) => a - b);
  const min = a;
  const max = b;
  // precise value, which includes values of max
  const maxRange = min * n;
  // amount of max in this range
  const amountOfMax = Math.ceil(maxRange / max);
  // amount of max overlaped values
  const nokValue = nok(min, max);
  const nod = min * max / nokValue;
  const amountOverlaped = Math.ceil(maxRange / nod);

  let cnt = amountOfMax - amountOverlaped;
  for (let i = maxRange;i>0;i-=nokValue) {
    if (i % a === 0 || i % b === 0) {
      cnt--;
    }
    if (cnt === -1) {
      return i;
    }
  }
  return -1;
}

console.log(nthMagicalNumber(5 , 2 , 3));
console.log(nthMagicalNumber(2 , 2 , 3));
console.log(nthMagicalNumber(4 , 5 , 5));
console.log(nthMagicalNumber(3 , 2 , 4));
console.log(nthMagicalNumber(10 , 6 , 9));
