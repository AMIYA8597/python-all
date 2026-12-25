672. Bulb Switcher II





There is a room with n bulbs labeled from 1 to n that all are turned on initially, and four buttons on the wall. Each of the four buttons has a different functionality where:

Button 1: Flips the status of all the bulbs.
Button 2: Flips the status of all the bulbs with even labels (i.e., 2, 4, ...).
Button 3: Flips the status of all the bulbs with odd labels (i.e., 1, 3, ...).
Button 4: Flips the status of all the bulbs with a label j = 3k + 1 where k = 0, 1, 2, ... (i.e., 1, 4, 7, 10, ...).
You must make exactly presses button presses in total. For each press, you may pick any of the four buttons to press.

Given the two integers n and presses, return the number of different possible statuses after performing all presses button presses.

 

Example 1:

Input: n = 1, presses = 1
Output: 2
Explanation: Status can be:
- [off] by pressing button 1
- [on] by pressing button 2
Example 2:

Input: n = 2, presses = 1
Output: 3
Explanation: Status can be:
- [off, off] by pressing button 1
- [on, off] by pressing button 2
- [off, on] by pressing button 3
Example 3:

Input: n = 3, presses = 1
Output: 4
Explanation: Status can be:
- [off, off, off] by pressing button 1
- [on, off, on] by pressing button 2
- [off, on, off] by pressing button 3
- [off, on, on] by pressing button 4
 

Constraints:

1 <= n <= 1000
0 <= presses <= 1000


















class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1

        n = min(n, 6)
        states = set()

        for mask in range(16):
            # Count how many buttons are selected
            cnt = bin(mask).count('1')

            # Exactly presses operations are required.
            # Repeated presses of the same button cancel in pairs.
            if cnt % 2 == presses % 2 and cnt <= presses:
                bulbs = []

                for i in range(1, n + 1):
                    on = 1

                    # Button 1: Flip all bulbs
                    if mask & 1:
                        on ^= 1

                    # Button 2: Flip even bulbs
                    if mask & 2 and i % 2 == 0:
                        on ^= 1

                    # Button 3: Flip odd bulbs
                    if mask & 4 and i % 2 == 1:
                        on ^= 1

                    # Button 4: Flip bulbs at positions 1, 4, 7...
                    if mask & 8 and (i - 1) % 3 == 0:
                        on ^= 1

                    bulbs.append(on)

                states.add(tuple(bulbs))

        return len(states)




















# Adapted from Doocs LeetCode contributors, CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
# https://github.com/doocs/leetcode/tree/main/solution/0600-0699/0672.Bulb%20Switcher%20II


class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        ops = (0b111111, 0b010101, 0b101010, 0b100100)
        n = min(n, 6)
        vis = set()
        for mask in range(1 << 4):
            cnt = mask.bit_count()
            if cnt <= presses and cnt % 2 == presses % 2:
                t = 0
                for i, op in enumerate(ops):
                    if (mask >> i) & 1:
                        t ^= op
                t &= (1 << 6) - 1
                t >>= 6 - n
                vis.add(t)
        return len(vis)



















class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        
        
        visited = set()
        results = set()

        def dfs(state, num_actions):
            
            # print(state)
            if num_actions == 0:
                results.add(state)
                return 

            if (state, num_actions) in visited:
                return 

            visited.add((state, num_actions))
            letters = list(state)

            changed_letters = ''.join(['0' if l == '1' else '1' for l in letters])

            # print(changed_letters)
            dfs(changed_letters, num_actions-1)

            changed_letters = []
            for i, l in enumerate(letters):
                if (i + 1) % 2 == 0:
                    l = '0' if l == '1' else '1'
                changed_letters.append(l)

            changed_letters = ''.join(changed_letters)
            # print(changed_letters)
            dfs(changed_letters, num_actions-1)

            changed_letters = []
            for i, l in enumerate(letters):
                if (i + 1) % 2 != 0:
                    l = '0' if l == '1' else '1'
                changed_letters.append(l)

            changed_letters = ''.join(changed_letters)
            # print(changed_letters)
            dfs(changed_letters, num_actions-1)

            changed_letters = []
            for i, l in enumerate(letters):
                if i % 3 == 0:
                    l = '0' if l == '1' else '1'
                changed_letters.append(l)

            changed_letters = ''.join(changed_letters)
            # print(changed_letters)
            dfs(changed_letters, num_actions-1)

            return 

        if n > 3:
            switches = '111'
        else:
            switches = ''.join(['1' for _ in range(n)])
        
        presses = 8 if presses > 8 else presses
        dfs(switches, presses)

        # print(results)

        return len(results)






















