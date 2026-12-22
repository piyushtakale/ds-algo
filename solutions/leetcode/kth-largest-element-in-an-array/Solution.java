// ----- Local compile/run support (not part of LeetCode submission) -----

public class Solution {

    public int kthLargest(int[] nums, int k){
        int n = nums.length;

        int[] heap = new int[k];
        heap[0] = nums[0];
        for(int i = 1; i < k; i++){
            heap[i] = nums[i];
            int child = i;
            int parent = (i + 1) / 2 - 1 ;

            while(parent >= 0 && heap[parent] > heap[child]){
                swap(heap, parent, child);
                child = parent;
                parent = (parent + 1) / 2 - 1;
            }
        }
        for(int i = k ; i < n; i++){
            if(heap[0] < nums[i]){
                heap[0] = nums[i];
                adjustDown(heap, 0);
            }
        }
        return heap[0];
    }

    private void adjustDown(int[] arr, int parent){
        int size = arr.length - 1;
        int left = parent * 2 + 1;
        int right = parent * 2 + 2;
        int max;
        if(right <= size){
            if(arr[right] < arr[left]) max = right;
            else max = left;

            if(arr[max] < arr[parent]) {
                swap(arr, parent, max);
                if(max * 2 + 1 <= size) adjustDown(arr, max);
            }
        }
        else if(left <= size){
            if(arr[left] < arr[parent]){
                swap(arr, left, parent);
            }
        }
    }

    private static void swap(int[] arr, int j, int i){
        int temp = arr[j];
        arr[j] = arr[i];
        arr[i] = temp;
    }
    // Local smoke test (not part of LeetCode submission)
    public static void main(String[] args) {
        Solution s = new Solution();
        int[] nums = {3, 2, 1, 5, 6, 4};
        System.out.println(s.kthLargest(nums, 2)); // expected 5
    }

}

