#!/usr/bin/env python3
"""Exact U(N) for Erdős #896 via MILP (HiGHS through scipy.optimize.milp).

U(N) = max over A,B subsets of {1..N} of F(A,B), the number of integers m
with exactly one representation m=ab, a in A, b in B.
Encoding: binary a_i, b_j; r_ij = a_i*b_j linearised; for each product m,
c_m = sum_{ij=m} r_ij and binary u_m with u_m<=c_m and c_m + M*u_m <= 1+M
(M = number of factor pairs of m in range), so u_m=1 forces c_m=1 and
maximising sum u_m sets u_m=1 whenever c_m=1. Symmetry: a_1>=b_1.
Usage: python3 milp.py N [N ...]
"""
import sys, time
from collections import defaultdict
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy import sparse

def solve(N, timelimit=300):
    na=nb=N; nr=N*N; nu=N*N; TOT=na+nb+nr+nu
    def A(i): return i-1
    def B(j): return na+j-1
    def R(i,j): return na+nb+(i-1)*N+(j-1)
    def U(m): return na+nb+nr+m-1
    rows=[]; lo=[]; hi=[]
    def add(c,l,u): rows.append(c); lo.append(l); hi.append(u)
    for i in range(1,N+1):
        for j in range(1,N+1):
            add({R(i,j):1,A(i):-1},-np.inf,0)
            add({R(i,j):1,B(j):-1},-np.inf,0)
            add({R(i,j):1,A(i):-1,B(j):-1},-1,np.inf)
    reps=defaultdict(list)
    for i in range(1,N+1):
        for j in range(1,N+1): reps[i*j].append((i,j))
    for m in range(1,N*N+1):
        lst=reps.get(m,[])
        if not lst:
            add({U(m):1},0,0); continue
        M=len(lst)
        c={R(i,j):-1 for i,j in lst}; c[U(m)]=1; add(c,-np.inf,0)
        c={R(i,j):1 for i,j in lst}; c[U(m)]=M; add(c,-np.inf,1+M)
    add({A(1):1,B(1):-1},0,np.inf)
    Amat=sparse.lil_matrix((len(rows),TOT))
    for i,c in enumerate(rows):
        for j,v in c.items(): Amat[i,j]=v
    obj=np.zeros(TOT); obj[na+nb+nr:]=-1
    t=time.time()
    res=milp(c=obj, integrality=np.ones(TOT),
             bounds=Bounds(np.zeros(TOT),np.ones(TOT)),
             constraints=LinearConstraint(Amat.tocsr(),lo,hi),
             options={'time_limit':timelimit,'mip_rel_gap':0})
    print(f"N={N} success={res.success} status={res.status} "
          f"U={-res.fun if res.fun is not None else None} "
          f"time={time.time()-t:.1f}s vars={TOT} cons={len(rows)} msg={res.message}",flush=True)
    if res.x is not None and res.success:
        x=np.round(res.x).astype(int)
        print(" A=",[i for i in range(1,N+1) if x[A(i)]],
              "B=",[j for j in range(1,N+1) if x[B(j)]])
    return res

if __name__=="__main__":
    for arg in sys.argv[1:]: solve(int(arg))
