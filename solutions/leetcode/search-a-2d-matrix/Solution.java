// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public boolean searchMatrix(int[][] mat, int target) {
        
        int r = mat.length;
        if(r == 0) return false;
        int c = mat[0].length;
        if(c == 0 ) return false;
        int j = c-1;
        int left = 0;
        int right = r-1;
        int row;
        if(mat[left][j] == target) return true;
        while(left < right){
            int mid = (left + right) / 2;
            if(mat[mid][j] == target) return true;
            if(mat[mid][j] < target) left = mid+1;

            else right = mid;

        }
        
        row = left;
        left = 0;
        right = c-1;
        while(left < right) {
            int mid = (left + right) / 2;
            if (mat[row][mid] == target) return true;
            else if (mat[row][mid] > target) right = mid - 1;
            else left = mid + 1;
        }
        if(mat[row][left] == target) return true;
        return false;
    }
}

