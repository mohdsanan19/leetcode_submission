class Solution {
public:
    string addStrings(string num1, string num2) {
        string ans = "";
        int i = num1.size()-1;
        int j = num2.size()-1;
        int carry = 0;
        while(i>= 0 && j >= 0){
            int ch = (num1[i]-'0') + (num2[j]-'0') + carry;
            
            int digit = ch % 10;
            carry = ch / 10;
            ans.push_back(digit + '0');
            i--;
            j--;
        }
        while(i>=0){
            int ch = (num1[i]-'0') + carry;

            ans.push_back((ch % 10) + '0');
            carry = ch / 10;
            i--;

        }
        while(j>=0){
            int ch = (num2[j]-'0') + carry;
            ans.push_back((ch % 10) +'0');
            carry = ch / 10;
            j--;
        }
        if(carry > 0) {
            ans.push_back(carry + '0');
        }
        reverse(ans.begin(),ans.end());
        return ans;
    }
};