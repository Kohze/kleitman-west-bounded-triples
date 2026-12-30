"""Backtrack all optimal shifted triple ideals in the lower half.
First run triple_dp.py 24. Uses all ragged DP layers through 23 in memory.
One system is encoded by the ordered list of successive link partitions.
"""
from triple_dp import np,build,comb,Path,njit,csv,sys
from itertools import combinations
from functools import lru_cache,cache
from collections import Counter,defaultdict
import json
@njit
def top(n,starts,last,scores):
    winners=[]
    for g in range(1<<(n-2)):
        tail=g
        size=wt=row=0
        for bit in range(n-3,-1,-1):
            if g&(1<<bit):
                if not row:tail=g^(1<<bit)
                size+=bit+1
                wt+=(bit+1)*(4*row+bit)//2
                row+=1
        left=starts[tail]
        for u in range(starts[tail+1]-left):
            v=int(last[left+u])+wt+3*u
            assert v<=scores[size+u]
            if v==scores[size+u]:winners.append((size+u,g))
    return winners

@lru_cache(120000)
def parts(g):
    return tuple(i+1 for i in range(g.bit_length()-1,-1,-1) if g&(1<<i))

def inside(a,g):
    s,t=parts(a),parts(g)
    return len(s)<=len(t) and all(j<=k for j,k in zip(s,t))

@lru_cache(120000)
def one(g):
    rows=parts(g)
    return sum(rows),sum(i*2*v+v*(v-1)//2 for i,v in enumerate(rows)),g^(1<<(g.bit_length()-1))

def get(n,g,m):
    st,dp=layers[n]
    j=int(st[g])
    return int(dp[j+m]) if 0<=m<int(st[g+1])-j else -1

def tight(n,g,m,v):
    # At a global tie the first graph is already on the full-ground winning list.
    if v==profiles[n][m]:
        return [a for a in choices[n][m] if inside(a,g)]
    assert v<profiles[n][m]
    pending=[g]
    seen=set()
    out=[]
    while pending:
        a=pending.pop()
        if a in seen:continue
        seen.add(a)
        if get(n,a,m)!=v:continue
        assert a>0
        size,wt,tail=one(a)
        u=m-size
        z=get(n-1,tail,u)
        if z>=0 and z+wt+3*u==v:out.append(a)
        corners=a&~(a<<1)
        while corners:
            bit=corners&-corners
            pending.append((a^bit)|(bit>>1))
            corners^=bit
    assert out
    return out

@lru_cache(100000)
def enumerate_links(n,g,m,v):
    if not m:
        assert not v
        return ((),)
    out=[]
    for a in tight(n,g,m,v):
        size,wt,tail=one(a)
        u=m-size
        score=v-wt-3*u
        assert u>=0 and get(n-1,tail,u)==score
        for rest in enumerate_links(n-1,tail,u,score):
            out.append((a,)+rest)
    assert out and len(set(out))==len(out)
    return tuple(out)

def check(n,rows):
    # Pack triples in a cube with one padding layer so shifts by a stride
    # never wrap into a valid triple. Up/down moves test covers directly.
    stride=n+1
    V=comb(n,3)
    allbits=sum(1<<(i*stride*stride+j*stride+k) for i,j,k in combinations(range(n),3))
    def down(x):return (x>>1)|(x>>stride)|(x>>(stride*stride))
    def up(x):return (x<<1)|(x<<stride)|(x<<(stride*stride))
    @cache
    def layer(i,g):
        value=0
        for j,length in enumerate(parts(g),i+1):
            assert j+length<n
            value|=((1<<length)-1)<<(i*stride*stride+j*stride+j+1)
        return value
    hist=Counter()
    def triples(mask):
        result=[]
        while mask:
            z=mask&-mask
            i,u=divmod(z.bit_length()-1,stride*stride)
            j,k=divmod(u,stride)
            result.append((i+1,j+1,k+1))
            mask-=z
        return result
    for m in range(1,V//2+1):
        solutions=enumerate_links(n,(1<<(n-2))-1,m,profiles[n][m])
        h=Counter()
        for sol in solutions:
            X=sum(layer(i,g) for i,g in enumerate(sol))
            Y=allbits^X
            assert X.bit_count()==m and not down(X)&Y and X&allbits==X
            assert sum(one(g)[1]+3*i*one(g)[0] for i,g in enumerate(sol))==profiles[n][m]
            hi=(X&~down(X)).bit_count()
            lo=(Y&~up(Y)).bit_count()
            cert.append([n,m,triples(X&~down(X)),triples(Y&~up(Y))])
            h[(hi,lo)]+=1
        hist.update(h)
        for (hi,lo),number in sorted(h.items()):
            rows.append((n,m,hi,lo,number))
    print(n,len(winners),sum(hist.values()),max(max(k) for k in hist),sorted(hist.items()),flush=True)
if not __debug__:raise SystemExit('Enable assertions')
root=Path(__file__).parent
scores={(int(n),int(m)):int(e) for n,m,e in list(csv.reader((root/'triples-24.csv').open()))[1:]}
limit=int(sys.argv[1])
assert 6<=limit<=24
profiles={}
choices={}
layers={2:(np.array([0,1],np.int64),np.array([0],np.uint16))}
cert=[]
rows=[]
for n in range(3,limit+1):
    v=[scores[n,m] for m in range(comb(n,3)+1)]
    profiles[n]=v
    winners=top(n,*layers[n-1],np.array(v,np.int64))
    choices[n]=defaultdict(list)
    for m,g in winners:choices[n][m].append(g)
    assert len(choices[n])==len(v)
    if n>=6:check(n,rows)
    if n<limit:layers[n]=build(n,*layers[n-1],False)
with (root/f'frontiers-{limit}.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['n','m','maximal','minimal_missing','shifted_optimizers'])
    w.writerows(rows)

with (root/f'ideals-{limit}.jsonl').open('w',encoding='ascii') as f:
    for row in cert:f.write(json.dumps(row,separators=(',',':'))+'\n')
