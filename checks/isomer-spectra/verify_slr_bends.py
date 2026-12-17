"""Exact independent checks for the one-bend SLR problem. Python 3 + SymPy.

Run: python -B checks/isomer-spectra/verify_slr_bends.py
No network access or repository files are needed. The last checks use actual
graph Laplacians. Finite tests of chains are separate from polynomial identities.
"""
from itertools import combinations, product
from sympy import Matrix, Rational as Q, eye, factor, symbols, zeros


S = Matrix([[55,34,34,-2,21], [24,16,15,0,10], [24,15,16,0,10],
            [9,6,6,1,4], [9,6,6,0,4]])
L = Matrix([[55,34,34,-2,21], [21,21,13,0,13], [24,16,15,0,10],
            [8,8,5,1,5], [8,8,5,0,5]])
J = eye(5)
J.row_swap(1, 2)
R = J*L*J
steps = {"S": S, "L": L, "R": R}
v = Matrix([320,144,144,56,55])
row = S[0,:]
K = Matrix([[0,0,0,0,1], [0,0,1,0,-2], [0,1,0,0,-2],
            [0,0,0,-2,2], [1,-2,-2,2,3]])
p = Matrix([[1,-1,0,0,-1]])
q = Matrix([[1,-3,2,0,-1]])


def central_identity():
    z, h, g, f, j = symbols("z h g f j")
    M = (z+2)*eye(6)
    for i in range(6):
        M[i, (i+1) % 6] = M[(i+1) % 6, i] = -1

    def seam(i, u, w):
        B = eye(6)[:,i:i+2]
        return B*Matrix([[u+w,u-w],[u-w,u+w]])*B.T

    M += seam(0,h,g)
    A = M + seam(3,f,j)
    B = M + seam(2,f,j)
    C = M + seam(4,f,j)
    delta = (A.det(method="domain-ge") - B.det(method="domain-ge")).expand()
    assert delta == (((z+4)*h+z*g+4*h*g)*((z+4)*f+z*j+4*f*j)).expand()
    assert (B.det(method="domain-ge")-C.det(method="domain-ge")).expand() == 0
    # The intermediate 4-by-4 calculation in the Schur proof.
    t,x,y = symbols("t x y")
    E = Matrix([[x,-1,0,-y],[-1,t,-1,0],[0,-1,t,-1],[-y,0,-1,x]])
    P = Matrix([[f+j,f-j],[f-j,f+j]])
    mid, first = E.copy(), E.copy()
    mid[1:3,1:3] += P
    first[:2,:2] += P
    term = (x**2-t*x-y**2+1)*((t+2)*f+(t-2)*j+4*f*j)
    assert (mid.det()-first.det()-term).expand() == 0
    D = (t-1+2*h)*(t+1+2*g)
    W = (x**2-t*x-y**2+1).subs({x:t-(t+h+g)/D,y:(1-h+g)/D})
    assert factor(D*W-((t+2)*h+(t-2)*g+4*h*g)) == 0
    print("Central polynomial identity for both bends:", factor(delta))


def transfer_identities():
    # The old Schur block is [[alpha,-delta],[-delta,beta]] in order (x,y).
    # Attach the five-edge path to v0=y, v1=x, keeping the shared edge once.
    alpha,beta,delta = symbols("alpha beta delta")
    M = 3*eye(6)
    M[0,0],M[1,1] = beta+1,alpha+1
    M[0,1] = M[1,0] = -delta
    for i in range(1,6):
        M[i,(i+1)%6] = M[(i+1)%6,i] = -1
    prior = Matrix([alpha*beta-delta**2,beta,alpha,delta,1])
    for i,step in zip((2,3,4),(L,S,R)):
        j = i+1
        rest = [t for t in range(6) if t not in (i,j)]
        got = Matrix([M.det(method="domain-ge"), M.minor_submatrix(i,i).det(),
                      M.minor_submatrix(j,j).det(), -M.minor_submatrix(j,i).det(),
                      M.extract(rest,rest).det()])
        assert (got-step*prior).expand() == zeros(5,1)
    A = 3*eye(6)
    for k in range(6):
        A[k,(k+1)%6] = A[(k+1)%6,k] = -1
    assert v == Matrix([A.det(),A.minor_submatrix(0,0).det(),
                        A.minor_submatrix(1,1).det(),-A.minor_submatrix(1,0).det(),
                        A[2:,2:].det()])
    print("All symbolic Schur-to-transfer identities and initial state verified.")


