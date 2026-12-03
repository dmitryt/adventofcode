class TrieNode {
  constructor() {
    this.children = new Map();
    this.isString = false;
  }
}

class Trie {
  constructor() {
    this.root = new TrieNode();
  }

  insert(stringToInsert) {
    let node = this.root;
    for (let c of stringToInsert) {
      if (!node.children.has(c)) {
        node.children.set(c, new TrieNode());
      }
      node = node.children.get(c);
    }
    node.isString = true;
  }

  search(stringToSearch) {
    let node = this.root;
    for (let c of stringToSearch) {
      if (!node.children.has(c)) {
        return false;
      }
      node = node.children.get(c);
    }
    return node.isString;
  }

  startsWith(prefix) {
    let node = this.root;
    for (let c of prefix) {
      if (!node.children.has(c)) {
        return false;
      }
      node = node.children.get(c);
    }
    return true;
  }

  removeCharacters(stringToDelete) {
    let node = this.root;
    const childList = [];

    for (let c of stringToDelete) {
      childList.push(node);
      node = node.children.get(c);
    }

    for (let i = childList.length - 1; i >= 0; i--) {
      const parent = childList[i];
      const childChar = stringToDelete.charAt(i);
      const target = parent.children.get(childChar);

      if (target.children.size > 0) {
        return;
      }
      parent.children.delete(childChar);
    }
  }
}


function findStrings(grid, words) {
  const result = new Set();
  const trie = new Trie();
  for (const word of words) {
    trie.insert(word);
  }
  const dirs = [[0, 1], [1, 0], [0, -1], [-1, 0]];
  for (let i = 0; i < grid.length; i++) {
    for (let j = 0; j < grid[i].length; j++) {
      const queue = dirs.map((dir) => ({ word: grid[i][j], lastCharIndex: [i, j], dir }));
      while (queue.length > 0) {
        const { word, dir, lastCharIndex } = queue.shift();
        if (!trie.startsWith(word)) {
          continue;
        }
        if (trie.search(word)) {
          result.add(word);
        }
        const [ni, nj] = [lastCharIndex[0] + dir[0], lastCharIndex[1] + dir[1]];
        const isOutOfRange = ni < 0 || nj < 0 || ni > grid.length - 1 || nj > grid[ni].length - 1;
        if (!isOutOfRange) {
          const items = dirs.filter((d) => {
            const isMoveBack = (d[0] + dir[0]) === 0 && (d[1] + dir[1]) === 0;
            return !isMoveBack;
          });
          items.forEach((dir) => {
            queue.push({ dir, lastCharIndex: [ni, nj], word: word + grid[ni][nj] });
          });
        }
      }
    }
  }

  return [...result];
}

export {
    findStrings
}

console.log(findStrings([
  ["C","S","L","I","M"],
  ["O","I","L","M","O"],
  ["O","L","I","E","O"],
  ["R","T","A","S","N"],
  ["S","I","T","A","C"],
], ["SLIME","SAILOR","MATCH","COCOON"]))
console.log(findStrings([["C","S","L","I","M"],["O","I","B","M","O"],["O","L","U","E","O"],["N","L","Y","S","N"],["S","I","N","E","C"]] , ["BUY","STUFF","ONLINE","NOW"]));
// console.log(findStrings([
//   ["Z","U","Y","O","A","Y","Z","W","U","W","T"],
//   ["Y","O","M","T","V","L","Y","V","E","B","Z"],
//   ["V","E","R","L","I","V","R","Y","K","W","H"],
// ] , ["AVI","TOT"]));
