Next Permutation
A permutation of an array of integers is an arrangement of its members into a sequence or linear order.

For example, for arr = [1,2,3], the following are all the permutations of arr:

[1,2,3], [1,3,2], [2,1,3], [2,3,1], [3,1,2], [3,2,1].

The next permutation of an array of integers is the next lexicographically greater permutation of its integers.

More formally, if all the permutations of the array are sorted in lexicographical order, then the next permutation of that array is the permutation that follows it in the sorted order.

If such arrangement is not possible (i.e., the array is the last permutation), then rearrange it to the lowest possible order (i.e., sorted in ascending order).

The input array may contain duplicate elements. You must rearrange the numbers in-place and use only constant extra memory.

Example 1:
Input: nums = [1,2,3]

Output: [1,3,2]

Explanation:

The next permutation of [1,2,3] is [1,3,2].

Example 2:
Input: nums = [3,2,1]

Output: [1,2,3]

Explanation:

[3,2,1] is the last permutation. So we return the first: [1,2,3].

Now Your Turn!
Pick the correct output for the given input
Input: nums = [1,1,5]


[1, 5, 1]

[1, 1, 5]

[5, 1, 1]

[1, 1, 5]
Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

Constraints:
1 <= nums.length <= 100
0 <= nums[i] <= 100




















from typing import List


class Solution:

  def nextPermutation(self, nums: List[int]) -> None:
    n = len(nums)
    i = n - 2

    # 1. Find the first decreasing element from the right
    while i >= 0 and nums[i] >= nums[i + 1]:
      i -= 1

    # 2. If found, find the smallest element larger than nums[i] to its right and swap
    if i >= 0:
      j = n - 1
      while nums[j] <= nums[i]:
        j -= 1
      nums[i], nums[j] = nums[j], nums[i]

    # 3. Reverse the subarray to the right of i
    left, right = i + 1, n - 1
    while left < right:
      nums[left], nums[right] = nums[right], nums[left]
      left += 1
      right -= 1