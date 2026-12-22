# NUMERICAL ILLUSTRATION ONLY - not part of the proof. High-precision floating point (mpmath, 60 digits).
# Iterates two orbits at the critical value alpha* for 2,000,000 steps and prints r_n and r_n*sqrt(n).
# At alpha* the linearisation is neutral; a weakly attracting equilibrium shows r_n ~ C/sqrt(n) (negative first Lyapunov coeff).
from mpmath import mp, mpf, exp, sqrt, nstr
mp.dps=60
a=(sqrt(5)-1)/2
for eps in (mpf('0.05'),mpf('0.01')):
    x=[a+eps,a,a-eps/2]   # x_{n-2},x_{n-1},x_n around equilibrium a
    out=[]
    for n in range(1,2000001):
        nxt=x[2]*exp(a-x[0]); x=[x[1],x[2],nxt]
        if n in (1000,10000,100000,1000000,2000000):
            r=max(abs(v-a) for v in x); out.append((n,nstr(r,6),nstr(r*sqrt(n),6)))
    print('eps',eps,out,flush=True)