def certificate():
    assert v.T*K == row and K == K.T and J*K*J == K
    assert S*J == J*S and K*(S-L) == (p.T*q+q.T*p)/2
    assert K*(S-R) == J*K*(S-L)*J
    lo, hi = (430,430,166,160), (450,450,175,180)
    def inside(x):
        return x[0]>0 and all(l*x[0] <= 1000*u <= h*x[0]
                              for l,h,u in zip(lo,hi,x[1:]))
    assert inside(v)
    corners = [Matrix([1000,*t]) for t in product(*zip(lo,hi))]
    for M in steps.values():
        assert M.T*K == K*M and M[0,:] == row
        assert all(inside(M*x) for x in corners)
    for x in corners:
        assert 370 <= (p*x)[0] <= 410 and 330 <= (q*x)[0] <= 450
    losses = []
    for x, y in product(corners,repeat=2):
        fs = (x.T*K*S*y)[0]
        assert 23*10**6 < fs < 25*10**6
        for M in (L,R):
            loss = (x.T*K*(S-M)*y)[0]/fs
            assert Q(1,210) < loss < Q(1,120)
            losses.append(loss)
    assert Q(37,100)*Q(33,100)/25 > Q(1,210)
    assert Q(41,100)*Q(45,100)/23 < Q(1,120)
    assert Q(209,210)**2 < Q(119,120)
    print("Invariant box, bilinear identities, exact corner extrema:",
          min(losses), max(losses))
    return corners


def bend_count_certificate(corners):
    # X covers arbitrary prefixes. Y covers straight suffixes. A length
    # of at least two is covered by applying the last two steps to the box.
    X = [v] + [M*v for M in steps.values()] + [
        A*B*x for A,B,x in product(steps.values(),steps.values(),corners)]
    Y = [v,S*v] + [S*S*y for y in corners]
    assert len(X)==148 and len(Y)==18
    # Nonempty straight words are covered by Y[1:].
    assert all(any(x==t for t in X) for x in Y)
    V = 100000
    for M in (L,R):
        den, num = K*S, K*(S-M)
        extremal = []
        for xs,ys,low,high in [(X, Y[:1], 580,660), (X, Y[1:], 590,660),
                                (Y,Y,580,605)]:
            ratios = []
            for x in xs:
                num_x,den_x = x.T*num,x.T*den
                for y in ys:
                    u,w = (num_x*y)[0],(den_x*y)[0]
                    assert w>0 and low*w < V*u < high*w
                    ratios.append(u/w)
            extremal.append((min(ratios),max(ratios)))
        print("Exact vertex checks for", "L" if M==L else "R", extremal)
    lower = lambda b: Q(V-605,V)*Q(V-660,V)**(b-1)
    upper = lambda b: Q(V-580,V)*Q(V-590,V)**(b-1)
    assert all(lower(b) > upper(b+1) for b in range(1,10))
    print("Strictly separated bend-count ranges for 0,...,9 versus all larger counts.")


def straight_certificate():
    H = Matrix([[1,0,0,0],[0,1,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]])
    T = Matrix([[55,68,-2,21],[24,31,0,10],[9,12,1,4],[9,12,0,4]])
    w = Matrix([3,2,1,1])
    h = Matrix([[1,-1,0,-1]])
    assert H*T == S*H and H*T*w == v and h == p*H == q*H
    assert (h*w)[0] == 0
    pairs = list(combinations(range(4),2))
    W = Matrix([[T.extract(I,J_).det() for J_ in pairs] for I in pairs])
    I = eye(6)
    assert (W-I)*(W*W-47*W+I)*(W*W-167*W+I) == zeros(6)
    a = [0]+[(p*S**(i-1)*v)[0] for i in range(1,9)]
    assert a == [(h*T**i*w)[0] for i in range(len(a))]
    assert a[:5] == [0,121,10913,966948,85646071]
    d = {i:a[i]**2-a[i-1]*a[i+1] for i in range(1,8)}
    y = {i:d[i+1]-d[i] for i in range(1,7)}
    z = {i:y[i+2]-47*y[i+1]+y[i] for i in range(1,5)}
    assert d[1] == 14641
    assert (y[1],y[2]) == (2078220,330769020)
    assert (z[1],z[2]) == (38927506500,6500660478300)
    assert z[3] == 167*z[2]-z[1]
    print("Exterior-square identity and log-concavity initial values verified.")


