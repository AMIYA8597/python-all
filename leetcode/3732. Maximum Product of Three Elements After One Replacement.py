3732. Maximum Product of Three Elements After One Replacement


You are given an integer array nums.

You must replace exactly one element in the array with any integer value in the range [-105, 105] (inclusive).

After performing this single replacement, determine the maximum possible product of any three elements at distinct indices from the modified array.

Return an integer denoting the maximum product achievable.

 

Example 1:

Input: nums = [-5,7,0]

Output: 3500000

Explanation:

Replacing 0 with -105 gives the array [-5, 7, -105], which has a product (-5) * 7 * (-105) = 3500000. The maximum product is 3500000.

Example 2:

Input: nums = [-4,-2,-1,-3]

Output: 1200000

Explanation:

Two ways to achieve the maximum product include:

[-4, -2, -3] → replace -2 with 105 → product = (-4) * 105 * (-3) = 1200000.
[-4, -1, -3] → replace -1 with 105 → product = (-4) * 105 * (-3) = 1200000.
The maximum product is 1200000.
Example 3:

Input: nums = [0,10,0]

Output: 0

Explanation:

There is no way to replace an element with another integer and not have a 0 in the array. Hence, the product of all three elements will always be 0, and the maximum product is 0.

 

Constraints:

3 <= nums.length <= 105
-105 <= nums[i] <= 105

























class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        first = second = 0

        for num in nums:
            x = abs(num)

            if x >= first:
                second = first
                first = x
            elif x > second:
                second = x

        return 10**5 * first * second





















class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = max2 = float('-inf')
        min1 = min2 = float('inf')
        for n in nums:
            if n > max1:
                max1, max2 = n, max1
            elif n > max2:
                max2 = n
            if n < min1:
                min1, min2 = n, min1
            elif n < min2:
                min2 = n
        comparison = (abs(min1 * min2), abs(min1 * max1), abs(max1 * max2))
        return max(comparison) * pow(10, 5)

# PBOI:
# Pen and Paper: Given an integer array nums, you must replace exactly one element in the array with any integer value in the provided range (its huge).
# After performing this single replacement, determine the maximum possible product of any three elements at distinct indices from the modified array.
# Return an integer denoting the maximum product possible.
# Wait, this is the same as the previous problem, the maximum product of three indices, but with a twist. The twist can be reworked into a simplier approach.
# We just find the maximum and minimum product of any three indices, and then mutiply by the max pos or neg value in the range to get the answer, depending on the sign of the product of the three indices.
#
# Brute Force: Triple nested for loop. Then do the constant multiplcation at the end
#
# Optimize: Use DP. The idea is that we iterate once and while doing so, keep track of the three largest and three smallest values, updating on each iteration. Or you sort and take the first and last three.
# You then get 4 products: 3 smallest, 2 smallest and largest, smallest and 2 largest, 3 largest. Then you multiply in the largest value from the range and adjust the sign accordingly.
# Oh, wait! This doesn't work as we need to replace an element in the array with the value! This means that we need to replace the smallest element in our results with the max, in such a way that it yields the largest product.
# In other words, track just the 2 smallest and 2 largest, the third, replaced value is the large one! That just pads 0's lol
# Time Complexity: O(n) or O(n log n), single iteration versus sort
# Space Complexity: O(1)
#
# Implement

























class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        large = nlargest(2, map(abs, nums))
        res = abs(large[0]) * abs(large[1]) * 10**5
        return res























class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = max2 = float("-inf")

        for x in nums:
            x = abs(x)
            if x > max1:
                max2 = max1
                max1 = x
            elif x > max2:
                max2 = x
            

        return max1*max2*10**5





























class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        return abs(reduce(mul, nlargest(2, nums, abs))) * 100_000
