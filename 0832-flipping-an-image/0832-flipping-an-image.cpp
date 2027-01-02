class Solution {
public:
    vector<vector<int>> flipAndInvertImage(vector<vector<int>>& image) {
        vector<vector<int>>ans;
        int n= image.size()-1;
        int m = image.size()-1;
        for(int i=0;i<image.size();i++){
            vector<int>res;
            for(int j=m;j>=0;j--){
                res.push_back(image[i][j]);
            }
           
            ans.push_back(res);
        }
        for(int i=0;i<=n;i++){
            for(int j=0;j<=m;j++){
                if(ans[i][j] == 0){
                    ans[i][j] =1;
                }else{
                    ans[i][j] = 0;
                }
            }
        }
       
        return ans;
    }
};