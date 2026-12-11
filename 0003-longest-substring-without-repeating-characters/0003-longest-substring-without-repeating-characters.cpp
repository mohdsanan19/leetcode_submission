class Solution {
public:
    int lengthOfLongestSubstring(string s) {
       int maxLen = 0;
       int n = s.size();
       int len;
       bool visited[256] = {false};
       for(int i=0;i<n;i++){
        len = 0;
        for(int k=0;k<256;k++){
            visited[k] = false;
        }
        for(int j=i;j<n;j++){
            if(visited[(int)s[j]] == false){
                len++;
                visited[(int)s[j]] = true;
            }else{
                break;
            }
        }
        if(len > maxLen){
            maxLen = len;
        }


       }
       return maxLen;
    }
};