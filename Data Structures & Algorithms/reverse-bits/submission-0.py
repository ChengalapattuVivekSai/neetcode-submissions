class Solution:
    def reverseBits(self, n: int) -> int:
        result=0

        for i in range(32):
            #first get the last digit of number
            extracted_num=n&1

            result=(result<<1) | extracted_num #it adds space

            n>>=1 #moving the n to rightwards to get
        
        return result

        