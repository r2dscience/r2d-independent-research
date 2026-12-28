"""R²D Evaluation 007. Independent finite checks on abstract classifications.
Python 3.10+, standard library. The script takes only aggregate counts from
the paper. No music files, structures or biological sequence data are used.
"""
from itertools import product,combinations
from collections import Counter, defaultdict
from math import comb
from fractions import Fraction
from statistics import median

def local():
    V=range(4)
    vals=range(3)
    words=list(product(vals,repeat=4))
    valid={x for x in words if len(set(x))==3}
    def proj(x,t):return tuple(x[i] for i in t)
    def rejoin(k):
        projections={t:{proj(x,t) for x in valid} for t in combinations(V,k)}
        return {x for x in words if all(proj(x,t) in a for t,a in projections.items())}
    sizes=[len(rejoin(k)) for k in range(1,5)]
    assert sizes==[81,81,54,36]
    bad=rejoin(3)-valid
    assert len(bad)==18 and (0,0,1,1) in bad
    assert all(sorted(Counter(x).values())==[2,2] for x in bad)
    profiles=Counter()
    for xs in product(vals,repeat=3):
        Y=tuple(i for i in vals if xs+(i,) in valid)
        profiles[Y]+=1
    assert sorted(profiles.values())==[3,6,6,6,6]
    assert profiles[(0,1,2)]==6 and profiles[()]==3
    print('Assignments passing all checks of order 1, 2, 3, 4:',sizes)
    print('Excess at order three:',len(bad),'  Distinct completion sets:', len(profiles))
    print('Three-position contexts with 0, 1, 3 allowed completions:',
          [sum(n for q,n in profiles.items() if len(q)==k) for k in (0,1,3)])

def minpairs(n,k):
    q,r=divmod(n,k)
    assert q>0
    return (k-r)*comb(q,2)+r*comb(q+1,2)

def fibre():
    # Verify minimum by a separate integer allocation calculation.
    sizes=[1]*51
    for _ in range(1819-51):
        sizes[sizes.index(min(sizes))]+=1
    assert Counter(sizes)=={35:17,36:34}
    p=comb(181,2)+minpairs(1819,51)
    assert p==sum(comb(n,2) for n in sizes+[181])==47825
    assert minpairs(38,28)==10
    print('Trp-cage lower bound on indistinguishable model pairs:',minpairs(38,28))
    print('BWV 334. Original triple alone:',comb(181,2),'pairs')
    print('Minimum pairs sharing a triple from the reported class sizes:',p,
          'of',comb(2000,2),f'({100*p/comb(2000,2):.5f}%)')
    print('Fixed binary questions to resolve 181 alternatives:',(181-1).bit_length())
    assert 80*2000==20**4 and 1000*256==256000

def dials():
    # Two classifications of four abstract dials. No mapping to a score or protein.
    groupcounts=[]
    margins=[]
    for which in (0,1):
        cnt=Counter()
        marg=Counter()
        fills=defaultdict(lambda: defaultdict(int))
        for x,y,z,w in product(range(20),repeat=4):
            tag=((x+(w if which else y))%20,(y+z)%4)
            cnt[tag]+=1
            for i,v in enumerate((x,y,z,w)):marg[tag,i,v]+=1
            fills[tag][x,y,z]|=1<<w
        assert len(cnt)==80 and set(cnt.values())=={2000}
        assert len(marg)==80*4*20 and set(marg.values())=={100}
        assert len(fills)==80
        for pattern in fills.values():
            assert len(pattern)==[100,2000][which]
            assert {s.bit_count() for s in pattern.values()}==[{20},{1}][which]
            assert len(set(pattern.values()))==[1,20][which]
        print('Rule','AB'[which], 'classes',len(cnt),'per class',cnt[0,0],
              'each individual value',marg[(0,0),0,0],
              'prefixes per pattern',len(fills[0,0]),'different nonempty completion sets per pattern',len(set(fills[0,0].values())))
        groupcounts.append(cnt)
        margins.append(marg)
    assert groupcounts[0]==groupcounts[1] and margins[0]==margins[1]

def overlap():
    # Cardinalities only. This witness establishes sharpness, not the actual pairing.
    E=set(range(80))
    A=E-set(range(10))
    L=E-set(range(10,50))
    S=E-set(range(50,63))
    assert (len(A),len(L),len(S))==(70,40,67)
    low=[len(A)+len(L)-len(E),len(A)+len(S)-len(E),len(A)+len(L)+len(S)-2*len(E)]
    assert low==[len(A&L),len(A&S),len(A&L&S)]==[30,57,17]
    print('Simultaneously attainable lower bounds for A∩L, A∩S, A∩L∩S:',low)
    # Check both decompositions of change of comparison as exact rational identities.
    vals=[Fraction(x,10) for x in range(11)]
    for a,b,c,d in product(vals,repeat=4):
        assert d-a==(c-a)+(d-c)==(b-a)+(d-b)
        assert (d-b)-(c-a)==(d-c)-(b-a)
    print('Crossed comparisons checked:',len(vals)**4)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Use Python with assertions enabled.')
    local()
    fibre()
    dials()
    overlap()
    print('All checks passed.')

