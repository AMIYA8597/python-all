2053. Kth Distinct String in an Array


A distinct string is a string that is present only once in an array.

Given an array of strings arr, and an integer k, return the kth distinct string present in arr. If there are fewer than k distinct strings, return an empty string "".

Note that the strings are considered in the order in which they appear in the array.

 

Example 1:

Input: arr = ["d","b","c","b","c","a"], k = 2
Output: "a"
Explanation:
The only distinct strings in arr are "d" and "a".
"d" appears 1st, so it is the 1st distinct string.
"a" appears 2nd, so it is the 2nd distinct string.
Since k == 2, "a" is returned. 
Example 2:

Input: arr = ["aaa","aa","a"], k = 1
Output: "aaa"
Explanation:
All strings in arr are distinct, so the 1st string "aaa" is returned.
Example 3:

Input: arr = ["a","b","a"], k = 3
Output: ""
Explanation:
The only distinct string is "b". Since there are fewer than 3 distinct strings, we return an empty string "".
 

Constraints:

1 <= k <= arr.length <= 1000
1 <= arr[i].length <= 5
arr[i] consists of lowercase English letters.























from collections import Counter

class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        freq = Counter(arr)

        for s in arr:
            if freq[s] == 1:
                k -= 1
                if k == 0:
                    return s

        return ""






















from collections import Counter

class Solution:
    def kthDistinct(self, arr, k: int) -> str:
        c = Counter(arr)
        for v in arr:
            if c[v] == 1:
                k -= 1
                if k == 0:
                    return v
        return ""



























class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        from collections import Counter
        cntr = Counter(arr)
        cnt = 0
        for s in arr:
            if cntr[s] > 1:
                continue
            cnt += 1
            if cnt == k:
                return s
        return ""























class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        
        from collections import Counter

        count = Counter(arr)

        distinct_strings = []

        for p,v in count.items():
            if v == 1:
                distinct_strings.append(p)

        if len(distinct_strings) < k:
            out = ""


        # elif len(distinct_strings) == k:
            # out = distinct_strings[0]
        else:
            out = distinct_strings[k-1]

        return out


























from collections import Counter

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        cnt = Counter(arr)
        for s in arr:
            if cnt[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""























class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        mp = defaultdict(int)
        for s in arr:
            mp[s]+=1

        ans = []
        for s in arr:
            if mp[s]>1:
                continue

            ans.append(s)
        

        return "" if k >len(ans) else ans[k-1]
            
        
