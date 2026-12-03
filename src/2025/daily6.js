function nextPermutation(nums) {
  if (nums.length <= 1) {
    return nums;
  }
  let pivot = -1;
  for (let i = nums.length - 2; i >=0; i--) {
    const [cur, next] = [nums[i], nums[i + 1]];
    if (next > cur) {
      pivot = i;
      break;
    }
  }

  // sorting the rest
  const end = Math.floor((nums.length + pivot) / 2);
  let nextMaxIndex;
  for (let i = pivot + 1; i < nums.length; i++) {
    // swap
    if (i <= end) {
      [nums[i], nums[nums.length - i + pivot]] = [nums[nums.length - i + pivot], nums[i]];
    }
    if (nums[i] > nums[pivot] && nextMaxIndex === undefined) {
      nextMaxIndex = i;
    }
  }

  if (nextMaxIndex !== undefined) {
    [nums[pivot], nums[nextMaxIndex]] = [nums[nextMaxIndex], nums[pivot]];
  }

  return nums;
}

// console.log(nextPermutation([4,1,5,2]));
// console.log(nextPermutation([2,3,1,3]));
// console.log(nextPermutation([1,5,1,1]));
// console.log(nextPermutation([5,3,4,2]));
// console.log(nextPermutation([1,4,3,2]));
console.log(nextPermutation([4,3,2,1]));
