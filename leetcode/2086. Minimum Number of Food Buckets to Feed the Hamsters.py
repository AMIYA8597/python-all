2086. Minimum Number of Food Buckets to Feed the Hamsters


You are given a 0-indexed string hamsters where hamsters[i] is either:

'H' indicating that there is a hamster at index i, or
'.' indicating that index i is empty.
You will add some number of food buckets at the empty indices in order to feed the hamsters. A hamster can be fed if there is at least one food bucket to its left or to its right. More formally, a hamster at index i can be fed if you place a food bucket at index i - 1 and/or at index i + 1.

Return the minimum number of food buckets you should place at empty indices to feed all the hamsters or -1 if it is impossible to feed all of them.

 

Example 1:


Input: hamsters = "H..H"
Output: 2
Explanation: We place two food buckets at indices 1 and 2.
It can be shown that if we place only one food bucket, one of the hamsters will not be fed.
Example 2:


Input: hamsters = ".H.H."
Output: 1
Explanation: We place one food bucket at index 2.
Example 3:


Input: hamsters = ".HHH."
Output: -1
Explanation: If we place a food bucket at every empty index as shown, the hamster at index 2 will not be able to eat.
 

Constraints:

1 <= hamsters.length <= 105
hamsters[i] is either'H' or '.'.























class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        i = 0
        buckets = 0

        while i < n:
            if hamsters[i] == 'H':
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1      # place on the right
                    i += 3            # hamster at i+2 (if any) is already fed
                    continue
                elif i > 0 and hamsters[i - 1] == '.':
                    buckets += 1      # place on the left
                else:
                    return -1         # no empty spot on either side
            i += 1

        return buckets






















        class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        return (
            -1
            if "HHH" in hamsters
            or hamsters.endswith("HH")
            or hamsters.startswith("HH")
            or hamsters == "H"
            else hamsters.count("H") - hamsters.count("H.H")
        )



























        class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        return (
            -1
            if "HHH" in hamsters
            or hamsters.endswith("HH")
            or hamsters.startswith("HH")
            or hamsters == "H"
            else hamsters.count("H") - hamsters.count("H.H")
        )

























        class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        return (
            -1 
            if 'HHH' in hamsters or hamsters.endswith('HH') or hamsters.startswith('HH') or hamsters == 'H'
            else hamsters.count('H') - hamsters.count('H.H')
        )

























        class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if hamsters.find('HHH') != -1 or hamsters.startswith('HH') or hamsters.endswith('HH') or hamsters == 'H':
            return -1
        return hamsters.count('H') - hamsters.count('H.H')


    def minimumBuckets(self, hamsters: str) -> int:
        if 'HHH' in hamsters or hamsters.startswith('HH') or hamsters.endswith('HH') or hamsters == 'H':
            return -1
        return hamsters.count('H') - hamsters.count('H.H')



    def minimumBuckets2(self, hamsters: str) -> int:
        if hamsters.find('HHH') != -1 or hamsters.startswith('HH') or hamsters.endswith('HH') or \
            (len(hamsters) == 1 and hamsters[0] == 'H'):
            return -1

        hamsters = list(hamsters)
        hamsters.append('.')
        n = len(hamsters)

        num_buckets = 0

        is_c_1_bucket = False
        i = 1
        while i < n:
            c_2 = hamsters[i - 1]
            c_3 = hamsters[i]
            if c_2 == 'H':
                if c_3 == 'H':
                    num_buckets += 2 - is_c_1_bucket
                    is_c_1_bucket = True
                    i += 3
                else:
                    num_buckets += 1 - is_c_1_bucket
                    is_c_1_bucket = not is_c_1_bucket
                    i += 2
            else:
                is_c_1_bucket = False
                i += 1

        return num_buckets
















class Solution:
    def minimumBuckets(self, s):
        return -1 if search('(^|H)H(H|$)', s) else s.count('H') - s.count('H.H')

