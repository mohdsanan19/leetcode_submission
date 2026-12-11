class Solution {
public:
    double findMaxAverage(vector<int>& nums, int k) {
        double max = INT_MIN;
        int sum = 0;
        for(int i=0;i<k;i++){
            sum += nums[i];
        }
        max = sum;
        int l=0;
        int j=k-1;
        while(j<nums.size()-1){
            sum -= nums[l];
            l++;
            j++;
            sum += nums[j];
            if(sum > max){
                max = sum;
            }

        }
        return (double)(max)/k;
    }
};