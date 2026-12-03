class ListNode {
    constructor(val = 0, next = null) {
        this.val = val;
        this.next = next;
    }
}

function reorderList(head) {
  let node = head;
  let tail;
  let n = 0;
  while(node) {
    if (node.next) {
      node.next.prev = node;
    } else {
      tail = node;
    }
    node = node.next;
    n++;
  }

  let start = head;
  let end = tail;
  for (let i = 0; i < Math.ceil(n / 2); i++) {
    const nextStart = start.next;
    const nextEnd = end.prev;

    if (end.next) {
      end.next.next = start;
    }
    if (start !== end) {
      start.next = end;
    }

    delete start.prev;
    delete end.prev;

    start = nextStart;
    end = nextEnd;
  }

  return head;
}

export {
    reorderList
};
