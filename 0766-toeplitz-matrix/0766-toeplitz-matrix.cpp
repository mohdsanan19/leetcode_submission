class Solution {
public:
    bool isToeplitzMatrix(vector<vector<int>>& matrix) {
        int n= matrix.size();
        int m = matrix[0].size();
        for(int i=0;i<n;i++){
            for(int j=0;j<m;j++){
                int k=i+1;
                int l = j+1;
                int temp = matrix[i][j];
                while(k<n && l<m){
                    if(matrix[k][l] != temp){
                        return false;
                    }
                    k++;
                    l++;
                    
                }
            }
        }
        return true;
    }
};