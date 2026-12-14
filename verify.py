"""Finite regression checks for Borel distinguishing numbers.
Python 3.10+, standard library. Run with assertions enabled.
These tests do not establish the infinite or Borel assertions.
"""
from itertools import combinations, permutations, product
from collections import Counter
from math import factorial, prod
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O so that all checks are performed.")

def cantor():
    # Low order bits are earlier. The finite suffix has six complete pairs.
    pairs = 6
    total = 1 << (2 * pairs)
    smask = sum(1 << (2*i) for i in range(pairs))
    def adjacent(x, y):
        z = x ^ y
        return z != 0 and (z & smask == 0 or z & -z & smask != 0)
    def parity(x):
        return ((x & -x).bit_length()-1) % 2 if x else 0

    # The graph is XOR-invariant, so testing pairs (0,y) suffices here.
    for y in range(1,total):
        if not adjacent(0,y):
            assert adjacent(0,1) and adjacent(1,y)
        assert ((y & smask) == 0) == (adjacent(0,y) and parity(y) == 1)
    # In the complement both s0-cells are connected.
    for side in range(2):
        vertices = set(range(side,total,2))
        reached, frontier = {side}, [side]
        while frontier:
            x = frontier.pop()
            fresh = [y for y in vertices-reached if not adjacent(x,y)]
            reached.update(fresh)
            frontier.extend(fresh)
        assert reached == vertices
        assert all(adjacent(side,z) for z in range(1-side,total,2))
    # Directly test independent triples in common neighborhoods.
    # One displayed triple serves all candidates with the same next split.
    partial = range(0,total,2)
    for y in partial:
        if y & 2:
            common = [z for z in partial if adjacent(0,z) and adjacent(y,z)]
            assert all(z & smask in {0, y & smask} for z in common)
            # Points of each fixed s are joined by construction.
        else:
            base = 16 if y & 4 else 4
            t = [base, base ^ 32 ^ 256, base ^ 128 ^ 1024]
            assert all(adjacent(0,z) and adjacent(y,z) for z in t)
            assert all(not adjacent(a,b) for a,b in combinations(t,2))
    # Flip the bit t_j inside one specified cylinder. Other cylinders
    # follow by translation. Test both internal and cross-boundary pairs.
    for h in range(6):
        bit = 1 << (2*h+1)
        for length in range(2*h+2):
            mask = (1 << length)-1
            for y in range(total):
                phi_y = (y ^ bit) if not y & mask else y
                assert adjacent(0,y) == adjacent(bit,phi_y)
    # Separation by the parity observable; allow one spare bit.
    for x,y in combinations(range(256),2):
        j = ((x^y)&-(x^y)).bit_length()-1
        z = x if not (x >> j & 1) else y
        g = (x & ((1<<j)-1)) | (((z >> (j+1) & 1)^1) << (j+1))
        assert parity(x^g) != parity(y^g)
    print("Cantor cells: 4096 suffixes, top split and all common-neighbor cases passed.")
    print("Cylinder flips: all 42 prefix/bit choices. Parity code: all 32640 input pairs.")

# Normal forms of the free product of a finite Boolean group with a
# finite-rank free group. A frozenset is one Boolean syllable; nonzero
# signed integers are individual free letters.
def multiply(x,y):
    w = list(x)
    for a in y:
        if w and isinstance(a,frozenset) and isinstance(w[-1],frozenset):
            z = w.pop() ^ a
            if z:
                w.append(z)
        elif w and isinstance(a,int) and w[-1] == -a:
            w.pop()
        else:
            w.append(a)
    return tuple(w)

def inverse(x):
    return tuple(-a if isinstance(a,int) else a for a in reversed(x))

