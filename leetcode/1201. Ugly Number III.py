1201. Ugly Number III


An ugly number is a positive integer that is divisible by a, b, or c.

Given four integers n, a, b, and c, return the nth ugly number.

 

Example 1:

Input: n = 3, a = 2, b = 3, c = 5
Output: 4
Explanation: The ugly numbers are 2, 3, 4, 5, 6, 8, 9, 10... The 3rd is 4.
Example 2:

Input: n = 4, a = 2, b = 3, c = 4
Output: 6
Explanation: The ugly numbers are 2, 3, 4, 6, 8, 9, 10, 12... The 4th is 6.
Example 3:

Input: n = 5, a = 2, b = 11, c = 13
Output: 10
Explanation: The ugly numbers are 2, 4, 6, 8, 10, 11, 12, 13... The 5th is 10.
 

Constraints:

1 <= n, a, b, c <= 109
1 <= a * b * c <= 1018
It is guaranteed that the result will be in range [1, 2 * 109].























class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        def lcm(x, y):
            return (x * y) // gcd(x, y)

        from math import gcd

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)

        abc = lcm(ab, c)

        def count(x):
            return (
                x // a
                + x // b
                + x // c
                - x // ab
                - x // bc
                - x // ac
                + x // abc
            )

        left = 1
        right = 2 * 10**9

        while left < right:
            mid = (left + right) // 2

            if count(mid) >= n:
                right = mid
            else:
                left = mid + 1

        return left

























from math import gcd

class Solution:
    def nthUglyNumber(self, n, a, b, c):
        ab = a // gcd(a, b) * b
        ac = a // gcd(a, c) * c
        bc = b // gcd(b, c) * c
        abc = ab // gcd(ab, c) * c
        left, right = 1, 2 * 10**9
        while left < right:
            middle = (left + right) // 2
            count = (middle // a + middle // b + middle // c
                     - middle // ab - middle // ac - middle // bc + middle // abc)
            if count >= n:
                right = middle
            else:
                left = middle + 1
        return left

























class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        import math
        left = 1
        right = n * min(a,b,c)

        lcm_ab = math.lcm(a,b)
        lcm_bc = math.lcm(b,c)
        lcm_ac = math.lcm(a,c)
        lcm_abc = math.lcm(a,b,c)

        while left < right:
            mid = (left + right) // 2

            count = (mid // a) + (mid // b) + (mid // c)
            count -= mid // lcm_ab
            count -= mid // lcm_bc
            count -= mid // lcm_ac
            count += mid // lcm_abc

            if count < n:
                left = mid + 1
            else:
                right = mid

        return left


















class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def check(val):
            return (val//a+val//b+val//c)-(val//lcm(a,b)+val//lcm(b,c)+val//lcm(c,a))+(val//lcm(a,b,c))
        def first_true(lo,hi):
            #NittinS snippets
            while lo<hi:
                mid=(lo+hi)//2
                if check(mid)>=n:
                    hi=mid
                else:
                    lo=mid+1
            return lo    
        return first_true(0,10**18)    









class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        
        def gcd(a,b):
            if b > a:
                a,b = b,a

            if b == 0:
                return a
            
            return gcd(b, a % b)
        
        def lcm(a,b):
            return (a * b) // gcd(a,b)

        def f(num): # We want to return True if we are a number that is >= our n
            count = 0
            A = num // a
            B = num // b
            C = num // c
            intersection_A_B = num // lcm(a,b)
            intersection_B_C = num // lcm(b,c)
            intersection_C_A = num // lcm(c,a)
            intersection_A_B_C = num // lcm(lcm(a,b),c)

            count = A + B + C - intersection_A_B - intersection_B_C - intersection_C_A + intersection_A_B_C
            return count >= n

        l,r = 1, 2 * 10**9
        while l <= r:
            m = l + (r-l) // 2
            if f(m):
                r = m - 1
            else:
                l = m + 1
        return l

        # # uglyNumbers = [min(a,b,c)]
        # prevUgly = min(a,b,c)

        # count = 1
        # p1,p2,p3 = 1,1,1
        # if min(a,b,c) == a:
        #     p1 += 1
        # if min(a,b,c) == b:
        #     p2 += 1
        # if min(a,b,c) == c:
        #     p3 += 1
        
        # # Here the pointers are really pointers

        # while count < n:
        #     c1,c2,c3 = p1 * a, p2 * b, p3 * c
        #     nextUgly = min(c1,c2,c3)

        #     if nextUgly == c1:
        #         p1 += 1
        #     if nextUgly == c2:
        #         p2 += 1
        #     if nextUgly == c3:
        #         p3 += 1
            
        #     if nextUgly == prevUgly: # uglyNumbers[-1]:
        #         continue
            
        #     count += 1
        #     # uglyNumbers.append(nextUgly)
        #     prevUgly = nextUgly
        # return prevUgly
