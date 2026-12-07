class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        temp = ""
        curr = 0
        total_l = ((len(s) - 1)// 2) + 1
        end = len(s) - 1
         
        while curr < total_l:
            temp = s[curr]
            s[curr] = s[end]
            s[end] = temp
            curr = curr + 1
            end = end - 1
        
