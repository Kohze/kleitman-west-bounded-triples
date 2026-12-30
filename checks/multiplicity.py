"""Explicit ties and a counterexample to removing the large-ground condition.
The scores and orders are computed directly, independently of the formula."""
from itertools import combinations
from math import comb
from collections import Counter
import csv,json
from pathlib import Path
from lower import freq,front,score

if not __debug__:
    raise SystemExit("Enable assertions.")
cnt=Counter()
records={}
p=Path(__file__).resolve().parents[1]/'audit'
table={(int(x['n']),int(x['m'])):int(x['edges']) for x in
       csv.DictReader((p/'triples-24.csv').open())}

def verify(n,r,examples):
    assert len({len(F) for F in examples})==1
    assert len({score(F) for F in examples})==1
    assert len({tuple(freq(F,n)) for F in examples})==len(examples)
    for F,j in zip(examples,(1,0,0,-1)):
        assert tuple(map(len,front(F,r,n)))==(r,r+j)
    cnt['systems']+=len(examples)
    cnt['ties_at_rank_'+str(r)]+=1

def ties(k,t,n):
    assert n>=k+t+3 and 2<=t<=k-4
    J=set(combinations(range(1,k+1),3))
    J|={(1,i,h) for i,h in combinations(range(2,k+3),2)}
    X=J|{(2,i+2,k+1) for i in range(1,t+1)}
    G=J|{(1,i+1,k+3) for i in range(1,t+1)}
    H=J|{(1,2,k+2+i) for i in range(1,t+1)}
    mx,mn=front(H,3,n)
    assert mx=={(k-2,k-1,k),(1,k+1,k+2),(1,2,k+t+2)}
    assert mn=={(2,3,k+1),(1,3,k+3),(1,2,k+t+3)}
    cases=[X,G,H]
    if t==2:
        Z=J|{(2,3,k+1),(2,3,k+2)}
        mx,mn=front(Z,3,n)
        assert mx=={(k-2,k-1,k),(1,k+1,k+2),(2,3,k+2)}
        assert mn=={(2,4,k+1),(1,2,k+3)}
        cases.append(Z)
    verify(n,3,cases)
    if n<=24:
        actual=score(X)
        best=table[n,len(X)]
        assert actual<=best
        records[f'{n},{len(X)}']={'value':actual,'table':best,'tied_families':len(cases)}
    return cases

if __name__=="__main__":
    for k in range(16,31):
        for t in range(2,(k-8)//4+1):
            ties(k,t,k+t+3)
    assert records['24,1008']==dict(value=24267,table=24267,tied_families=4)
    for k in (8,10):
        n=k+5
        examples=ties(k,2,n)
        for r in range(4,7):
            inner=set(combinations(range(1,n+1),r))
            examples=[inner|{y+(n+1,) for y in F} for F in examples]
            n+=2
            verify(n,r,examples)
    # This size exceeds half the order. The complement below gives
    # a strictly better competitor at the same size.
    n=20
    k=16
    J=set(combinations(range(1,k+1),3))
    J|={(1,i,h) for i,h in combinations(range(2,k+3),2)}
    bad=J|{(2,3,k+1),(2,4,k+1)}
    allwords=set(combinations(range(1,n+1),3))
    removed={x for x in allwords if any(all(a<=b for a,b in zip(x,y))
                   for y in ((1,15,16),(13,14,16)))}
    better=allwords-removed
    assert len(bad)==len(better)==593
    assert score(bad)==11628<score(better)==11664==table[n,len(bad)]
    records["20,593"]=dict(value=score(bad),table=score(better),removed=len(removed))
    print(json.dumps(dict(counts=cnt,small_cases=records),indent=2,sort_keys=True))
