3964. Minimum Lights to Illuminate a Road


You are given an integer array lights of length n, representing positions 0 through n - 1 on a road.

For each position i:

If lights[i] = v, where v > 0, there is a working bulb at position i that illuminates every position from max(0, i - v) to min(n - 1, i + v), inclusive.
If lights[i] = 0, there is no working bulb at position i.
A position is visible if it is illuminated by at least one working bulb.

You may install additional bulbs at any positions. Each additional bulb installed at position j illuminates positions from max(0, j - 1) to min(n - 1, j + 1), inclusive.

Return the minimum number of additional bulbs required to make every position on the road visible.

 

Example 1:

Input: lights = [0,0,0,0]

Output: 2

Explanation:

One optimal placement is:

Install an additional bulb at position 1, illuminating positions [0, 1, 2].
Install an additional bulb at position 3, illuminating positions [2, 3].
Therefore, the minimum number of additional bulbs required is 2.

Example 2:

Input: lights = [0,0,0,2,0]

Output: 1

Explanation:

Since lights[3] = 2, the working bulb at position 3 illuminates positions [1, 2, 3, 4].
Installing an additional bulb at position 1 illuminates positions [0, 1, 2], making every position visible.
Therefore, the minimum number of additional bulbs required is 1.
 

Constraints:

1 <= n == lights.length <= 105
0 <= lights[i] <= n

























class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)

        # Find the rightmost position illuminated by existing bulbs
        right = [-1] * n

        for i, v in enumerate(lights):
            if v > 0:
                end = min(n - 1, i + v)
                right[i] = end

        # Calculate maximum coverage from existing bulbs
        max_reach = [-1] * n
        farthest = -1

        for i in range(n):
            if lights[i] > 0:
                farthest = max(farthest, min(n - 1, i + lights[i]))
            max_reach[i] = farthest

        ans = 0
        i = 0

        while i < n:
            if max_reach[i] >= i:
                i = max_reach[i] + 1
            else:
                # Install a bulb at i + 1 if possible
                ans += 1
                i += 3

        return ans




























class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)

        diff = [0] * (n + 1)

        # Mark the coverage of all existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)

                diff[l] += 1
                diff[r + 1] -= 1

        ans = 0
        coverage = 0
        i = 0

        while i < n:
            coverage += diff[i]

            if coverage > 0:
                i += 1
            else:
                ans += 1

                # Place a new bulb at i + 1
                pos = min(i + 1, n - 1)

                # New bulb illuminates [pos-1, pos+1]
                # Move to the first position beyond its range
                i = pos + 2

        return ans
