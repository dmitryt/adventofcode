function checkSubarraySum(nums, k) {
  if (nums.length < 2) {
    return false;
  }
  for (let win = 2; win <= nums.length; win++) {
    let sum = 0;
    for(let i = 0; i < nums.length; i++) {
      sum += nums[i];
      console.log(i, sum);
      if (i >= win) {
        sum -= nums[i - win];
      }
      if (sum % k === 0 && i >= win - 1) {
        return true;
      }
    }
  }

  return false;
}

// console.log(1, checkSubarraySum([23,2,4,6,7], 6));
// console.log(2, checkSubarraySum([1,2,3], 5));
// console.log(3, checkSubarraySum([5,0,0,3], 3));
console.log(4, checkSubarraySum([0,3], 2));
// console.log(5, checkSubarraySum([5,3,4,2], 19));
// console.log(6, checkSubarraySum([69,25,72,22,28,8,78,62,33,18,46,57,98,97,65,40,6,9,82,94,71,93,34,31,20], 37));
// console.log(7, checkSubarraySum([69,32,49] , 50));
