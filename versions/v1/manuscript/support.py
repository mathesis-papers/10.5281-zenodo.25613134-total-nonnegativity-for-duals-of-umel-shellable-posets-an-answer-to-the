"""Exact polynomial and integer decomposition tests for the rank networks."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from check import greedy

def entries(h, d):
    # Each word represents a path, with one letter (r, i) per crossing.
    out = {}
    for a in range(len(h)):
        for b in range(len(h)):
            out[a,b] = []
            if b < a:
                continue
            for s in product(*(range(h[r]) for r in range(a,b))):
                if all(d[r][i] <= j for r,(i,j) in enumerate(zip(s,s[1:]),a)):
                    out[a,b].append(tuple(enumerate(s,a)))
    return out

def expand(m, rows, cols, edges):
    poly = Counter()
    for p in permutations(cols):
        sign = (-1)**sum(x>y for x,y in combinations(p,2))
        for paths in product(*(m[a,b] for a,b in zip(rows,p))):
            mult = Counter(e for path in paths for e in path)
            poly[tuple(mult[e] for e in edges)] += sign
    return {z:c for z,c in poly.items() if c}

def feasible(z,h,d,rows,cols,q):
    last = ()
    for r,k in enumerate(h):
        block,z = z[:k],z[k:]
        for t in range(k+1):
            incoming = sum(x for i,x in enumerate(last) if d[r-1][i]<=t)
            present = q*(r in rows) + incoming - sum(block[:t])
            leaving = block[t] if t<k else q*(r in cols)
            if not leaving <= present <= q or (t==k and present!=leaving):
                return False
        last = block
    return True

def layer(z,h,q,t):
    result = []
    for k in h:
        u = 0
        for x in z[:k]:
            result.append((u+x+t)//q - (u+t)//q)
            u += x
        z = z[k:]
    return tuple(result)

def run():
    networks = minors = terms = 0
    counts = Counter()
    for n in range(4):
        for widths in product((1,2),repeat=n):
            h = widths+(0,)
            edges = [(r,i) for r,k in enumerate(h) for i in range(k)]
            for d in product(*(combinations_with_replacement(range(h[r+1]+1),h[r])
                               for r in range(n))):
                networks += 1
                m = entries(h,d)
                for size in range(n+2):
                    for rows,cols in product(combinations(range(n+1),size),repeat=2):
                        minors += 1
                        poly = expand(m,rows,cols,edges)
                        terms += len(poly)
                        assert all(c==1 for c in poly.values())
                        assert bool(poly)==greedy(h,d,rows,cols)
                        cuts = [sum(a<=r for a in rows)-sum(b<=r for b in cols)
                                for r in range(n)]
                        for q in (1,2,3):
                            # Net flow across each cut fixes the block total.
                            choices = [[x for x in product(range(q+1),repeat=k)
                                        if sum(x)==q*cuts[r]] for r,k in enumerate(widths)]
                            valid = {sum(z,()) for z in product(*choices)
                                     if feasible(sum(z,()),h,d,rows,cols,q)}
                            sums = {tuple(map(sum,zip(*zs)))
                                    for zs in combinations_with_replacement(poly,q)}
                            assert valid==sums
                            counts[q] += len(valid)
                            for z in valid:
                                layers = [layer(z,h,q,t) for t in range(q)]
                                assert all(x in poly for x in layers)
                                assert tuple(map(sum,zip(*layers)))==z
    print("Networks, minors, monomials",networks,minors,terms)
    print("Lattice points by dilation",dict(counts))

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    run()
