"""Verify the (19,376) example by a compact upper certificate and a direct
lower witness. No recurrence, NumPy, Numba, or precomputed optimum is needed.
The upper stream is the line for (19,376) in the original R8 file
evidence/triple_bounds_through_19.jsonl.gz. Its order is n=6..19, then
m=1..floor(C(n,3)/2). The upper argument uses the ordinary shift inequality.
"""
from pathlib import Path
from collections import Counter
import json
from check_profiles import structure,prove
if not __debug__:raise SystemExit('Enable assertions')
root=Path(__file__).parent
n,m=19,376
M=[(1,18,19),(2,17,18),(3,15,18),(3,16,17)]
L=[(2,3,19),(3,16,18),(4,5,6)]
def le(a,b):return all(u<=v for u,v in zip(a,b))
st=structure(n,3)
vs,adj,down,up,wt=st
words=[tuple(i+1 for i in range(n) if x>>i&1) for x in vs]
X=sum(1<<j for j,w in enumerate(words) if any(le(w,t) for t in M))
assert X.bit_count()==m
assert [w for j,w in enumerate(words) if up[j]&X==1<<j]==M
assert [w for j,w in enumerate(words) if down[j]&~X==1<<j]==L
twice=sum((adj[j]&X).bit_count() for j in range(len(words)) if X>>j&1)
bound,events=json.loads((root/'upper-19-376.json').read_bytes())
assert twice==2*bound==12840
stats=Counter()
prove(st,m,bound,events,stats)
print("Verified 376 triples, 6420 edges, four maximal triples and a matching upper bound.",dict(stats))
