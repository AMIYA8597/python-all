3842. Toggle Light Bulbs


You are given an array bulbs of integers between 1 and 100.

There are 100 light bulbs numbered from 1 to 100. All of them are switched off initially.

For each element bulbs[i] in the array bulbs:

If the bulbs[i]th light bulb is currently off, switch it on.
Otherwise, switch it off.
Return the list of integers denoting the light bulbs that are on in the end, sorted in ascending order. If no bulb is on, return an empty list.

 

Example 1:

Input: bulbs = [10,30,20,10]

Output: [20,30]

Explanation:

The bulbs[0] = 10th light bulb is currently off. We switch it on.
The bulbs[1] = 30th light bulb is currently off. We switch it on.
The bulbs[2] = 20th light bulb is currently off. We switch it on.
The bulbs[3] = 10th light bulb is currently on. We switch it off.
In the end, the 20th and the 30th light bulbs are on.
Example 2:

Input: bulbs = [100,100]

Output: []

Explanation:

The bulbs[0] = 100th light bulb is currently off. We switch it on.
The bulbs[1] = 100th light bulb is currently on. We switch it off.
In the end, no light bulb is on.
 

Constraints:

1 <= bulbs.length <= 100
1 <= bulbs[i] <= 100
















class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        s = set()

        for b in bulbs:
            if b in s:
                s.remove(b)
            else:
                s.add(b)

        return sorted(s)














class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = [False]*101
        for b in bulbs:
            on[b] = not on[b]
        return [i for i, x in enumerate(on) if x]
















class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        state = set()
        for b in bulbs:
            if b in state:
                state.remove(b)  # was on, switch off
            else:
                state.add(b)     # was off, switch on
        return sorted(state)





















class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        dic = {}
        for i in bulbs:
            if i not in dic:
                dic[i] = 1
            else:
                dic[i] = 1 - dic[i]
        ans = []
        for i in dic:
            if dic[i] == 1:
                ans.append(i)
            
        return sorted(ans)



















class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = [False] * 101
        for bulb in bulbs:
            on[bulb] = not on[bulb]
        return [bulb for bulb in range(1, 101) if on[bulb]]
