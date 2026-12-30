"""Verify the four-frontier construction by direct adjacency up to n=48.
The optimality comparison against the independent DP runs only through n=24.
"""
from pathlib import Path
from itertools import combinations
from math import comb
from collections import Counter
import csv,json
root=Path(__file__).parent
scores={(int(n),int(m)):int(e) for n,m,e in list(csv.reader((root/'triples-24.csv').open()))[1:]}
if not __debug__:raise SystemExit("Require assertions")
def edges(F):
    c=Counter(p for x in F for p in combinations(x,2))
    ans=sum(comb(u,2) for u in c.values())
    assert ans==sum(sum(w)-6 for w in F)
    return ans
def check(n):
    k=n-3
    B=k-1
    y=2*B+3
    T=set(combinations(range(1,n+1),3))
    common={u for u in T if u[2]<=k or (u[0]==1 and u[2]<=k+2)}
    G=common|{(1,2,k+3),(1,3,k+3)}
    X=common|{(2,3,k+1),(2,4,k+1)}
    e=edges(X)
    assert e==edges(G) and len(X)==comb(k,3)+y
    holes=T-X
    M={(1,2,k+3),(2,3,k+2),(2,5,k+1),(3,4,k+1)}
    assert holes=={w for w in T if any(a<=w[0] and b<=w[1] and c<=w[2] for a,b,c in M)}
    Y={tuple(n+1-i for i in reversed(w)) for w in holes}
    g=2*comb(B,2)+2*B+6
    l=2*comb(B,2)+B+21
    e0=3*(k-3)*comb(k,3)//2+(B-1)*y
    assert e==e0+g and g-l==B-15
    reversed_score=edges(Y)
    assert 2*(e-reversed_score)==3*(n-3)*(2*len(X)-len(T))
    if n<=24:
        assert (e==scores[n,len(X)])==(n>=19)
        assert scores[n,len(X)]>=e0+max(g,l)
    return dict(n=n,added=y,complement_size=len(Y),complement_edges=reversed_score,
        gap_to_link=g-l,dp_checked=n<=24,dp_deficit=scores[n,len(X)]-e if n<=24 else None)
out=[check(n) for n in range(13,49)]
print(out[6])
(root/'four.json').write_text(json.dumps(out,indent=2))
