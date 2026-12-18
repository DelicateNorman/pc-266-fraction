"""Finite diagnostics of the fractional-locking proof. Run with assertions."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, prod
from collections import Counter

if not __debug__:
    raise SystemExit("do not disable assertions")


def constants():
    assert 4*15**22 < 16**22 and 4*15**21 > 16**21
    assert 260*5**32 < 6**32
    for t in (64,128,256,512,1024):
        a = 4*(t+1)
        # Upward decimal rounding for the two finite losses' residual factor.
        lo,hi = 10**6,2*10**6
        while lo+1<hi:
            mid=(lo+hi)//2
            if mid**t >= a*a*10**(6*t):
                hi=mid
            else:
                lo=mid
        assert (hi-1)**t < a*a*10**(6*t) <= hi**t
        print("depth",t,"factor <=",hi,"/ 10^6")
    for d in [2,4,8,2**160]:
        for r in [1,2,3,4,127,2**128]:
            for sign in [-1,1]:
                det = r*(d+1)**2-(r-1)+sign*d*(1-r)-r*d*d
                assert det>=1+d*(r+1)
                assert r*F(1,r+1)-F(r,r+1)==0
    print("endpoint sizes and 48 comparison minors passed")


def fourier():
    # k=1, M=4: invert every possible set of equations imposing common label h.
    words = list(product(range(4),repeat=4))
    def parity(u,y):
        return (-1)**sum((a&b).bit_count() for a,b in zip(u,y))
    hits=0
    for r in range(1,5):
        for A in combinations(range(4),r):
            for h in range(4):
                # Uniform conditional h-shift absorbs h; y = measured labels xor h.
                terms=[u for u in words if sum(bool(t) for t in u)>=2 and
                       all(not u[i] or i in A for i in range(4))]
                for x in words:
                    y=tuple(a^h for a in x)
                    matches=sum(y[i]==0 for i in A)
                    left=4*matches-4**r*(matches==r)
                    right=(r-1)-sum(parity(u,y) for u in terms)
                    assert left==right
                    hits+=1
    # Misnormalizing the common intersection as a pair gives the wrong answer.
    assert 4*3-4**2 != 4*3-4**3
    print("pointwise cancellation:",hits,"cases")
    for w in range(1,8):
        # At one block compare direct enumeration of type/bit pairs.
        nums=Counter()
        for letters in product([0,0b01,0,0b10],repeat=w):
            a=0
            for t in letters:
                a ^= t
            nums[a]+=1
        factor=1-F(nums[3],2*4**w)
        assert factor == 1-(1-F(2,2**w))/8
        assert (factor<=F(15,16))==(w>=2)
    print("supports 1..7; singleton control correctly fails contraction")


def layers():
    checks=0
    for b,t in [(2,1),(2,4),(2,6),(4,3)]:
        coords=list(product(range(b),repeat=t))
        for i in range(t):
            after=Counter()
            target=Counter()
            for j in range(i+1,t+1):
                for coord in coords:
                    after[j-1,coord[:j-1],coord] += F(1,len(coords)*b**j)
            for j in range(i,t):
                for coord in coords:
                    target[j,coord[:j],coord] += F(1,len(coords)*b**(j+1))
            assert after==target
            assert sum(after.values()) == sum(F(1,b**j) for j in range(i+1,t+1))
            checks+=1
        assert sum(F(1,b**j*(b**(t-j)+1)) for j in range(t+1)) <= F(t+1,b**t)
    print("exact prefix shifts:",checks,"including final-digit erasure")


def auxiliary():
    # Independent enumeration of the truncated vector in the eigenbasis (r varies).
    import numpy as np
    for rs in ([1,2,4,8],[3,1,1,2,2],[4,4,1,4,1,2]):
        U=np.array([[1.]])
        for r in rs:
            unitary=np.array([[np.sqrt(r),1],[1,-np.sqrt(r)]])/np.sqrt(r+1)
            U=np.kron(U,unitary)
        for ell in range(len(rs)+1):
            cut=U[:,0].copy()
            cut[[j for j in range(len(cut)) if j.bit_count()>ell]]=0
            prob=sum(prod(F(1 if bit else r,1+r) for bit,r in zip(word,rs))
                     for word in product([0,1],repeat=len(rs)) if sum(word)<=ell)
            weights=(U.T @ (cut/np.linalg.norm(cut)))**2
            assert abs(weights[0]-float(prob))<1e-13
            assert abs(sum(weights[1:])-1+float(prob))<1e-13
    print("18 heterogeneous truncations including r=1 passed")


def blocks():
    import numpy as np
    def perm(L):
        U=np.zeros((64,64),dtype=int)
        for a,b in product(range(8),repeat=2):
            z=L(a^b)
            U[(a^z)*8+(b^z),8*a+b]=1
        return U
    def pt(M):
        return M.reshape(8,8,8,8).transpose(0,3,2,1).reshape(64,64)
    S=perm(lambda z: (z>>1))
    T=perm(lambda z: (z&1)<<2)
    I=np.eye(64,dtype=int)
    assert np.array_equal(S@T,T@S)
    for J in [I,S,T,S@T]:
        W=pt(J)
        if J is S or J is T or J is I:
            assert np.array_equal(W@W,I)
        else:
            # |W| = W^2/2 if W^3=4W, and trace(W^2)=64.
            assert np.array_equal(W@W@W,4*W)
            assert np.trace(W@W)==64
            assert np.array_equal(pt(W@W)@pt(W@W),4*I)
    print("binary register permutations and both absolute-value norms passed")


def payoffs():
    # Stress-test the COMMON step with two potentials having different losses.
    from random import Random
    rng=Random(2161)
    for t in [4,16,64,128,512]:
        for _ in range(32):
            a=[rng.randrange(1,4*(t+1)+1) for _ in range(t)]
            b=[rng.randrange(1,4*(t+1)+1) for _ in range(t)]
            a.sort(reverse=True)
            b.sort(reverse=True)
            a.append(1)
            b.append(1)
            best=min(max(F(a[i],a[i+1]),F(b[i],b[i+1])) for i in range(t))
            assert best**t <= (4*(t+1))**2
    # End-to-end ratios alone can miss the absence of a common step.
    assert 2*F(1,2)==1 and F(1,2)*2==1
    assert min(max(x,y) for x,y in [(2,F(1,2)),(F(1,2),2)])>1
    print("160 pairs of monotone profiles; nonmonotone counterexample passed")


def bells():
    import numpy as np
    for k in [1,2,3]:
        d=2**k
        vec=[]
        for x,z in product(range(d),repeat=2):
            M=np.zeros((d,d),dtype=int)
            for a in range(d):
                M[a,x^a]=(-1)**((a&z).bit_count())
            # Discard the first of two Alice-local registers in the flag model.
            assert np.array_equal(M.T@M,np.eye(d))
            vec.append(M.ravel())
        assert np.array_equal(np.stack(vec)@np.stack(vec).T,d*np.eye(d*d))
        P=np.array([np.outer(v,v).reshape([d]*4).transpose(0,3,2,1)
                    .reshape(d*d,d*d) for v in vec])
        for u in range(d*d):
            W=sum((-1)**((u&h).bit_count())*A for h,A in enumerate(P))
            assert np.array_equal(W@W,d*d*np.eye(d*d))
    print("84 Bell character checks and complete local flag erasure passed")


if __name__=="__main__":
    constants()
    layers()
    auxiliary()
    blocks()
    payoffs()
    fourier()
    bells()
