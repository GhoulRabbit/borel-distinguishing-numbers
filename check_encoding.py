"""Finite checks for the decoder in the revision. No third-party dependencies.

Vertex indices play the role of visible distance-two colors in these examples.
The checks cover all priority/shift combinations stated in the output and
additional multistep cases. They do not verify the infinite estimates.
"""
from itertools import permutations, product
from random import Random
from math import factorial


def inverse(p):
    result = [-1]*len(p)
    for x,y in enumerate(p):
        assert result[y] == -1
        result[y] = x
    return result


def send(graph, p, a, h, k):
    inv = inverse(p)
    record = []
    for x,neighbors in enumerate(graph):
        targets = [y for y in neighbors
                   if (a[x]+h[y]) % k <= (a[inv[y]]+h[y]) % k]
        targets.sort(key=lambda y:(h[y],y))
        record.append(targets.index(p[x])+1)
    return record


def receive(graph, code, a, h, k):
    # Only graph, ranks and public information enter here.
    pending = code[:]
    free = set(range(len(graph)))
    result = [-1]*len(graph)
    for cls in range(k):
        for rank in range(k):
            choices = []
            for x,neighbors in enumerate(graph):
                if result[x] >= 0 or (a[x]+cls) % k != rank:
                    continue
                current = sorted(y for y in neighbors if h[y] == cls and y in free)
                if pending[x] <= len(current):
                    choices.append((x,current[pending[x]-1]))
                else:
                    pending[x] -= len(current)
            for x,y in choices:
                assert y in free
                free.remove(y)
                result[x] = y
    assert not free
    return tuple(result)


def exhaustive(graph,k):
    assignments = list(product(range(k),repeat=len(graph)))
    number = 0
    for p in permutations(range(len(graph))):
        if any(y not in graph[x] for x,y in enumerate(p)):
            continue
        for a in assignments:
            for h in assignments:
                code = send(graph,p,a,h,k)
                assert receive(graph,code,a,h,k) == p
                number += 1
    return number


def multistep():
    rng = Random(1234321)
    cases = 0
    for n in range(5,40,2):
        for _ in range(24):
            order = list(range(1,(n+1)//2))
            rng.shuffle(order)
            names = list(range(n))
            rng.shuffle(names)
            inv = inverse(names)
            adj = [set(range(n))-{x} for x in range(n)]
            earlier = [s.copy() for s in adj]
            records, expected, known_radices = [], [], []
            k = rng.randrange(2,9)
            for step in order:
                p = tuple(names[(inv[x]+step)%n] for x in range(n))
                a = [rng.randrange(k) for _ in range(n)]
                h = [rng.randrange(k) for _ in range(n)]
                code = send(adj,p,a,h,k)
                b = inverse(p)
                upper = [sum((a[x]+h[y]) % k <= (a[b[y]]+h[y]) % k
                             for y in earlier[x]) for x in range(n)]
                assert all(1<=v<=bnd for v,bnd in zip(code,upper))
                records.append((code,a,h))
                expected.append(p)
                known_radices.append(upper)
                for x,y in enumerate(p):
                    adj[x].remove(y)
                    adj[y].remove(x)
            # Test mixed-radix packing using the exact block upper bounds.
            packed = [0]*n
            for (code,_,_),bounds in zip(records,known_radices):
                for x in range(n):
                    packed[x] = packed[x]*bounds[x]+code[x]-1
            decoded = []
            for bounds in reversed(known_radices):
                step = []
                for x in range(n):
                    packed[x],rem = divmod(packed[x],bounds[x])
                    step.append(rem+1)
                decoded.append(step)
            assert not any(packed)
            adj = earlier
            for code,(_,a,h),p in zip(reversed(decoded),records,expected):
                result = receive(adj,code,a,h,k)
                assert result==p
                for x,y in enumerate(result):
                    adj[x].remove(y)
                    adj[y].remove(x)
            assert not any(adj)
            cases += 1
    return cases


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O')
    complete = [set(range(4))-{x} for x in range(4)]
    bipartite = [set(range(3,6)) if x<3 else set(range(3)) for x in range(6)]
    num1 = exhaustive(complete,3)
    num2 = exhaustive(bipartite,2)
    assert num1 == 9*3**8 and num2 == factorial(3)**2*2**12
    print('K4, three priorities, exhaustive:',num1)
    print('K3,3, two priorities, exhaustive:',num2)
    print('Multistep tests on odd complete graphs:',multistep())
    print('All finite checks passed.')
