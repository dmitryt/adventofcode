class Trie {
  #storage = {}
  push(word) {
    let level = this.#storage;
    for (let i = 0; i < word.length; i++) {
      const char = word[i];
      if (!level[char]) {
        level[char] = { char, children: {} };
      }
      level = level[char];
      if (i === word.length - 1) {
        level.isWord = true;
      }
    }
  };

  find(s) {
    const result = [];
    const queue = [{ level: this.#storage, index: 0, letters: [], words: [] }];
    while (queue.length > 0) {
      let { level, index, letters, words } = queue.shift();
      if (index > s.length - 1) {
        if (words.length > 0 && letters.length === 0) {
          result.push(words.join(' '));
        }
        continue;
      }
      const char = s[index];
      if (!level[char]) {
        continue;
      }
      level = level[char];
      if (level.isWord) {
        const word = letters.join('') + char;
        console.log("WORD", level, word);
        queue.push({ level: this.#storage, index: index + 1, letters: [], words: [...words, word] });
      }
      queue.push({ level, index: index + 1, letters: [...letters, char], words });
    }

    return result;
  }
}

function wordBreak(s, wordDict) {
  const trie = new Trie();
  for (const w of wordDict) {
    trie.push(w);
  }

  return trie.find(s);
}

// console.log(wordBreak("magiclly" , ["ag","al","icl","mag","magic","ly","lly"]));
// console.log(wordBreak("raincoats" , ["rain","oats","coat","s","rains","oat","coats","c"]));
// console.log(wordBreak("highway" , ["crash","cream","high","highway","low","way"]));
// console.log(wordBreak("robocat" , ["rob","cat","robo","bo","b"]));
console.log(wordBreak("cocomomo" , ["co","mo","coco","momo"]));
