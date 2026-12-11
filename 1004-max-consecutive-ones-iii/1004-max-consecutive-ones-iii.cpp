class Solution {
public:
    int longestOnes(vector<int>& nums, int k) {
        int zero= 0;
        int res = 0;
        int maxLen = 0;
        int l = 0;
        for(int i=0;i<nums.size();i++){
            if(nums[i] == 0){
                zero++;
            }
            
            while(zero > k){
                if(nums[l] == 0){
                    zero--;
                }
                l++;
                
            }
            res = i-l+1;
            if(res > maxLen){
                maxLen = res;
            }
        

        }
        return maxLen;
    }
};