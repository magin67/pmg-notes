# Cross-check only: bring the original implementation in after the independent derivation.
import audit_bicyclic as test
import verify_profiles as orig
from recover_bicyclic import theta_signature
from itertools import product

def compare():
    S=test.S
    a,b=test.log3iv(2,1)
    qs=[orig.denominator(n) for n in (82,105,140)]
    for q in qs:
        p=(a*q+S//2)//S
        assert test.gcd(p,q)==1 and max(abs(p*S-a*q),abs(p*S-b*q))*q<S
    assert (orig.ALPHA-orig.ERR)*S<=a*orig.SCALE<=b*orig.SCALE<=(orig.ALPHA+orig.ERR)*S
    count=0
    d1={}
    d2={}
    for j in range(1,700):
        for e in ([1,-1] if j<520 else [-1]):
            u,v=3**j+e*2**j,3**j
            lo,hi=test.log3iv(u,v)
            val=orig.log3_scaled(u,v)
            assert (val-orig.ERR)*S<=lo*orig.SCALE<=hi*orig.SCALE<=(val+orig.ERR)*S
            if j<520 and (e==1 or j>1):d1[j,e]=test.gap(qs[1],(lo,hi))
            if e==-1:d2[j]=(lo,hi)
            count+=1
    print('log comparisons',count)
    g1=min(d1.values())
    g2=min(test.gap(qs[2],d2[i],d2[j]) for i in range(1,520) for j in range(i,700) if (i,j)!=(1,1))
    print('tested old denominators independently:',[len(str(q)) for q in qs],g1*10**10//S,g2*10**10//S)
    assert min(g1,g2)*10**10>S

def compare_theta():
    count=0
    for lengths in product(range(1,5),repeat=3):
        if lengths.count(1)>1:continue
        for signs in product((1,-1),repeat=3):
            b,c,i=test.stats(lengths,signs)
            assert theta_signature(lengths,signs)==(b,c,tuple(i))
            count+=1
    print("Transfer formula comparisons",count)

if __name__=="__main__":
    compare()
    compare_theta()
