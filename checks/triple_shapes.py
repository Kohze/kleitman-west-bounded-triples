"""Compare integer diagram scores with one signed change at every residual."""
from collections import Counter
from pathlib import Path
import json

if not __debug__:
    raise SystemExit("Enable assertions")


def parts(n,w):
    if n==0:
        yield ()
    for i in range(min(n,w),0,-1):
        for p in parts(n-i,i):
            yield (i,)+p


def pure(p):
    return not p or len(p)==1 or p[0]==1


def allowed(p,d):
    q=sum(p)
    return pure(p) or (q>d and 2*p[0]>=q and pure(p[1:]))


def data(B,p,d):
    V=S=0
    for i,w in enumerate(p):
        for j in range(w):
            V+=B+j-i
            S+=3*(i+j)*(B+j-i)
    c=max(2*i+v for i,v in enumerate(p+(0,)) if v<(p[i-1] if i else d))
    g=min(i+2*(v-1) for i,v in enumerate(p) if v>(p+(0,))[i+1])
    return V,S,c,g


def score(B,u,t):
    V,S,c,g=u
    return S-B*abs(t)+t*t+2*(c if t>=0 else g)*t


def certify(B,p,d):
    q=sum(p)
    w=p[0]
    h=q-w
    if d>=q:
        other=[(q,),(1,)*q]
    elif 2*w>=q:
        other=[(w,h),(w,)+(1,)*h]
    else:
        other=[(1,)*q]
    u=data(B,p,d)
    choices=[data(B,x,d) for x in other]
    # At residual t each competitor uses t-shift. Pairwise score
    # differences are affine between successive breaks.
    shifts=[v[0]-u[0] for v in choices]
    a=B//2
    pts=sorted({-a,a,0,*shifts})
    assert pts[0]==-a and pts[-1]==a and a+max(map(abs,shifts))<B-q
    def gap(i,t):
        return score(B,choices[i],t-shifts[i])-score(B,u,t)
    minimum=None
    number=0
    for left,right in zip(pts,pts[1:]):
        if left!=-a:
            left+=1
        if left>right:
            continue
        tests={left,right}
        if len(choices)==2 and left!=right:
            base=gap(0,left)-gap(1,left)
            slope=gap(0,left+1)-gap(1,left+1)-base
            if slope:
                mid=left+(-base)//slope
                tests.update(x for x in (mid,mid+1) if left<=x<=right)
        for t in tests:
            v=max(gap(i,t) for i in range(len(choices)))
            assert v>0,(B,p,d,t,v)
            minimum=v if minimum is None else min(minimum,v)
        number+=right-left+1
    assert number==2*a+1
    return minimum,number


def compare():
    results=[]
    for q in range(3,24):
        B=8*q*q+1
        stat=Counter()
        minval=None
        for p in parts(q,q):
            for d in range(p[0],q+1):
                if allowed(p,d):
                    continue
                val,n=certify(B,p,d)
                minval=val if minval is None else min(minval,val)
                stat["diagrams"]+=1
                stat["residuals"]+=n
        results.append(dict(q=q,B=B,minimum=minval,**stat))
    return results


def triple_check():
    # Directly build every full diagram and all attainable one-cell
    # changes at its extreme contact rates in small instances.
    checks=0
    from itertools import combinations
    for B in (9,12):
        k=B+1
        for q in range(1,6):
            for p in parts(q,q):
                for d in {p[0],p[0]+1}:
                    keys=[(i,j) for i,w in enumerate(p) for j in range(w)]
                    cells={(i,j):[(1+i,v,k+1+j) for v in range(2+i,k+j+1)]
                           for i in range(q+1) for j in range(d)}
                    allwords=[x for c in keys for x in cells[c]]
                    u=data(B,p,d)
                    assert u[0]==len(allwords)
                    def check(c,t):
                        nonlocal checks
                        if t<0:
                            family=set(allwords)-set(cells[c][t:])
                        else:
                            family=set(allwords)|set(cells[c][:t])
                        assert len(family)==len(allwords)+t
                        mult=Counter(pair for x in family for pair in combinations(x,2))
                        e=sum(v*(v-1)//2 for v in mult.values())
                        e+=(B-1)*sum(x[1]<=k for x in family)
                        assert score(B,u,t)==2*e-(3*B-3)*len(family)
                        checks+=1
                    for i,j in cells:
                        if i<=len(p) and j==(p+(0,))[i] and (i==0 or j<p[i-1]) and 2*i+j==u[2]:
                            for t in range(1,len(cells[i,j])+1):
                                check((i,j),t)
                        if (i,j) in keys and (i+1,j) not in keys and (i,j+1) not in keys and i+2*j==u[3]:
                            for t in range(-len(cells[i,j]),1):
                                check((i,j),t)
    return checks


if __name__=="__main__":
    data_out=dict(actual=triple_check(),groups=compare())
    dest=Path(__file__).resolve().parents[1]/"evidence"/"triple-shapes.json"
    if dest.exists():
        assert json.loads(dest.read_bytes())==data_out
    else:
        dest.write_text(json.dumps(data_out,indent=2)+"\n",encoding="ascii")
    print(data_out["actual"],sum(x["diagrams"] for x in data_out["groups"]),
          sum(x["residuals"] for x in data_out["groups"]),
          min(x["minimum"] for x in data_out["groups"]))
