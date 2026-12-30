"""Independent check of completeness. Enumerate shifted ideals directly,
with no scoring cuts, no graph links and no dynamic programming.
"""
from pathlib import Path
from itertools import combinations
from collections import Counter
import json
root=Path(__file__).parent
if not __debug__:raise SystemExit('Enable assertions')
def test(n):
    w=list(combinations(range(1,n+1),3))
    V=len(w)
    weights=[sum(x)-6 for x in w]
    hi=[sum(1<<j for j,y in enumerate(w) if all(u<=v for u,v in zip(x,y))) for x in w]
    lo=[sum(1<<j for j,y in enumerate(w) if hi[j]>>i&1) for i in range(V)]
    best=[-1]*(V+1)
    count=0
    wins=[set() for _ in best]
    def search(x,free,m,score):
        nonlocal count
        if not free:
            count+=1
            if score>=best[m] and 0<m<=V//2:
                if score>best[m]:wins[m].clear()
                wins[m].add(x)
                best[m]=score
            return
        a=free&-free
        j=a.bit_length()-1
        search(x,free&~hi[j],m,score)
        search(x|a,free^a,m+1,score+weights[j])
    search(0,(1<<V)-1,0,0)
    reported=[set() for _ in best]
    for s in (root/'ideals-24.jsonl').read_text().splitlines():
        ground,m,M,L=json.loads(s)
        if ground!=n:continue
        X=0
        for word in M:X|=lo[w.index(tuple(word))]
        reported[m].add(X)
    assert wins==reported
    return dict(n=n,ideals=count,matched_lower_half=sum(map(len,wins)))
out=[test(n) for n in range(6,11)]
print(out)
(root/'brute.json').write_text(json.dumps(out,indent=2))
