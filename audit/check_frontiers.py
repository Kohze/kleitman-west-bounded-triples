"""Check the explicit frontier witnesses without importing the DP.
The two antichains must cover complementary order ideals without overlap.
Count induced edges by shared pairs, compare to the separately computed scores.
This verifies witnesses, not the completeness of the dynamic program.
"""
from pathlib import Path
from itertools import combinations
from collections import Counter
import json,csv
if not __debug__:raise SystemExit('Enable assertions')
root=Path(__file__).parent
scores={(int(n),int(m)):int(e) for n,m,e in list(csv.reader((root/'triples-24.csv').open()))[1:]}
def leq(a,b):return a[0]<=b[0] and a[1]<=b[1] and a[2]<=b[2]
def valid(A,n):
    return (len(set(map(tuple,A)))==len(A) and all(1<=x<y<z<=n for x,y,z in A)
            and all(a==b or not leq(a,b) for a in A for b in A))
def check(n,m,M,L):
    assert valid(M,n) and valid(L,n)
    cnt=Counter()
    size=0
    for w in combinations(range(1,n+1),3):
        above=any(leq(w,x) for x in M)
        below=any(leq(x,w) for x in L)
        assert above!=below
        if above:
            cnt.update(combinations(w,2))
            size+=1
    assert size==m
    score=sum(d*(d-1)//2 for d in cnt.values())
    assert score==scores[n,m]
    return score
if __name__=="__main__":
    rows=Counter()
    seen=set()
    counts=Counter()
    examples=[]
    for s in (root/'ideals-24.jsonl').read_text().splitlines():
        n,m,M,L=json.loads(s)
        key=(n,m,tuple(sorted(map(tuple,M))))
        assert key not in seen
        seen.add(key)
        e=check(n,m,M,L)
        rows[n,m,len(M),len(L)]+=1
        counts[n,m]+=1
        if max(len(M),len(L))>=4:examples.append(dict(n=n,m=m,edges=e,maximal=M,minimal_missing=L))
    tab={tuple(map(int,v[:4])):int(v[4]) for v in list(csv.reader((root/'frontiers-24.csv').open()))[1:]}
    assert rows==tab
    assert set(counts)=={(n,m) for n in range(6,25) for m in range(1,n*(n-1)*(n-2)//12+1)}
    result=dict(sizes=len(counts),families=len(seen),tied_sizes=sum(v>1 for v in counts.values()),
                max_tie=max(counts.values()),max_frontier=max(max(a,b) for n,m,a,b in rows),
                four_or_more=len(examples),examples=examples)
    print({k:v for k,v in result.items() if k!='examples'},examples[0])
    (root/'frontiers.json').write_text(json.dumps(result,indent=2))
