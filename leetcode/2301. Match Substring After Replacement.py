2301. Match Substring After Replacement


You are given two strings s and sub. You are also given a 2D character array mappings where mappings[i] = [oldi, newi] indicates that you may perform the following operation any number of times:

Replace a character oldi of sub with newi.
Each character in sub cannot be replaced more than once.

Return true if it is possible to make sub a substring of s by replacing zero or more characters according to mappings. Otherwise, return false.

A substring is a contiguous non-empty sequence of characters within a string.

 

Example 1:

Input: s = "fool3e7bar", sub = "leet", mappings = [["e","3"],["t","7"],["t","8"]]
Output: true
Explanation: Replace the first 'e' in sub with '3' and 't' in sub with '7'.
Now sub = "l3e7" is a substring of s, so we return true.
Example 2:

Input: s = "fooleetbar", sub = "f00l", mappings = [["o","0"]]
Output: false
Explanation: The string "f00l" is not a substring of s and no replacements can be made.
Note that we cannot replace '0' with 'o'.
Example 3:

Input: s = "Fool33tbaR", sub = "leetd", mappings = [["e","3"],["t","7"],["t","8"],["d","b"],["p","b"]]
Output: true
Explanation: Replace the first and second 'e' in sub with '3' and 'd' in sub with 'b'.
Now sub = "l33tb" is a substring of s, so we return true.

 

Constraints:

1 <= sub.length <= s.length <= 5000
0 <= mappings.length <= 1000
mappings[i].length == 2
oldi != newi
s and sub consist of uppercase and lowercase English letters and digits.
oldi and newi are either uppercase or lowercase English letters or digits.













class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:

        # Store direct replacement mappings
        mp = set()

        for old, new in mappings:
            mp.add((old, new))

        n, m = len(s), len(sub)

        # Check every possible substring
        for i in range(n - m + 1):

            match = True

            for j in range(m):

                if sub[j] == s[i + j]:
                    continue

                if (sub[j], s[i + j]) not in mp:
                    match = False
                    break

            if match:
                return True

        return False

















class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        graph = {}

        # Build directed mapping graph
        for old, new in mappings:
            graph.setdefault(old, set()).add(new)

        # Check whether a character can be replaced
        def can_match(a, b):
            if a == b:
                return True

            visited = set()
            stack = [a]

            while stack:
                ch = stack.pop()

                if ch in visited:
                    continue

                visited.add(ch)

                for nxt in graph.get(ch, []):
                    if nxt == b:
                        return True

                    if nxt not in visited:
                        stack.append(nxt)

            return False

        # Try every possible substring of length len(sub)
        m, n = len(sub), len(s)

        for i in range(n - m + 1):
            matched = True

            for j in range(m):
                if not can_match(sub[j], s[i + j]):
                    matched = False
                    break

            if matched:
                return True

        return False






















class Solution:
    def matchReplacement(self, s, sub, mappings):
        pos = {}
        for i, c in enumerate(s):
            pos[c] = pos.get(c, 0) | (1 << i)
        allow = {}
        for a, b in mappings:
            allow.setdefault(a, set()).add(b)
        cache = {}
        res = (1 << len(s)) - 1
        for j, c in enumerate(sub):
            if c not in cache:
                m = pos.get(c, 0)
                for b in allow.get(c, ()):
                    m |= pos.get(b, 0)
                cache[c] = m
            res &= cache[c] >> j
            if not res:
                return False
        return res != 0




















from collections import defaultdict
from typing import List

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        allowed = defaultdict(set)
        for old, new in mappings:
            allowed[old].add(new)
        masks = defaultdict(int)
        for i, char in enumerate(sub):
            bit = 1 << i
            masks[char] |= bit
            for replacement in allowed.get(char, ()):
                masks[replacement] |= bit
        state = 0
        complete = 1 << (len(sub) - 1)
        for char in s:
            state = ((state << 1) | 1) & masks.get(char, 0)
            if state & complete:
                return True
        return False
