3500. Minimum Cost to Divide Array Into Subarrays


You are given two integer arrays, nums and cost, of the same size, and an integer k.

You can divide nums into subarrays. The cost of the ith subarray consisting of elements nums[l..r] is:

(nums[0] + nums[1] + ... + nums[r] + k * i) * (cost[l] + cost[l + 1] + ... + cost[r]).
Note that i represents the order of the subarray: 1 for the first subarray, 2 for the second, and so on.

Return the minimum total cost possible from any valid division.

 

Example 1:

Input: nums = [3,1,4], cost = [4,6,6], k = 1

Output: 110

Explanation:

The minimum total cost possible can be achieved by dividing nums into subarrays [3, 1] and [4].
The cost of the first subarray [3,1] is (3 + 1 + 1 * 1) * (4 + 6) = 50.
The cost of the second subarray [4] is (3 + 1 + 4 + 1 * 2) * 6 = 60.
Example 2:

Input: nums = [4,8,5,1,14,2,2,12,1], cost = [7,2,8,4,2,2,1,1,2], k = 7

Output: 985

Explanation:

The minimum total cost possible can be achieved by dividing nums into subarrays [4, 8, 5, 1], [14, 2, 2], and [12, 1].
The cost of the first subarray [4, 8, 5, 1] is (4 + 8 + 5 + 1 + 7 * 1) * (7 + 2 + 8 + 4) = 525.
The cost of the second subarray [14, 2, 2] is (4 + 8 + 5 + 1 + 14 + 2 + 2 + 7 * 2) * (2 + 2 + 1) = 250.
The cost of the third subarray [12, 1] is (4 + 8 + 5 + 1 + 14 + 2 + 2 + 12 + 1 + 7 * 3) * (1 + 2) = 210.
 

Constraints:

1 <= nums.length <= 1000
cost.length == nums.length
1 <= nums[i], cost[i] <= 1000
1 <= k <= 1000





































class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)

        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        total_cost = prefix_cost[n]

        # dp[i]: minimum cost of partitioning
        # first i elements, treating all segments as non-final.
        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for j in range(i):
                segment_cost = prefix_cost[i] - prefix_cost[j]

                current = (
                    dp[j]
                    + prefix_nums[i] * segment_cost
                    + k * (total_cost - prefix_cost[i])
                )

                dp[i] = min(dp[i], current)

        # Remove the extra penalty for the final segment
        # using a separate final-segment transition.
        ans = float('inf')

        for j in range(n):
            segment_cost = total_cost - prefix_cost[j]

            ans = min(
                ans,
                dp[j] + prefix_nums[n] * segment_cost
            )

        return ans + k * total_cost















class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        base = k * sum(cost)
        ms = [0]
        bs = [0]
        head = 0
        sn = sc = ans = 0

        for x, w in zip(nums, cost):
            sn += x
            sc += w

            val = ms[head] * sn + bs[head]
            while len(ms) - head > 1:
                nxt = ms[head + 1] * sn + bs[head + 1]
                if nxt <= val:
                    head += 1
                    val = nxt
                else:
                    break

            ans = sn * sc + base + val
            m = -sc
            b = ans - k * sc

            while len(ms) - head > 1:
                m1, b1 = ms[-1], bs[-1]
                m2, b2 = ms[-2], bs[-2]
                if (b1 - b2) * (m1 - m) >= (b - b1) * (m2 - m1):
                    ms.pop()
                    bs.pop()
                else:
                    break

            ms.append(m)
            bs.append(b)

        return ans























class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        base_cost = k * sum(cost)

        # Monotonic deque of lines y = m * x + b (stored in preallocated arrays).
        # Slopes `slopes` increase monotonically as `w` increases, and query points
        # `prefix_nums` increase monotonically because `nums` elements are positive.
        slopes = [0] * (n + 1)
        intercepts = [0] * (n + 1)
        head = 0
        tail = 1  # Slot 0 holds the initial line y = 0.

        prefix_nums = 0
        prefix_cost = 0
        best = 0
        k_neg = -k  # Hoisted to avoid negating k on every iteration.

        for num, w in zip(nums, cost):
            prefix_nums += num
            prefix_cost += w

            # Pop lines from the front while the next line gives <= value at `prefix_nums`.
            while tail - head > 1:
                cur_val = slopes[head] * prefix_nums + intercepts[head]
                nxt_val = slopes[head + 1] * prefix_nums + intercepts[head + 1]
                if nxt_val <= cur_val:
                    head += 1
                else:
                    break

            best = prefix_nums * prefix_cost + base_cost + slopes[head] * prefix_nums + intercepts[head]

            # Add new line for the next step: slope = -prefix_cost, intercept = best - k * prefix_cost.
            m = -prefix_cost
            b = best + k_neg * prefix_cost

            # Pop lines from the back that become redundant (cross-product check avoids division).
            while tail - head > 1:
                m1, b1 = slopes[tail - 2], intercepts[tail - 2]
                m2, b2 = slopes[tail - 1], intercepts[tail - 1]
                if (b2 - b1) * (m2 - m) >= (b - b2) * (m1 - m2):
                    tail -= 1
                else:
                    break

            slopes[tail] = m
            intercepts[tail] = b
            tail += 1

        return best

























