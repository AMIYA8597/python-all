1796. Second Largest Digit in a String
Easy
Topics
premium lock icon
Companies
Hint
Given an alphanumeric string s, return the second largest numerical digit that appears in s, or -1 if it does not exist.

An alphanumeric string is a string consisting of lowercase English letters and digits.

 

Example 1:

Input: s = "dfa12321afd"
Output: 2
Explanation: The digits that appear in s are [1, 2, 3]. The second largest digit is 2.
Example 2:

Input: s = "abc1111"
Output: -1
Explanation: The digits that appear in s are [1]. There is no second largest digit. 
 

Constraints:

1 <= s.length <= 500
s consists of only lowercase English letters and digits.
































class Solution:

  def secondHighest(self, s: str) -> int:
    first = second = -1

    for ch in s:
      if ch.isdigit():
        num = int(ch)
        if num > first:
          second = first
          first = num
        elif first > num > second:
          second = num

    return second
  















  import math
class Solution:
    def secondHighest(self, s: str) -> int:
        alpha_numeric_str = "1234567890"
        largest = -math.inf
        second_largest = -math.inf
        for c in s:
            if c in alpha_numeric_str:
                int_c = int(c)
                if int_c > largest:
                    second_largest = largest
                    largest = int_c
                elif int_c > second_largest and int_c < largest:
                    second_largest = int_c
        return second_largest if second_largest != -math.inf else -1
    










    class Solution:
    def secondHighest(self, s: str) -> int:
        second = -1
        largest = -1

        for char in s:
            if char.isdigit():
                num=int(char)
               

                if num > largest:
                    second = largest
                    largest = num

                elif num > second and num != largest:
                    second = num

        return second
                    
                    
                    
                
        
        
        