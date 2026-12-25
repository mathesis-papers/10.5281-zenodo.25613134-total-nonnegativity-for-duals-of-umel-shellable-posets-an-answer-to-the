"""Compare the greedy disjoint-path test with exact minors of rank networks."""
from itertools import combinations, combinations_with_replacement, permutations, product
from math import comb

def determinant(m, rows, cols):
    ans = 0
    for p in permutations(cols):
        term = 1
        for j, c in enumerate(p):
            term *= m[rows[j]][c]
            if sum(k > c for k in p[:j]) % 2:
                term = -term
        ans += term
    return ans

def matrix(h,d,w):
    # Enumerate all increasing index sequences by checking each consecutive pair.
    m = []
    for a in range(len(h)):
        row = [0]*a
        for b in range(a,len(h)):
            v = 0
            for seq in product(*(range(h[j]) for j in range(a,b))):
                if any(y < d[a+k][x] for k,(x,y) in enumerate(zip(seq,seq[1:]))):
                    continue
                term = 1
                for j,x in enumerate(seq,a):
                    term *= w[j][x]
                v += term
            row.append(v)
        m.append(row)
    return m

def greedy(h,d,rows,cols):
    lower = {}
    for a,b in reversed(list(zip(rows,cols))):
        if a > b:
            return False
        leave = {}
        entry = 0
        for r in range(a,b):
            for x in range(entry,h[r]):
                if d[r][x] > lower.get(r+1,-1):
                    leave[r] = x
                    entry = d[r][x]
                    break
            else:
                return False
        leave[b] = h[b]
        lower.update(leave)
    return True

def check(h,d,w,boolean=False):
    m = matrix(h,d,w)
    n = len(h)
    if boolean:
        assert all(m[a][b]==comb(n-1-a,b-a) for a in range(n) for b in range(a,n))
    count = pos = 0
    for k in range(n+1):
        for rows in combinations(range(n),k):
            for cols in combinations(range(n),k):
                z = determinant(m,rows,cols)
                assert z>=0 and (z>0)==greedy(h,d,rows,cols)
                pos += z>0
                count += 1
    return count,pos

if __name__=='__main__':
    cases = total = positive = 0
    for n in range(4):
        for h in product(range(1,4),repeat=n):
            h += (0,)
            w = [[1+(r+x)%3 for x in range(h[r])] for r in range(n)]
            for d in product(*(combinations_with_replacement(range(h[r+1]+1),h[r]) for r in range(n))):
                cnt,pos = check(h,d,w)
                cases += 1
                total += cnt
                positive += pos
    print('General grids, minors, positive minors:',cases,total,positive)
    for n in range(7):
        h = list(range(n,-1,-1))
        print('Boolean rank, minors, positive minors:',n,*check(h,[list(range(k)) for k in h],[[1]*k for k in h],True))
