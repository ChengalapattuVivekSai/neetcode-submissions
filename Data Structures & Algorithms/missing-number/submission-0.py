class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        result = []
        xor_check=0

        for i in range(0,len(nums)+1):
            result.append(i)
            xor_check^=i

        for num in nums:
            xor_check^=num

        
        return xor_check

        