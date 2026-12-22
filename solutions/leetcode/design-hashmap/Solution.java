// ----- Local compile/run support (not part of LeetCode submission) -----

class MyHashMap {
    int keys[];
    int values[];
    public MyHashMap() {
        keys = new int[10000000];
        values = new int[10000000];
        for(int i = 0 ;i < keys.length; i++) {
            keys[i] = -1;
            values[i] = -1;
        }
    }
    
    public void put(int key, int value) {
        keys[key] = key;
        values[key] = value;
    }
    
    public int get(int key) {
        return values[key];
    }
    
    public void remove(int key) {
        keys[key] = -1;
        values[key] = -1;
    }
}

/**
 * Your MyHashMap object will be instantiated and called as such:
 * MyHashMap obj = new MyHashMap();
 * obj.put(key,value);
 * int param_2 = obj.get(key);
 * obj.remove(key);
 */

// Local smoke test wrapper (not part of LeetCode submission)
class Solution {
    public static void main(String[] args) {
        MyHashMap map = new MyHashMap();
        map.put(1, 10);
        System.out.println(map.get(1)); // expected 10
        map.remove(1);
        System.out.println(map.get(1)); // expected -1
    }
}

