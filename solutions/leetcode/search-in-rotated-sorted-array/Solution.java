// ----- Local compile/run support (not part of LeetCode submission) -----

class Solution {
    public int search(int[] nums, int target) {
        boolean saral = false;
        int left = 0;
        int right = nums.length - 1;
        while(left <= right){
            int mid = (left + right) / 2;
            if(nums[left] < nums[right]) saral = true;
            if(nums[left] == target) return left;
            if(nums[right] == target) return right;
            if(!saral){
                if(nums[mid] == target) return mid;
                else if(nums[mid] > nums[left]){
                    if(target < nums[mid] && target >= nums[left]) right = mid - 1;
                    else left = mid + 1;
                }
                else{
                    if(target > nums[mid] && target <= nums[left]) left = mid + 1;
                    else right = mid - 1;
                }
            }
            else{
                if(nums[mid] == target) return mid;
                else if(target > nums[mid]) left = mid + 1;
                else right = mid - 1;
            }
        }

        return -1;
    }
}

