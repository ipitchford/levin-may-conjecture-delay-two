# NUMERICAL ILLUSTRATION ONLY - not part of the proof. Random sampling in floating point (mpmath, 40 digits).
# The proof of inequality (3.1) is the exact certificate verify/verify.py.
# Independent numerical sanity check of the decrease inequality, written from the paper's coefficient table only.
from mpmath import mp, mpf, sqrt, exp
import random
mp.dps=40
A=(sqrt(5)-1)/2; B=mpf(1)/3; L=mpf(-7)/5; U=mpf(3)/4
p={2:[116270,-31350,128810,-91190,-135080,110000],3:[32451,-71042,-15285,32451,12280,123274,-58762,-81678,26311,35953],
   4:[3630,770,2420,0,6490,6600,-19580,-24420,0,26400,53130,21450,-51260,-32780,30580]}
q={2:[-110000,97460,-103730,18810,103730,0],3:[-11653,96596,3005,-11653,15285,-83192,111881,-20041,-100228,56751],4:[0]*15}
g={2:[-36,-34,-81,0,0,61],3:[-18,0,0,-47,0,0,-3,0,0,0],4:[0,-7]+[0]*12+[27]}
def mons(d):  # order: k increasing 0..d, within k, j increasing 0..d-k; monomial u^(d-j-k) v^j w^k
    return [(d-j-k,j,k) for k in range(d+1) for j in range(d-k+1)]
def V(h,u,v,w):
    s=0
    for d in (2,3,4):
        for (a,b,c),pp,qq,gg in zip(mons(d),p[d],q[d],g[d]):
            s+=((pp+A*qq)/110000+h*gg/mpf(1000))*u**a*v**b*w**c
    return s
def check(h,X):
    al=A-(A-B)*h; u,v,w=X; Y=(v,w,w-al*(exp(u)-1)); S=u*u+v*v+w*w
    return V(h,*X)-V(h,*Y)-(S*S+h*S)/1000
random.seed(1); worst=mpf(10)
for t in range(200000):
    h=mpf(random.choice([0,1,random.random()])); X=[L+(U-L)*mpf(random.random()) for _ in range(3)]
    if random.random()<0.3:
        r=mpf(10)**(-random.randint(1,6)); X=[x*r for x in X]
    val=check(h,X); S=sum(x*x for x in X)
    rel=val/(S*S) if S>0 else val
    if rel<worst: worst=rel; wx=(h,X)
print('min of (drop - margin)/S^2 over 200k samples:',mp.nstr(worst,6),'at h=',mp.nstr(wx[0],4),[mp.nstr(x,4) for x in wx[1]])
