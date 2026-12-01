class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        currMax = -1
        n = len(arr)
        ans = [0] * n
        for i in range(len(arr) - 1, -1, -1):
            temp = arr[i]
            arr[i ] = currMax
            
            currMax = max(currMax, temp)
            

        return arr




        