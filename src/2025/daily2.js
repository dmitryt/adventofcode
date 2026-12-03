function minimumMoves(grid) {
  const zeros = [];
  const donors = [];
  for (let i = 0; i < grid.length; i++) {
    for (let j = 0; j < grid[i].length; j++) {
      if (grid[i][j] === 0) {
        zeros.push([i, j]);
      } else if (grid[i][j] > 1) {
        donors.push([i, j, grid[i][j]]);
      }
    }
  }

  const distances = donors.map(d => {
    return {stones: d[2], d: zeros.map(z => Math.abs(z[0] - d[0]) + Math.abs(z[1] - d[1]) )};
  });

  let minDistance = Number.POSITIVE_INFINITY;
  const queue = [{ sum: 0, distances }];

  while (queue.length > 0) {
    let { sum, distances } = queue.pop();
    distances = distances.filter(({ stones }) => stones > 1);
    if (distances.length === 0) {
      if (sum < minDistance) {
        minDistance = sum;
      }
      continue;
    }
    for (let j = 0; j < distances[0].d.length; j++) {
      for (let i = 0; i < distances.length; i++) {
        queue.push({
          sum: sum + distances[i].d[j],
          distances: distances.map((d, m) => ({
            stones: m === i ? d.stones - 1 : d.stones,
            d: d.d.filter((d, k) => k !== j),
          })),
        });
      }
    }
  }

  return minDistance;
}

console.log(minimumMoves([[0, 2, 1], [1, 0, 4], [1, 0, 0]]));
console.log(minimumMoves([[0,0,1],[1,0,4],[1,1,1]]));
console.log(minimumMoves([[0,2,1],[1,1,1],[1,1,1]]));
console.log(minimumMoves([[0,0,0],[9,0,0],[0,0,0]]));
console.log(minimumMoves([[6,0,0],[1,0,0],[1,0,1]]));
console.log(minimumMoves([[0,0,0],[7,0,1],[0,0,1]]));