class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        """
        presses = M
        with M presses, with 4 buttones, there are 4^M ways to press
        buttons
        there are n bulbs
        1, 2, 3, 4, 5, 6, 7, ..., n

        b1: k
        b2: 2k + 2
        b3: 2k + 1
        b4: 3k + 1

        Note: with M presses, 2 flips are the same as original status
        so for 4 buttons actually there are
        button1: on/off
        button2: on/off
        button3: on/off
        button4: on/off 
        2^4 = 16 possible cases at max
        (x) for M being >=4, all states are possible
        M = 1  -> one button off
        M = 2  -> two button off or all on (0, 2)
        ----
        M = 3  -> 3 buttons off, or one button off
        can make odd numbers off (1, 3)
        M = 4  -> all buttons off, all on, or two buttons off
        can make even numbers off (0, 2, 4) 
        M = 5  -> 3 buttons off, 1 button off 
        can make odd numbers off (1, 3)
        M = 6 -> can make even numbers off (0, 2, 4) 
        ...
        """

        if presses == 0:
            return 1
        # why?
        if presses == 1:
            return min(n + 1, 4)

        bulb_status = (1 << n) - 1
        mask = (1 << n) - 1
        def button1_flip(bulb_status):
            res = ~bulb_status & mask
            # print(f"res: {res}")
            return res
        def button2_flip(bulb_status):
            """
            01010101010
            """
            if n < 2:
                return bulb_status
            #print(f"bulb_status before {bulb_status:b}")
            bit = 1 << 1
            k = 0
            while 2 * (k + 2) < n:
                bit |= bit << 2
                k += 1
            res = bulb_status ^ bit
            print(f"res--: {res:b}")
            return res
        def button3_flip(bulb_status):
            """
            10101010101
            """
            bit = 1
            k = 0
            while 2 * (k + 1) < n:
                bit |= bit << 2
                k += 1
            return bulb_status ^ bit
        def button4_flip(bulb_status):
            """
            1001001001
            """
            bit = 1
            k = 0
            while 3 * (k + 1) < n:
                bit |= bit << 3
                k += 1
            return bulb_status ^ bit

        flip_map = {
            1: button1_flip,
            2: button2_flip,
            3: button3_flip,
            4: button4_flip,
        }
        if presses == 2:
            # (0, 2)
            # pick 2 buttons off
            # 12  13  14  23  24 34 -- 6 cases
            cases = ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4))
            button_set = set()
            button_set.add(bulb_status)
            for case in cases:
                bulb_status0 = flip_map[case[0]](bulb_status)
                bulb_status1 = flip_map[case[1]](bulb_status0)
                button_set.add(bulb_status1)
            #print("bulb status: ", (f"{x:b}" for x in button_set))
            return len(button_set)
            
        if presses % 2 == 0:
            # (0, 2, 4) 
            # 12  13  14  23  24 34 -- 6 cases
            # + 2 cases
            cases = ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4))
            button_set = set()
            button_set.add(bulb_status)
            for case in cases:
                bulb_status0 = flip_map[case[0]](bulb_status)
                bulb_status1 = flip_map[case[1]](bulb_status0)
                button_set.add(bulb_status1)
            # turn all on
            bulb_status0 = flip_map[1](bulb_status)
            bulb_status1 = flip_map[2](bulb_status0)
            bulb_status2 = flip_map[3](bulb_status1)
            bulb_status3 = flip_map[4](bulb_status2)
            button_set.add(bulb_status3)

            return len(button_set)

        else:
            # (1, 3)
            # 4 case
            # + 4 case
            # 8 cases
            cases = (1, 2, 3, 4)
            button_set = set()
            for case in cases:
                bulb_status0 = flip_map[case](bulb_status)
                button_set.add(bulb_status0)
                # print(f"bulb_status0: {bulb_status0: b}")

                bulb_status0 = bulb_status
                for non_case in cases:
                    if non_case != case:
                        bulb_status0 = flip_map[non_case](bulb_status0)
                button_set.add(bulb_status0)
            #     print(f"bulb_status0-2: {bulb_status0: b}")
            # print("bulb status: ", *(f"{x:04b}" for x in button_set))
            return len(button_set)
        
        return 0
























exec("class Solution:\n def flipLights(self,n,presses):\n  width=min(n,3)\n  masks=((1<<width)-1,sum(1<<i for i in range(0,width,2)),sum(1<<i for i in range(1,width,2)),sum(1<<i for i in range(0,width,3)))\n  states={(1<<width)-1}\n  for _ in range(presses):states={state^mask for state in states for mask in masks}\n  return len(states)")
