"""Exact finite examples for R²D Evaluation 006. Python 3.9+, standard library.
The assertions test the examples. No computation here proves a limiting theorem.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, inf, lcm

if not __debug__:
    raise SystemExit("Run with assertions enabled, without -O.")

def joint_counts():
    periods = [1]
    for n in range(1, 49):
        periods.append(lcm(periods[-1], n))
    increment = {n: periods[n] // periods[n-1] for n in range(2,49)}
    expected = {(4,6):0, (4,8):2, (4,12):3, (4,16):2, (4,24):0}
    total, comparable, chains = 0, 0, 0
    for a,b in combinations(range(1,49),2):
        total += 1
        g,L = gcd(a,b),lcm(a,b)
        pairs = {(u%a,u%b) for u in range(L)}
        classes = [0]*g
        for x,y in product(range(a),range(b)):
            d = (x-y)%g
            classes[d] += 1
            assert ((x,y) in pairs) == (d==0)
        assert len(pairs)==L and classes==[L]*g
        keep = Q(sum((x,0) in pairs for x,y in pairs),L)
        assert keep==Q(1,g)
        label=0
        if b%a==0:
            comparable += 1
            levels = [d for d in range(a,b+1) if d%a==0 and b%d==0]
            chain = all(y%x==0 for x,y in combinations(levels,2))
            assert chain==(increment[b//a]>1)
            if chain:
                chains += 1
                label = levels[1]//a
                assert all(y==x*label for x,y in zip(levels,levels[1:]))
                assert label==increment[b//a] and g==1/keep==a
        if (a,b) in expected:
            assert label==expected[a,b]
            print(f"{a:2}, {b:2}  joint {L:2}  shared {g}  keep {keep}  " +
                  (f"contact {a} ln {label}" if label else "contact 0"))
    print(f"{total} pairs through 48, {comparable} comparable, {chains} chains.")
    assert [u for u in range(16) if u%4==1]==[1,5,9,13]
    assert all(945%n==1 for n in [2,4,8])
    assert all(945%n==0 for n in [3,5,7,9])

def cancellation_test():
    # Addendum 205.1, on the same small quotient set as the order check.
    # Subsets specify squarefree divisors and their signs.
    primes = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47)
    period=1
    for n in range(2,49):
        divisors=[p for p in primes if n%p==0]
        weights={}
        for p in divisors:
            others=[q for q in divisors if q!=p]
            weights[p]=sum((-1)**len(s) for r in range(len(others)+1)
                           for s in combinations(others,r))
        ratio=lcm(period,n)//period
        period*=ratio
        assert {p:z for p,z in weights.items() if z}==({ratio:1} if ratio>1 else {})
    print("Signed cancellation agrees with the joint increment for 2 through 48.")

def directed_tests():
    for p in (2,3,5,7):
        for i,j in combinations(range(6),2):
            a,b=p**i,p**j
            s=gcd(a,b)
            forward,back=Q(s,a),Q(s,b)
            assert forward==1 and back==Q(1,p**(j-i))
            assert a*forward==b*back==s
        # Work in units c = exp(t) ln p.
        row=[inf if i==2 else p**min(2,i) for i in range(4)]
        capped=[min(x,row[1]) for x in row]
        assert capped==[1,p,p,p] and sum(capped)==1+3*p
    # A two-element mark, tracked once per whole base turn.
    assert ["AB"[k%2] for k in range(5)]==list("ABABA")
    print("Directed weights, four-label cap and marked returns passed.")

def levels_and_marks():
    # A finite nested family tests the weighting identity, without
    # asserting a realization as the inertia of any particular field.
    layers=[set(range(8)),{0,2,4,6},{0,4},{0,4},{0}]
    e=len(layers[0])
    masses={h:sum(Q(len(H),e)*Q(1,len(H)) for H in layers if h in H)
            for h in range(1,e)}
    assert all(H=={0}|{h for h,z in masses.items() if e*z>=k+1}
               for k,H in enumerate(layers))
    def digits(u,j):
        return tuple((u>>i)%2 for i in range(j))
    for j in range(1,9):
        assert len({digits(u,j) for u in range(2**j)})==2**j
        for u in range(2**j):
            for i in range(j+1):
                assert digits(u,j)[:i]==digits(u%(2**i),i)
    assert {(2*u)%4 for u in range(4)}=={0,2}
    assert {tuple((2*x)%2 for x in digits(u,2)) for u in range(4)}=={(0,0)}
    print("Layer counts, binary truncation and the two doubling images passed.")

def resolution():
    profiles = [{2**j:Q(1,2**j)} for j in range(1,11)]
    for block in profiles:
        n=next(iter(block))
        assert n*block[n]==1 and min(1,n)*block[n]==Q(1,n)
        assert (n//2)*block[n]==Q(1,2)
    profiles += [{1:Q(2,3),4:Q(3,7),n:Q(1,n*n)} for n in range(5,21)]
    depths=[0,1,2,3,4,5,6,7,8,12,16,32,64,128,256,512,1024]
    for w in profiles:
        T=sum(k*z for k,z in w.items())
        for r in depths:
            V=sum(min(r,k)*z for k,z in w.items())
            D=sum(max(k-r,0)*z for k,z in w.items())
            tail=lambda q:sum(k*z for k,z in w.items() if k>q)
            assert T-V==D and D<=tail(r) and tail(2*r)<=2*D
    for p in [2,3]:
        for k,r in product(range(1,7),range(8)):
            assert len({(p**r*u)%(p**k) for u in range(p**k)})==p**max(k-r,0)
    print(f"{len(profiles)*len(depths)} weighted depth comparisons and finite image sizes passed.")

if __name__=="__main__":
    joint_counts()
    cancellation_test()
    directed_tests()
    levels_and_marks()
    resolution()
    print("All finite checks passed.")
