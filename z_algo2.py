#!/usr/bin/env python3
"""Z-algorithm for pattern matching."""
import sys

def z_function(s):
    n = len(s)
    z = [0]*n
    z[0] = n
    l = r = 0
    for i in range(1, n):
        if i < r:
            z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1
        if i + z[i] > r:
            l, r = i, i + z[i]
    return z

def z_search(text, pattern):
    combined = pattern + "$" + text
    z = z_function(combined)
    m = len(pattern)
    return [i - m - 1 for i in range(m + 1, len(combined)) if z[i] == m]

def test():
    assert z_search("abcabcabc", "abc") == [0, 3, 6]
    assert z_search("aaaaaa", "aa") == [0, 1, 2, 3, 4]
    assert z_search("hello", "xyz") == []
    z = z_function("aabxaa")
    assert z[0] == 6
    assert z[1] == 1
    assert z[4] == 2
    print("  z_algo2: ALL TESTS PASSED")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test": test()
    else: print("Z-algorithm pattern matching")