def build(u):
    # u is the interior word without the initial marker or final operation.
    faces = [tuple(range(6))]
    x,y = 0,1
    order = 6
    for letter in u+"S":
        f = (y,x,*range(order,order+4))
        order += 4
        faces.append(f)
        i = {"L":2,"S":3,"R":4}[letter]
        x,y = f[i],f[i+1]
    edges = set()
    for i,f in enumerate(faces):
        assert len(set(f)) == 6
        for j,g in enumerate(faces[:i]):
            assert len(set(f) & set(g)) == (2 if i==j+1 else 0)
        current = {tuple(sorted(ab)) for ab in zip(f,f[1:]+f[:1])}
        assert len(edges & current) == int(i>0)
        edges.update(current)
    assert (order,len(edges)) == (4*len(faces)+2,5*len(faces)+1)
    lap = zeros(order)
    for a,b in edges:
        lap[a,a] += 1
        lap[b,b] += 1
        lap[a,b] = lap[b,a] = -1
    return lap


def direct(u):
    N = len(u)+2
    lap = build(u)
    cp = lap.charpoly().all_coeffs()
    # n=4N+2 is even, so [z^2]det(zI+L) equals [z^2]chi(z).
    assert cp[-1] == 0 and cp[-2] != 0
    det = (eye(lap.rows)+lap).det(method="domain-ge")
    assert det == sum((-1)**i*c for i,c in enumerate(cp))
    lap2 = lap*lap
    b = len(u)-u.count("S")
    assert sum(x*x for x in lap2) == 648*N-228+4*b
    state = v
    for t in u:
        state = steps[t]*state
    assert det == (row*state)[0]
    return cp[-3],det


def sample(n_max=14):
    a = [1,6]
    for i in range(2,n_max+1):
        a.append(6*a[-1]-a[-2])
    B = [0]+[4*i*a[i]+a[i-1] for i in range(1,n_max+1)]
    U = [0]+[(p*S**(i-1)*v)[0] for i in range(1,n_max+1)]
    count = 0
    for n in range(2,n_max+1):
        u0 = "S"*(n-2)
        base = direct(u0)
        count += 1
        distinct, multi = {}, []
        if n<=7:
            words = map("".join,product("SLR",repeat=n-2))
        else:
            words = ("S"*i+t+"S"*(n-3-i) for i in range(n-2) for t in "LR")
        for u in words:
            if u==u0:
                continue
            q2,f = direct(u)
            count += 1
            if len(u)-u.count("S") == 1:
                m = next(i+1 for i,t in enumerate(u) if t!="S")
                k = n-1-m
                assert base[0]-q2 == B[m]*B[k]
                assert base[1]-f == U[m]*U[k]
                assert distinct.setdefault(min(m,k),(q2,f)) == (q2,f)
            else:
                multi.append(f)
        line = [base]+[distinct[i] for i in sorted(distinct)]
        assert all(x>y and s>t for (x,s),(y,t) in zip(line,line[1:]))
        if multi:
            assert max(multi) < line[-1][1]
        if n==5:
            assert line == [(3937241,19759932457), (3875166,19642931749),
                            (3855445,19640838888)]
            assert line[1][1]-line[2][1] == 2092861 and max(multi) == 19526619168
            assert base[1]-line[1][1] == 117000708 and base[1]-line[2][1] == 119093569
            print("N=5 (q2, det):",line,"largest det with >=2 bends:",max(multi))
    pairs = [("S"+"L"*10, 70109167076258002463814957),
             ("LR"*5+"L", 70116516006169047542310776),
             ("L"*11, 69655135952371258320283616)]
    for word,expected in pairs:
        _,value = direct(word)
        assert value == expected
        print("N=13, interior word",word,"det =",value)
    assert pairs[2][1] < pairs[0][1] < pairs[1][1]
    if n_max == 14:
        assert count + len(pairs) == 500
    print("Direct graph checks:", count + len(pairs), "words including three N=13 examples.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that all exact checks are enabled.")
    central_identity()
    transfer_identities()
    bend_count_certificate(certificate())
    straight_certificate()
    sample()
