

import java.lang.reflect.Array;
import java.util.ArrayList;
import java.util.Collection;
import java.util.Scanner;

public class Solution {

    public static int findKthLargest(int[] arr, int k){
        int n = arr.length;

        int[] heap = new int[k];
        heap[0] = arr[0];
        for(int i = 1; i < k; i++){
            heap[i] = arr[i];
            int child = i;
            int parent = (i + 1) / 2 - 1 ;

            while(parent >= 0 && heap[parent] > heap[child]){
                swap(heap, parent, child);
                child = parent;
                parent = (parent + 1) / 2 - 1;
            }
        }
        for(int i = k ; i < n; i++){
            if(heap[0] < arr[i]){
                heap[0] = arr[i];
                adjustDown(heap, 0);
            }
        }
        return heap[0];
    }

    public static void adjustDown(int[] arr, int parent){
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

    public static void swap(int[] arr, int j, int i){
        int temp = arr[j];
        arr[j] = arr[i];
        arr[i] = temp;
    }

    

}