class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n, base = len(nums), k * sum(cost)
        ms, bs = [0]*(n+1), [0]*(n+1)
        h, t = 0, 1
        sn = sc = ans = 0

        for x, w in zip(nums, cost):
            sn += x
            sc += w
            while t-h > 1 and ms[h+1]*sn+bs[h+1] <= ms[h]*sn+bs[h]: h += 1
            ans = sn*sc + base + ms[h]*sn + bs[h]
            m, b = -sc, ans-k*sc
            while t-h > 1 and (bs[t-1]-bs[t-2])*(ms[t-1]-m) >= (b-bs[t-1])*(ms[t-2]-ms[t-1]): t -= 1
            ms[t], bs[t] = m, b
            t += 1

        return ans





















class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        base_cost = k * sum(cost)

        # Monotonic deque of lines y = m * x + b (stored in preallocated arrays).
        # Slopes `slopes` increase monotonically as `w` increases, and query points
        # `prefix_nums` increase monotonically because `nums` elements are positive.
        slopes = [0] * (n + 1)
        intercepts = [0] * (n + 1)
        head = 0
        tail = 1  # Slot 0 holds the initial line y = 0.

        prefix_nums = 0
        prefix_cost = 0
        best = 0
        k_neg = -k  # Hoisted to avoid negating k on every iteration.

        for num, w in zip(nums, cost):
            prefix_nums += num
            prefix_cost += w

            # Pop lines from the front while the next line gives <= value at `prefix_nums`.
            while tail - head > 1:
                cur_val = slopes[head] * prefix_nums + intercepts[head]
                nxt_val = slopes[head + 1] * prefix_nums + intercepts[head + 1]
                if nxt_val <= cur_val:
                    head += 1
                else:
                    break

            best = prefix_nums * prefix_cost + base_cost + slopes[head] * prefix_nums + intercepts[head]

            # Add new line for the next step: slope = -prefix_cost, intercept = best - k * prefix_cost.
            m = -prefix_cost
            b = best + k_neg * prefix_cost

            # Pop lines from the back that become redundant (cross-product check avoids division).
            while tail - head > 1:
                m1, b1 = slopes[tail - 2], intercepts[tail - 2]
                m2, b2 = slopes[tail - 1], intercepts[tail - 1]
                if (b2 - b1) * (m2 - m) >= (b - b2) * (m1 - m2):
                    tail -= 1
                else:
                    break

            slopes[tail] = m
            intercepts[tail] = b
            tail += 1

        return best






















from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        base = k * sum(cost)
        ms = [0]
        bs = [0]
        head = 0
        sn = sc = ans = 0

        for x, w in zip(nums, cost):
            sn += x
            sc += w

            # Advance head while the next line is better or equal at sn.
            nxt_idx = head + 1
            n_lines = len(ms)
            cur_val = ms[head] * sn + bs[head]
            while nxt_idx < n_lines:
                nxt_val = ms[nxt_idx] * sn + bs[nxt_idx]
                if nxt_val <= cur_val:
                    head = nxt_idx
                    nxt_idx += 1
                    cur_val = nxt_val
                else:
                    break

            ans = sn * sc + base + cur_val
            m = -sc
            b = ans - k * sc

            # Maintain lower hull; keep at least 2 lines before popping.
            while len(ms) - head > 1:
                m1, b1 = ms[-1], bs[-1]
                if (b1 - bs[-2]) * (m1 - m) >= (b - b1) * (ms[-2] - m1):
                    ms.pop()
                    bs.pop()
                else:
                    break

            ms.append(m)
            bs.append(b)

        return ans
