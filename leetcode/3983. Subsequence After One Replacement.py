3983. Subsequence After One Replacement


You are given two strings s and t consisting of lowercase English letters.

You may choose at most one index in s and replace the character at that index with any lowercase English letter.

Return true if it is possible to make s a subsequence of t; otherwise, return false.

 

Example 1:

Input: s = "cat", t = "chat"

Output: true

Explanation:

Replace s[1] from 'a' to 'h'. The resulting string is "cht".
"cht" is a subsequence of "chat" because we can match 'c', 'h', and 't' in order.
Example 2:

Input: s = "plane", t = "apple"

Output: false

Explanation:

The characters 'p', 'l', and 'e' can be matched in t, but the remaining characters cannot be matched while preserving the required order.
Even after replacing any one character in s, it is impossible to make s a subsequence of t.
 

Constraints:

1 <= s.length, t.length <= 105
s and t consist only of lowercase English letters.




















class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        left = [-1] * (n + 1)
        right = [m] * (n + 1)

        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j == m:
                left[i + 1:] = [m + 1] * (n - i)
                break

            left[i + 1] = j
            j += 1

        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j < 0:
                right[:i + 1] = [-1] * (i + 1)
                break

            right[i] = j
            j -= 1

        for i in range(n):
            if left[i] + 1 < right[i + 1]:
                return True

        return False
























        
        vfrom itertools import islice


def _scan_find(seg, find, p0, p1, dead, end):
    it = iter(seg)
    if p0 != dead:
        for ch in it:
            q = find(ch, p1, end)
            if q < 0:
                p1 = p0 + 1
                if p1 > end:
                    return None
                p0 = dead
                break
            if q >= p0:
                p1 = p0 + 1
                p0 = q + 1
            else:
                p1 = q + 1
                q = find(ch, p0, end)
                if q < 0:
                    p0 = dead
                    break
                p0 = q + 1

    for ch in it:
        q = find(ch, p1, end)
        if q < 0:
            return None
        p1 = q + 1
    return p0, p1


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        if n == 1:
            return True
        if n < m and (t.startswith(s) or t.endswith(s)):
            return True

        if n == m:
            if s == t:
                return True
            i = 0
            while s[i:i + 512] == t[i:i + 512]:
                i += 512
            while s[i] == t[i]:
                i += 1
            i += 1
            while i < n:
                end = i + 4096
                if s[i:end] != t[i:end]:
                    return False
                i = end
            return True

        l = 0
        if n >= 64 and s[:64] == t[:64]:
            l = 64
            while l + 512 <= n and s[l:l + 512] == t[l:l + 512]:
                l += 512
            while l < n and s[l] == t[l]:
                l += 1
            if l == n:
                return True

        rn, rm = n, m
        if rn - l >= 64 and s[rn - 64:rn] == t[rm - 64:rm]:
            rn -= 64
            rm -= 64
            while rn - l >= 512 and s[rn - 512:rn] == t[rm - 512:rm]:
                rn -= 512
                rm -= 512
            while rn > l and s[rn - 1] == t[rm - 1]:
                rn -= 1
                rm -= 1
            if rn == l:
                return True

        sn, tm = rn - l, rm - l
        if sn == 1:
            return True

        find, probe = t.find, 256
        p0 = p1 = l
        dead = rm + 1

        if sn * 3 <= tm:
            if sn <= probe:
                seg = s[l:rn]
            elif l == 0 and rn == n:
                seg = s
            else:
                seg = islice(s, l, rn)
            return _scan_find(seg, find, p0, p1, dead, rm) is not None

        if sn > probe:
            state = _scan_find(s[l:l + probe], find, p0, p1, dead, rm)
            if state is None:
                return False
            p0, p1 = state
            enough = (p1 - l) * 2 >= probe * 7

            if p0 == dead:
                if find(s[rn - 1], p1, rm) < 0:
                    return False
                if not enough:
                    k = l + probe
                    c = s[k]
                    for ch in islice(t, p1, rm):
                        if c == ch:
                            k += 1
                            if k == rn:
                                return True
                            c = s[k]
                    return False

            if enough:
                rest = islice(s, l + probe, rn)
                return _scan_find(rest, find, p0, p1, dead, rm) is not None

        it = islice(t, l, rm) if (l or rm < m) else iter(t)
        i = j = l
        c0 = s[l]
        while True:
            for ch in it:
                if c0 == ch:
                    i += 1
                    if i == rn:
                        return True
                    c0 = s[i]
                else:
                    j = i + 1
                    if j == rn:
                        return True
                    c1 = s[j]
                    break
            else:
                return False

            for ch in it:
                if c1 == ch:
                    j += 1
                    if j == rn:
                        return True
                    c1 = s[j]
                if c0 == ch:
                    i += 1
                    if i == j:
                        c0 = c1
                        break
                    c0 = s[i]
            else:
                return False
