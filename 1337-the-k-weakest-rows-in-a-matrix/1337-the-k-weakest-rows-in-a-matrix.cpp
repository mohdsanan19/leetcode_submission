class Solution {
public:
    vector<int> kWeakestRows(vector<vector<int>>& mat, int k) {
        pair<int,int> arr[100];
        int count;
        vector<int>ans;
        for(int i=0;i<mat.size();i++){
            count = 0;
            for(int j=0;j<mat[i].size();j++){
                if(mat[i][j] == 1){
                    count++;
                }
            }
            arr[i] = {count,i};
        }
        sort(arr ,arr + mat.size());
        for(int j=0;j<k;j++){
            ans.push_back(arr[j].second);
        }


        return ans;


    }
};