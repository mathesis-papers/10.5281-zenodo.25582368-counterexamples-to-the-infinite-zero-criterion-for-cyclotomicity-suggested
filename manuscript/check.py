"""Exact finite comparisons of two ways to compute cyclotomic exponents."""
from math import gcd

N = 2048

def from_membership(k):
    # Multiplying by 1-x takes a first difference of membership indicators.
    member = [1] + [0]*N
    for g in (3, 4*k, 5*k):
        for n in range(g, N+1):
            member[n] |= member[n-g]
    assert not member[5*k-3] and all(member[5*k-2:])
    p = [1] + [member[i]-member[i-1] for i in range(1, N+1)]
    if k == 2:
        assert p[:9] == [1,-1,0,1,-1,0,1,-1,1] and not any(p[9:])
    # In -xP'/P the coefficient at n is the sum of d e_d over d | n.
    terms = [(i,c) for i,c in enumerate(p) if i and c]
    b = [0]*(N+1)
    for n in range(1,N+1):
        b[n] = -n*p[n] - sum(c*b[n-i] for i,c in terms if i < n)
    return invert(b)

def invert(b):
    e = [0]*(N+1)
    for d in range(1,N+1):
        e[d], remainder = divmod(b[d], d)
        assert not remainder
        for j in range(2*d,N+1,d):
            b[j] -= b[d]
    return e

def main():
    if not __debug__:
        raise SystemExit("Run Python with assertions enabled.")
    # Power sums of the roots of z^3-z^2+1.
    powers = [3,1,1]
    for n in range(3,N+1):
        powers.append(powers[n-1]-powers[n-3])
    cubic = invert(powers)
    assert cubic == from_membership(1)
    count = 0
    for k in range(2,41):
        if gcd(k,3) != 1:
            continue
        e = from_membership(k)
        for n in range(1,N+1):
            predicted = int(n == 1) - (n == 3) - (n == k) + (n == 3*k)
            if n % k == 0:
                predicted += cubic[n//k]
            assert predicted == e[n], (k,n)
        count += 1
    print(f"{count} semigroups and the base cubic, indices 1 through {N}: all identities passed.")
    print("Zero indices for the base cubic in this range:", [n for n in range(1,N+1) if not cubic[n]])

if __name__ == "__main__":
    main()
