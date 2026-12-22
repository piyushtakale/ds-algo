# Ransom Note (`ransom-note`)

**Difficulty:** Easy · **Pattern:** Letter frequency with hash map · **Last revised:** 2026-12-22

## What the problem is asking

Decide whether a ransom note string can be built using letters from a magazine string, consuming one magazine letter per note letter.

## How your solution works

1. Count every character in `magazine` into `map`.
2. Walk each character of `ransomNote`; if the map lacks it or its count is zero, return false.
3. Otherwise decrement that character's count in the map.
4. Return true if every note character succeeds.

## Why this approach is correct

Counts encode available supply; each note letter reduces supply if available. Failure at any step means insufficient letters. Success after full scan means a multiset embedding exists.

## Edge cases and common mistakes

Note longer than magazine fails when counts hit zero. Duplicate letters in the note require sufficient duplicate inventory. Characters absent from the magazine never enter the map and fail on lookup.

## Time and space

Linear in combined string lengths. Map size bounded by alphabet—linear extra in distinct letters.

## If you forget the code in an interview

Stock the magazine in a map—spend one coin per ransom letter or bail early.

## Links

- [LeetCode problem](https://leetcode.com/problems/ransom-note/)
- [AlgoMaster listing](https://algomaster.io/practice/dsa/ransom-note?list=am-300)
- [Your submission in this repo](../solutions/leetcode/ransom-note/Solution.java)

