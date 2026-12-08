class Solution {
public:
    int getSum(int a, int b) {
        int sum_bit = a^b;
        int carry_bit = (a&b)<<1;

        while (carry_bit!=0){
            a= carry_bit;
            b=sum_bit;

            sum_bit = a^b;
            carry_bit = (a&b)<<1;
        }
        return sum_bit;
    }
};