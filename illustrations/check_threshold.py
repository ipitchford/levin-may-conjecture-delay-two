# NUMERICAL ILLUSTRATION ONLY - not part of the proof. Floating-point (NumPy).
# Prints the local-stability threshold for delays d=1,2,3 by bisection on the spectral radius,
# and runs a random-start sweep for d=2 at alpha = 0.50, 0.58, 0.61, 0.617.
# Local-stability threshold for x_{n+1}=x_n exp(a - x_{n-d}) and a cheap non-rigorous global sweep for d=2.
import numpy as np, math
for d in (1,2,3):
    a_formula = 2*math.cos(math.pi*d/(2*d+1))
    # bisection on spectral radius of lambda^{d+1} - lambda^d + a
    def rho(a):
        c=[1,-1]+[0]*(d-1)+[a]; return max(abs(np.roots(c)))
    lo,hi=0.01,2.0
    for _ in range(80):
        m=(lo+hi)/2
        (lo,hi)=(m,hi) if rho(m)<1 else (lo,m)
    print(f"d={d}: bisection a*={lo:.12f}  2cos(pi d/(2d+1))={a_formula:.12f}")
print("golden (sqrt5-1)/2 =", (math.sqrt(5)-1)/2)
a=(math.sqrt(5)-1)/2
r=np.roots([1,-1,0,a]); print("roots at a*:", r, np.abs(r))
print("LTT 3/(2(d+1)) d=2:", 3/6, " TT 3/(2(d+1))+1/(2(d+1)^2):", 3/6+1/18, " Yorke-class sharp (NTT08 q=1,k=2): 2-sqrt2 =", 2-math.sqrt(2))
# Non-rigorous sweep: random positive initial data, d=2
rng=np.random.default_rng(1)
for a in (0.50,0.58,0.61,0.617):
    N=4000; X=rng.uniform(1e-3,8.0,size=(N,3))  # (x_{n-2},x_{n-1},x_n)
    for n in range(200000):
        new = X[:,2]*np.exp(a-X[:,0]); X=np.column_stack((X[:,1],X[:,2],new))
    err=np.max(np.abs(X-a),axis=1)
    print(f"a={a}: max dist to equilibrium after 2e5 steps over {N} ICs = {err.max():.3e}, median {np.median(err):.3e}")
