3561. Resulting String After Adjacent Removals


You are given a string s consisting of lowercase English letters.

You must repeatedly perform the following operation while the string s has at least two consecutive characters:

Remove the leftmost pair of adjacent characters in the string that are consecutive in the alphabet, in either order (e.g., 'a' and 'b', or 'b' and 'a').
Shift the remaining characters to the left to fill the gap.
Return the resulting string after no more operations can be performed.

Note: Consider the alphabet as circular, thus 'a' and 'z' are consecutive.

 

Example 1:

Input: s = "abc"

Output: "c"

Explanation:

Remove "ab" from the string, leaving "c" as the remaining string.
No further operations are possible. Thus, the resulting string after all possible removals is "c".
Example 2:

Input: s = "adcb"

Output: ""

Explanation:

Remove "dc" from the string, leaving "ab" as the remaining string.
Remove "ab" from the string, leaving "" as the remaining string.
No further operations are possible. Thus, the resulting string after all possible removals is "".
Example 3:

Input: s = "zadb"

Output: "db"

Explanation:

Remove "za" from the string, leaving "db" as the remaining string.
No further operations are possible. Thus, the resulting string after all possible removals is "db".
 

Constraints:

1 <= s.length <= 105
s consists only of lowercase English letters.


























class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for ch in s:
            if stack and (
                (abs(ord(stack[-1]) - ord(ch)) == 1) or
                (abs(ord(stack[-1]) - ord(ch)) == 25)
            ):
                stack.pop()
            else:
                stack.append(ch)

        return "".join(stack)




















neighbor_before = {a: z for a, z in zip(ascii_lowercase, 'z' + ascii_lowercase)}
neighbor_after = {a: b for a, b in zip(ascii_lowercase, ascii_lowercase[1:] + 'a')}
neighbors = {a: z + b for a, z, b in zip(ascii_lowercase, 'z' + ascii_lowercase, ascii_lowercase[1:] + 'a')}

class Solution:


    def resultingString(self, s: str) -> str:
        prev_stack = []

        for c in s:
            if not prev_stack:
                prev_stack.append(c)
                continue

            abs_diff = abs(ord(c) - ord(prev_stack[-1]))
            if abs_diff == 1 or abs_diff == 25:
                prev_stack.pop()
            else:
                prev_stack.append(c)

        return ''.join(prev_stack)
        

    def resultingString(self, s: str) -> str:
        prev_stack = []

        for c in s:
            if not prev_stack:
                prev_stack.append(c)
                continue

            prev_c = prev_stack[-1]
            if prev_c == neighbor_before[c] or prev_c == neighbor_after[c]:
                prev_stack.pop()
            else:
                prev_stack.append(c)

        return ''.join(prev_stack)
        

    def resultingString(self, s: str) -> str:
        prev_stack = []

        for c in s:
            if prev_stack and prev_stack[-1] in neighbors[c]:
                prev_stack.pop()
            else:
                prev_stack.append(c)

        return ''.join(prev_stack)
























neighbor_before = {a: z for a, z in zip(ascii_lowercase, 'z' + ascii_lowercase)}
neighbor_after = {a: b for a, b in zip(ascii_lowercase, ascii_lowercase[1:] + 'a')}
neighbors = {a: z + b for a, z, b in zip(ascii_lowercase, 'z' + ascii_lowercase, ascii_lowercase[1:] + 'a')}

class Solution:


    def resultingString(self, s: str) -> str:
        prev_stack = []

        for c in s:
            if not prev_stack:
                prev_stack.append(c)
                continue

            abs_diff = abs(ord(c) - ord(prev_stack[-1]))
            if abs_diff == 1 or abs_diff == 25:
                prev_stack.pop()
            else:
                prev_stack.append(c)

        return ''.join(prev_stack)
        

    def resultingString(self, s: str) -> str:
        prev_stack = []

        for c in s:
            if not prev_stack:
                prev_stack.append(c)
                continue

            prev_c = prev_stack[-1]
            if prev_c == neighbor_before[c] or prev_c == neighbor_after[c]:
                prev_stack.pop()
            else:
                prev_stack.append(c)

        return ''.join(prev_stack)
        

    def resultingString(self, s: str) -> str:
        prev_stack = []

        for c in s:
            if prev_stack and prev_stack[-1] in neighbors[c]:
                prev_stack.pop()
            else:
                prev_stack.append(c)

        return ''.join(prev_stack)






















neighbor_before = {a: z for a, z in zip(ascii_lowercase, 'z' + ascii_lowercase)}
neighbor_after = {a: b for a, b in zip(ascii_lowercase, ascii_lowercase[1:] + 'a')}

class Solution:


    def resultingString(self, s: str) -> str:
        prev_stack = []

        for c in s:
            if not prev_stack:
                prev_stack.append(c)
                continue

            abs_diff = abs(ord(c) - ord(prev_stack[-1]))
            if abs_diff == 1 or abs_diff == 25:
                prev_stack.pop()
            else:
                prev_stack.append(c)

        return ''.join(prev_stack)
        

    def resultingString(self, s: str) -> str:
        prev_stack = []

        for c in s:
            if not prev_stack:
                prev_stack.append(c)
                continue
                
            prev_c = prev_stack[-1]
            if prev_c == neighbor_before[c] or prev_c == neighbor_after[c]:
                prev_stack.pop()
            else:
                prev_stack.append(c)

        return ''.join(prev_stack)























class Solution:
    def resultingString(self, s: str) -> str:
        res = []
        for c in s:
            if not res or abs(ord(res[-1])-ord(c)) not in [1,25]:
                res.append(c)
            else:
                res.pop()
            
        
        return "".join(res)























class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for c in s:
            if stack and abs(ord(stack[-1]) - ord(c)) in (1, 25):
                stack.pop()      # remove o par (topo + c)
            else:
                stack.append(c)
        return "".join(stack)
