"""Independent score and frontier checks for the two optimal families."""
from collections import Counter
from itertools import combinations
from math import comb,isqrt
from pathlib import Path
import csv,json
if not __debug__:raise SystemExit("Enable assertions")
cnt=Counter()
def K(n):
    b=(1+isqrt(1+8*n))//2
    t=n-comb(b,2)
    assert 0<=t<b
    return comb(b,2)*(b-2)+(b-1)*t+comb(t,2)

def score(F):
    hist=Counter(w[:i]+w[i+1:] for w in F for i in range(len(w)))
    return sum(comb(t,2) for t in hist.values())

def front(F,r,n):
    mx=set()
    mn=set()
    for x in F:
        maximal=True
        for i in range(r):
            if x[i]>(x[i-1] if i else 0)+1:
                assert x[:i]+(x[i]-1,)+x[i+1:] in F
            if x[i]<(x[i+1] if i+1<r else n+1)-1:
                y=x[:i]+(x[i]+1,)+x[i+1:]
                if y in F:maximal=False
                elif all(y[j]<=(y[j-1] if j else 0)+1 or
                         y[:j]+(y[j]-1,)+y[j+1:] in F for j in range(r)):mn.add(y)
        if maximal:mx.add(x)
    return mx,mn

def freq(F,n):
    counts=Counter(a for x in F for a in x)
    return sorted(counts[i] for i in range(1,n+1))

def case(k,t,n):
    assert n is None or n>=k+3
    B=k-1
    C=comb(B+1,2)
    y=2*B+1+t
    L=K(C-y)+(B-1)*(2*y-C)
    G=K(comb(B,2)+y)-comb(B,2)*(B-2)-(B-1)*y
    assert G-L==B-7-4*t
    cnt["score_differences"]+=1
    if n is None:return
    inner=set(combinations(range(1,k+1),3))
    J=inner|{(1,i,h) for i,h in combinations(range(2,k+3),2)}
    A=J|{(1,i+1,k+3) for i in range(1,t+1)}
    X=J|{(2,i+2,k+1) for i in range(1,t+1)}
    assert len(X)==len(A)==len(inner)+y
    value=score(X)
    assert value==score(A)==score(inner)+(B-1)*y+G
    mx,mn=front(X,3,n)
    assert mx=={(k-2,k-1,k),(1,k+1,k+2),(2,t+2,k+1)}
    assert mn=={(1,2,k+3),(2,3,k+2),(2,t+3,k+1),(3,4,k+1)}
    mx,mn=front(A,3,n)
    assert mx=={(k-2,k-1,k),(1,k+1,k+2),(1,t+1,k+3)}
    assert mn=={(2,3,k+1),(1,t+2,k+3)}|({(1,2,k+4)} if n>=k+4 else set())
    assert freq(X,n).count(0)==n-k-2 and freq(A,n).count(0)==n-k-3
    cnt["two_full_lists"]+=int(n>=k+4)
    cnt["materialized_triples"]+=1
    if n<=24:
        expected=table[n,len(X)]
        cnt["profile_matches"]+=int(value==expected)
        cnt["profile_misses"]+=int(value!=expected)
        assert value==expected
    return X

table={(int(x['n']),int(x['m'])):int(x['edges']) for x in
       csv.DictReader((Path(__file__).resolve().parents[1]/'audit'/'triples-24.csv').open())}
if __name__=="__main__":
    for B in range(11,601):
        for t in range(2,max(B//5,(B-7)//4)+1):
            case(B+1,t,None)
    for n in range(19,25):
        for t in range(2,(n-4)//5+1):
            if n-4>=7+4*t:case(n-3,t,n)
    for n in (33,40,52,61):
        seen=set()
        for k in range((9*n+9)//10,min(n-3,19*n//20)+1):
            for t in range(2,(k-1)//5+1):
                X=case(k,t,n)
                assert len(X) not in seen
                seen.add(len(X))
    # Small grounds test the combinatorics of the lift, not its
    # asymptotic optimality or its density thresholds.
    for k in (8,9,10):
        N=k+4
        X=set(combinations(range(1,k+1),3))
        X|={(1,i,h) for i,h in combinations(range(2,k+3),2)}
        A=X|{(1,2,k+3),(1,3,k+3)}
        X|={(2,3,k+1),(2,4,k+1)}
        for r in range(4,7):
            old=score(X)
            size=len(X)
            inner=set(combinations(range(1,N+1),r))
            deg=[freq(F,N) for F in (A,X)]
            A=inner|{y+(N+1,) for y in A}
            X=inner|{y+(N+1,) for y in X}
            assert score(X)==score(inner)+old+(N-r+1)*size
            assert len(A)==len(X) and score(A)==score(X)
            for F,lst in zip((A,X),deg):
                assert freq(F,N+2)==sorted([e+comb(N-1,r-1) for e in lst]+[size,0])
            assert freq(X,N+2)!=freq(A,N+2)
            N+=2
            assert tuple(map(len,front(A,r,N)))==(r,r)
            assert tuple(map(len,front(X,r,N)))==(r,r+1)
            cnt["higher_rank_lifts"]+=1
    print(json.dumps(cnt,sort_keys=True,indent=2))
