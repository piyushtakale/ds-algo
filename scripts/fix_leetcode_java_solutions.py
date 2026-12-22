#!/usr/bin/env python3
"""Add imports, ListNode, LeetCode entry points, and smoke main methods for local builds."""

from __future__ import annotations

import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
ROOT = REPO / "solutions" / "leetcode"

HEADER = """// ----- Local compile/run support (not part of LeetCode submission) -----
"""

LISTNODE_BLOCK = """
// ListNode definition for local compile (LeetCode provides this on the site).
class ListNode {
    int val;
    ListNode next;

    ListNode() {}

    ListNode(int val) {
        this.val = val;
    }

    ListNode(int val, ListNode next) {
        this.val = val;
        this.next = next;
    }
}
"""

LINKED_LIST_SLUGS = {
    "add-two-numbers",
    "intersection-of-two-linked-lists",
    "middle-of-the-linked-list",
}

NEEDS_UTIL = re.compile(
    r"\b(HashMap|HashSet|ArrayList|List|Map|Set|Arrays|Entry)\b"
)


def strip_old_support(src: str) -> str:
    src = re.sub(
        r"// ----- Local compile/run support.*?-----\\n",
        "",
        src,
        count=1,
        flags=re.DOTALL,
    )
    src = re.sub(
        r"// ListNode definition for local compile.*?^}\n",
        "",
        src,
        count=1,
        flags=re.MULTILINE | re.DOTALL,
    )
    src = re.sub(
        r"^class ListNode \{.*?^}\n\n",
        "",
        src,
        count=1,
        flags=re.MULTILINE | re.DOTALL,
    )
    src = re.sub(
        r"/\*\*\s*\n \* Definition for singly-linked list\..*?\*/\s*\n",
        "",
        src,
        count=1,
        flags=re.DOTALL,
    )
    src = re.sub(r"^import java\.lang\.String;\n", "", src)
    src = re.sub(
        r"^import java\.lang\.reflect\.Array;\n|^import java\.util\.ArrayList;\n|^import java\.util\.Collection;\n|^import java\.util\.Scanner;\n",
        "",
        src,
        flags=re.MULTILINE,
    )
    src = re.sub(
        r"\n\s*// Local smoke test \(not part of LeetCode submission\).*?^}\s*\n",
        "\n",
        src,
        count=1,
        flags=re.MULTILINE | re.DOTALL,
    )
    return src.lstrip("\n")


def build_imports(body: str) -> str:
    imports: list[str] = []
    if NEEDS_UTIL.search(body):
        imports.append("import java.util.*;")
    if "Arrays." in body:
        imports.append("import java.util.Arrays;")
    if "Map.Entry" in body or "Entry<" in body:
        imports.append("import java.util.Map.Entry;")
    return "\n".join(imports) + ("\n" if imports else "")


def fix_kth_largest(src: str) -> str:
    if "kthLargest(int[] nums, int k)" in src:
        return src
    if "public static int findKthLargest" not in src and "kthLargest" not in src:
        return src
    src = src.replace(
        "public static int findKthLargest(int[] arr, int k)",
        "public int kthLargest(int[] nums, int k)",
    )
    src = src.replace("int n = arr.length;", "int n = nums.length;")
    src = src.replace("heap[0] = arr[0];", "heap[0] = nums[0];")
    src = src.replace("heap[i] = arr[i];", "heap[i] = nums[i];")
    src = src.replace("if(heap[0] < arr[i])", "if(heap[0] < nums[i])")
    src = src.replace("heap[0] = arr[i];", "heap[0] = nums[i];")
    src = src.replace("public static void adjustDown", "private void adjustDown")
    src = src.replace("public static void swap", "private static void swap")
    smoke = """
    // Local smoke test (not part of LeetCode submission)
    public static void main(String[] args) {
        Solution s = new Solution();
        int[] nums = {3, 2, 1, 5, 6, 4};
        System.out.println(s.kthLargest(nums, 2)); // expected 5
    }
"""
    src = src.rstrip()
    if src.endswith("}"):
        src = src[:-1].rstrip() + smoke + "\n}\n"
    else:
        src = src + smoke + "\n}\n"
    return src


def fix_design_hashmap(path: Path, src: str) -> str:
    if "class Solution" in src:
        return src
    smoke = """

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
"""
    return src.rstrip() + smoke


def fix_num_array(path: Path, src: str) -> str:
    if "class Solution" in src:
        return src
    smoke = """

// Local smoke test wrapper (not part of LeetCode submission)
class Solution {
    public static void main(String[] args) {
        NumArray arr = new NumArray(new int[] {-2, 0, 3, -5, 2, -1});
        System.out.println(arr.sumRange(0, 2)); // expected 1
        System.out.println(arr.sumRange(2, 5)); // expected -1
    }
}
"""
    return re.sub(
        r"/\*\*\s*\n \* Your NumArray.*?\*/\s*\n",
        "",
        src,
        flags=re.DOTALL,
    ).rstrip() + smoke


def add_smoke(slug: str, src: str) -> str:
    if "Local smoke test" in src and "public static void main" in src:
        return src
    smokes: dict[str, str] = {
        "two-sum": """
    // Local smoke test (not part of LeetCode submission)
    public static void main(String[] args) {
        Solution s = new Solution();
        int[] out = s.twoSum(new int[] {2, 7, 11, 15}, 9);
        System.out.println(out[0] + "," + out[1]); // expected 0,1
    }
""",
        "single-number": """
    // Local smoke test (not part of LeetCode submission)
    public static void main(String[] args) {
        Solution s = new Solution();
        System.out.println(s.singleNumber(new int[] {4, 1, 2, 1, 2})); // expected 4
    }
""",
        "add-two-numbers": """
    // Local smoke test (not part of LeetCode submission)
    public static void main(String[] args) {
        ListNode a = new ListNode(2, new ListNode(4, new ListNode(3)));
        ListNode b = new ListNode(5, new ListNode(6, new ListNode(4)));
        ListNode sum = new Solution().addTwoNumbers(a, b);
        StringBuilder sb = new StringBuilder();
        for (ListNode n = sum; n != null; n = n.next) {
            if (sb.length() > 0) sb.append(',');
            sb.append(n.val);
        }
        System.out.println(sb); // expected 7,0,8
    }
""",
    }
    extra = smokes.get(slug)
    if not extra:
        return src
    body = src.rstrip()
    if body.endswith("}"):
        body = body[:-1].rstrip()
    return body + extra + "}\n"


def patch_file(path: Path) -> None:
    slug = path.parent.name
    src = strip_old_support(path.read_text(encoding="utf-8"))

    if slug == "kth-largest-element-in-an-array":
        src = fix_kth_largest(src)
    elif slug == "design-hashmap":
        src = fix_design_hashmap(path, src)
    elif slug == "range-sum-query-immutable":
        src = fix_num_array(path, src)
    elif slug == "intersection-of-two-linked-lists":
        src = src.replace("public class Solution", "class Solution")

    parts = [HEADER]
    parts.append(build_imports(src))
    if slug in LINKED_LIST_SLUGS:
        parts.append(LISTNODE_BLOCK.strip() + "\n")
    parts.append(src.strip() + "\n")
    out = "\n".join(p for p in parts if p.strip()) + "\n"
    out = add_smoke(slug, out)
    path.write_text(out, encoding="utf-8")


def main() -> int:
    for path in sorted(ROOT.glob("*/Solution.java")):
        patch_file(path)
    print(f"patched {len(list(ROOT.glob('*/Solution.java')))} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())