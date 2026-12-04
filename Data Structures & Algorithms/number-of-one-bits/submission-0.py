class Solution:
    def hammingWeight(self, n: int) -> int:
        result=0

        while n>0:
            if n&1==1:
                result+=1
            
            n=n>>1 #right shift until the last it raaches 0 until number of things we found

        return result

        