def markings():
    # Two disjoint 5-cycles test local triangle counts and the swap
    # connectors. They are not used to model the infinite rigid graph.
    cycles = [list(range(5)), list(range(5,10))]
    def single(i):
        return (frozenset([i]),)
    E = {(frozenset([i,j]),) for cy in cycles
         for i,j in zip(cy,cy[1:]+cy[:1])}
    singles = {single(i) for i in range(10)}
    powers = {((i*sign,)*j) for i in range(1,4)
              for sign in (-1,1) for j in range(1,8*3**(i-1)+1)}
    links = {(-i,j) for i in range(1,4) for j in range(1,4) if abs(i-j)==1}
    choices = [single(0),single(5)]
    ties = {b+(a,)+b for b in choices for a in (-3,-2,-1,1,2,3)}
    S = E | singles | powers | links | ties
    assert len(S) == len(E)+len(singles)+len(powers)+len(links)+len(ties)
    assert S == set(map(inverse,S))
    counts = {s:sum(multiply(inverse(s),t) in S for t in S) for s in S}
    assert all(counts[s] == 0 for s in ties)
    assert all(counts[s] == 1 for s in links)
    assert all(counts[s] == 2 for s in E)
    assert all(counts[s] == 4 for s in singles)
    for s in powers:
        i = abs(s[0])
        bonus = (1 + (i==2)) if len(s)==1 else 0
        assert counts[s] == 2*8*3**(i-1)-1-len(s)+bonus
    for sign in (1,-1):
        for i,j in permutations(range(1,4),2):
            if abs(i-j)==1:
                assert ((-sign*i,j) in S) == (sign==1)
        for i in range(1,4):
            for u,v in product(choices,repeat=2):
                assert ((u+(i*sign,)+v) in S) == (u==v)
    print(f"Free-product marking: all {len(S)} triangle counts and swap tests passed.")

def pairings():
    N,d = 4,4
    # Exact count from all multigraph edge multiplicity vectors by
    # assigning all half-edges, retaining loops and parallel edges.
    def signatures(deg, i=0, pairs=()):
        while i<N and deg[i]==0:
            i+=1
        if i==N:
            yield pairs
            return
        for j in range(i,N):
            if deg[j]-(i==j)<=0 or (pairs and pairs[-1]>(i,j)):
                continue
            a=deg.copy()
            a[i]-=1
            a[j]-=1
            yield from signatures(a,i,pairs+((i,j),))
    count=0
    seen=set()
    for graph in signatures([d]*N):
        assert graph not in seen
        seen.add(graph)
        multi=Counter(graph)
        den=prod(factorial(m) * (2**m if i==j else 1)
                 for (i,j),m in multi.items())
        ways,rem=divmod(factorial(d)**N,den)
        bad={v for (i,j),m in multi.items() if m>1 or i==j for v in (i,j)}
        assert rem==0 and ways>=factorial(d)**(N-len(bad))
        count+=ways
    assert count==prod(range(1,N*d,2))
    for p,q in product(permutations(range(N)),repeat=2):
        z=tuple(sorted(tuple(sorted(t)) for a in (p,q) for t in enumerate(a)))
        assert z in seen
    print(f"Socket count: {len(seen)} graphs, {count} pairings, 576 permutation pairs.")

def ranks():
    # Test the recovery algorithm with deliberate collisions among
    # neighbor colors not required to differ.
    gen=Random(432159)
    tests=0
    for r in range(2,13):
        N=211
        for trial in range(4):
            order=gen.sample(range(N),N)
            steps=gen.sample(range(1,N//2),r)
            graph={v:[order[(j+sign*s)%N] for s in steps for sign in (1,-1)]
                   for j,v in enumerate(order)}
            aux={v:set() for v in graph}
            for vs in graph.values():
                for i in range(0,2*r-2,2):
                    for y in vs[i+1:]:
                        aux[vs[i]].add(y)
                        aux[y].add(vs[i])
            assert max(map(len,aux.values()))<=2*r*r-2
            p={}
            for v in gen.sample(range(N),N):
                taken={p[y] for y in aux[v] if y in p}
                p[v]=next(t for t in range(2*r*r-1) if t not in taken)
            stored={x:[sorted({p[y] for y in vs[i:]}).index(p[vs[i]])
                       for i in range(0,2*r-2,2)] for x,vs in graph.items()}
            rem={x:set(vs) for x,vs in graph.items()}
            for i in range(r-1):
                out={}
                for v,vs in rem.items():
                    color=sorted({p[y] for y in vs})[stored[v][i]]
                    opt=[y for y in vs if p[y]==color]
                    assert opt==[graph[v][2*i]]
                    out[v]=opt[0]
                    tests+=1
                for x,y in out.items():
                    rem[x].remove(y)
                    rem[y].remove(x)
            assert all(rem[x]==set(vs[-2:]) for x,vs in graph.items())
    print(f"Rank decoder: {tests} directed choices, all residual paths/cycles correct.")

if __name__ == "__main__":
    cantor()
    markings()
    pairings()
    ranks()
    print("Finite checks only. See the mathematical arguments in the paper.")
