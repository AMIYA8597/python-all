2256. Minimum Average Difference


You are given a 0-indexed integer array nums of length n.

The average difference of the index i is the absolute difference between the average of the first i + 1 elements of nums and the average of the last n - i - 1 elements. Both averages should be rounded down to the nearest integer.

Return the index with the minimum average difference. If there are multiple such indices, return the smallest one.

Note:

The absolute difference of two numbers is the absolute value of their difference.
The average of n elements is the sum of the n elements divided (integer division) by n.
The average of 0 elements is considered to be 0.
 

Example 1:

Input: nums = [2,5,3,9,5,3]
Output: 3
Explanation:
- The average difference of index 0 is: |2 / 1 - (5 + 3 + 9 + 5 + 3) / 5| = |2 / 1 - 25 / 5| = |2 - 5| = 3.
- The average difference of index 1 is: |(2 + 5) / 2 - (3 + 9 + 5 + 3) / 4| = |7 / 2 - 20 / 4| = |3 - 5| = 2.
- The average difference of index 2 is: |(2 + 5 + 3) / 3 - (9 + 5 + 3) / 3| = |10 / 3 - 17 / 3| = |3 - 5| = 2.
- The average difference of index 3 is: |(2 + 5 + 3 + 9) / 4 - (5 + 3) / 2| = |19 / 4 - 8 / 2| = |4 - 4| = 0.
- The average difference of index 4 is: |(2 + 5 + 3 + 9 + 5) / 5 - 3 / 1| = |24 / 5 - 3 / 1| = |4 - 3| = 1.
- The average difference of index 5 is: |(2 + 5 + 3 + 9 + 5 + 3) / 6 - 0| = |27 / 6 - 0| = |4 - 0| = 4.
The average difference of index 3 is the minimum average difference so return 3.
Example 2:

Input: nums = [0]
Output: 0
Explanation:
The only index is 0 so return 0.
The average difference of index 0 is: |0 / 1 - 0| = |0 - 0| = 0.
 

Constraints:

1 <= nums.length <= 105
0 <= nums[i] <= 105
























class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)

        left_sum = 0
        min_diff = float('inf')
        result = 0

        for i in range(n):
            left_sum += nums[i]

            left_avg = left_sum // (i + 1)

            right_count = n - i - 1

            if right_count == 0:
                right_avg = 0
            else:
                right_avg = (total_sum - left_sum) // right_count

            avg_diff = abs(left_avg - right_avg)

            if avg_diff < min_diff:
                min_diff = avg_diff
                result = i

        return result






















class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        size = len(nums)
        total = sum(nums)
        prefix = 0
        best_index = 0
        best_difference = float("inf")
        for index, value in enumerate(nums):
            prefix += value
            left = prefix // (index + 1)
            right_size = size - index - 1
            right = (total - prefix) // right_size if right_size else 0
            difference = abs(left - right)
            if difference < best_difference:
                best_index = index
                best_difference = difference
                if difference == 0:
                    break
        return best_index





















class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        m = float('inf')
        p = 0
        f = sum(nums)
        ans = 0

        for i in range(n):
            p += nums[i]
            f -= nums[i]

            left = p // (i+1)

            if i == n-1:
                right = 0
            else:
                right = f // (n-1-i)

            diff = abs(left - right)

            if diff == 0:
                return i

            if diff < m:
                m = diff
                ans = i

        return ans
























class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        sumleft, sumright, lengthright, lengthleft, min, ind, = 0, sum(nums), len(nums), 0, 9999999, 0
        for i in range(len(nums)):
            sumleft += nums[i]
            sumright -= nums[i]
            lengthleft+=1
            lengthright-=1
            if lengthright!=0:
                val = (abs(sumleft//lengthleft - sumright//lengthright))
            else:
                val = (abs(sumleft//lengthleft))
            if val<min:
                min=val
                ind = i
        return ind




















class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        l = len(nums)
        total_sum = sum(nums)
        s = nums[0]
        s_len = 1
        r = total_sum-s
        r_len = l-s_len

        if len(nums) == 1:
            min_avg_diff = nums[0]
        else:
            min_avg_diff = abs(int(s) - int((r)/(r_len)))

        min_avg_diff_ind = 0
    
        for i in range(1,l):
            s += nums[i]
            s_len +=1
        
            if l-s_len == 0:
                diff = int(s/l)
            else:
                diff = abs(int(s/s_len) - int((total_sum - s)/(l-s_len)))
            if diff < min_avg_diff:
                min_avg_diff = diff
                min_avg_diff_ind = i
        return min_avg_diff_ind




















class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        prefix_sum = 0
        
        min_diff = float('inf')
        min_index = 0
        
        for i in range(n):
            prefix_sum += nums[i]
            suffix_sum = total_sum - prefix_sum
            
            left_avg = prefix_sum // (i + 1)
            right_count = n - i - 1
            right_avg = (suffix_sum // right_count) if right_count > 0 else 0
            
            diff = abs(left_avg - right_avg)
            
            if diff < min_diff:
                min_diff = diff
                min_index = i
                
        return min_index























class _reference_ordinal_base:

    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        n = len(nums)
        prefix = 0
        best_index = 0
        best_diff = float('inf')
        for i in range(n):
            prefix += nums[i]
            left_avg = prefix // (i + 1)
            remaining_count = n - i - 1
            if remaining_count > 0:
                right_avg = (total - prefix) // remaining_count
            else:
                right_avg = 0
            diff = abs(left_avg - right_avg)
            if diff < best_diff:
                best_diff = diff
                best_index = i
        return best_index
_reference_ordinal_count = 0
_reference_ordinal_depth = 0
class Solution(_reference_ordinal_base):
    def minimumAverageDifference(self, nums):
        global _reference_ordinal_count, _reference_ordinal_depth
        _reference_ordinal_outer = _reference_ordinal_depth == 0
        _reference_ordinal_depth += 1
        try:
            _reference_ordinal_answer = super().minimumAverageDifference(nums)
        finally:
            _reference_ordinal_depth -= 1
        if _reference_ordinal_outer:
            _reference_ordinal_count += 1
        return _reference_ordinal_answer




































class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        pref = 0
        min_diff = float('inf')
        best_idx = 0

        for i, val in enumerate(nums):
            pref += val
            left_avg = pref // (i + 1)
            right_avg = (total - pref) // (n - i - 1) if i < n - 1 else 0
            diff = abs(left_avg - right_avg)
            if diff < min_diff:
                min_diff = diff
                best_idx = i

        return best_idx
