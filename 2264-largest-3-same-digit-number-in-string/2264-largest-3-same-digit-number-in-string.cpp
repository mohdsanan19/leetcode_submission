class Solution {
public:
    string largestGoodInteger(string num) {
        string ans = "";
        int temp;
        for(int i=0;i<num.size()-2;i++){
            if(num[i] == num[i+1] && num[i+1] == num[i+2]){
                string temp = num.substr(i,3);
                if(temp > ans){
                    ans = temp;
                }
            }
            
        }
        return ans;
    }
};