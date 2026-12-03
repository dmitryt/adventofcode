function minimumTotal(triangle) {
  for (let i = 1; i < triangle.length; i++) {
    for (let j = 0; j < triangle[i].length; j++) {
      const indexes = [];
      if (j > 0) {
        indexes.push(j - 1);
      }
      if (j < triangle[i].length - 1) {
        indexes.push(j);
      }
      triangle[i][j] += Math.min(...indexes.map((idx) => triangle[i - 1][idx]));
    }
  }
  return Math.min(...triangle.slice(-1)[0]);
}

console.log(minimumTotal([[2],[3,4],[6,5,7],[4,1,8,3]]));
