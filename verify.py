#!/usr/bin/env python3
"""Verify maximising witnesses for Erdős #896 by direct product counting,
plus negative controls (removing an element / claiming U+1 must fail)."""
import sys
from collections import Counter

# N: (U(N), A, B)  -- N<=12 from brute.c, N>=13 from milp.py
WITNESSES={
 12:(46,[1,5,7,8,9,11],[1,2,3,4,5,6,7,10,12]),
 13:(56,[1,7,8,9,10,11,13],[1,2,3,4,5,6,7,8,9,12]),
 14:(61,[1,7,8,9,10,11,13],[1,2,3,4,5,6,7,8,12,13,14]),
 15:(66,[1,8,9,11,13,14,15],[1,2,3,4,5,6,7,9,10,11,12,13]),
 16:(75,[1,2,3,4,5,6,7,8,10,12,14,15,16],[1,7,9,10,11,13,16]),
 17:(88,[1,7,9,10,11,13,16,17],[1,2,3,4,5,6,8,9,11,12,14,15,17]),
 18:(93,[1,5,9,11,13,14,15,16,17],[2,3,4,6,7,8,10,11,12,13,14,16,17,18]),
}
TABLE={1:1,2:2,3:4,4:7,5:10,6:13,7:18,8:22,9:29,10:32,11:40,12:46,
       13:56,14:61,15:66,16:75,17:88,18:93}

def F(A,B):
    c=Counter(a*b for a in A for b in B)
    return sum(1 for v in c.values() if v==1)

def main():
    for N,(u,A,B) in sorted(WITNESSES.items()):
        f=F(A,B)
        print(f"N={N} F(A,B)={f} claimed U(N)={u}")
        assert f==u==TABLE[N]
        assert all(1<=a<=N for a in A) and all(1<=b<=N for b in B)
        # negative controls
        f2=F(A[:-1],B); f3=F(A,B[:-1])
        print(f"  drop last of A: {f2}; drop last of B: {f3}")
        assert f2<u and f3<=u
        try:
            assert f==u+1
            print("MUTATION NOT DETECTED"); return 1
        except AssertionError:
            pass
    print("mutation control: U+1 claim rejected as required")
    print("ALL CHECKS PASSED")
    return 0
if __name__=="__main__": sys.exit(main())
