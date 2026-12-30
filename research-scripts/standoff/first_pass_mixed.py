import numpy as np, itertools
# One truel: 3 actions each per beat: 0=first other,1=second other,2=hold. Hit = out. Max R beats.
def outcomes(alive,acts,acc):
    # distribution over surviving sets
    d={frozenset(alive):1.0}
    for i in alive:
        t=acts[i]
        if t is None: continue
        nd={}
        for s,p in d.items():
            nd[s-{t}]=nd.get(s-{t},0)+p*acc[i]
            nd[s]=nd.get(s,0)+p*(1-acc[i])
        d=nd
    return d
def solve(acc,R,pay2,pay3,hold=True,seed=0,T=6000):
    rng=np.random.default_rng(seed)
    V={} ; policy={}; maxeps=0
    def term(s):
        n=len(s); v=np.zeros(3)
        for i in s: v[i]={1:1,2:pay2,3:pay3}[n]
        return v
    P={} # distribution of final sets
    for r in range(R+1):
        for n in (0,1,2,3):
            for s in map(frozenset,itertools.combinations(range(3),n)):
                if r==0 or n<=1: V[r,s]=term(s); P[r,s]={s:1.0}; continue
                A=sorted(s); ch=[[t for t in A if t!=i]+([None] if hold else []) for i in A]
                U=np.zeros([len(c) for c in ch]+[3]); D={}
                for idx in itertools.product(*[range(len(c)) for c in ch]):
                    d=outcomes(s,{A[k]:ch[k][idx[k]] for k in range(n)},acc)
                    D[idx]=d
                    U[idx]=sum(p*V[r-1,q] for q,p in d.items())
                # regret matching, average strategy per player, then exploitability
                x=[rng.dirichlet(np.ones(len(c))) for c in ch]; cum=[np.zeros(len(c)) for c in ch]; reg=[np.zeros(len(c)) for c in ch]
                def eu(k,x):
                    M=np.moveaxis(U[...,A[k]],k,0)
                    for j in range(n-1,-1,-1):
                        if j!=k:
                            ax=1+(j if j<k else j-1); M=np.tensordot(M,x[j],axes=(ax,0))
                    return M
                for t in range(T):
                    us=[eu(k,x) for k in range(n)]
                    for k in range(n):
                        reg[k]=np.maximum(reg[k]+us[k]-us[k]@x[k],0); 
                    x=[(g/g.sum() if g.sum()>1e-12 else xx) for g,xx in zip(reg,x)]
                    for k in range(n): cum[k]+=(t+1)*x[k]
                xb=[c/c.sum() for c in cum]
                for k in range(n):
                    u=eu(k,xb); maxeps=max(maxeps,u.max()-u@xb[k])
                v=np.zeros(3); fd={}
                for idx,d in D.items():
                    pr=np.prod([xb[k][idx[k]] for k in range(n)])
                    v+=pr*U[idx]
                    for q,p in d.items():
                        for f,pp in P[r-1,q].items(): fd[f]=fd.get(f,0)+pr*p*pp
                V[r,s]=v;P[r,s]=fd;policy[r,s]=[dict(zip([str(c) for c in ch[k]],np.round(xb[k],2))) for k in range(n)]
    f=frozenset((0,1,2)); fd=P[R,f]
    return dict(policy=policy[R,f],sole=[round(fd.get(frozenset((i,)),0),3) for i in range(3)],
      two=round(sum(p for q,p in fd.items() if len(q)==2),3),three=round(fd.get(f,0),3),none=round(fd.get(frozenset(),0),3),val=V[R,f].round(3).tolist(),eps=round(maxeps,4))
for R in (1,3):
  for acc in ((1,1,1),(.7,.7,.7),(.9,.7,.5),(.8,.7,.6)):
    for name,p2,p3 in (("survival share .5/.33",.5,1/3),("sole only",0,0),("split pot, 3 alive=0",.5,0)):
      seen=set()
      for sd in range(4):
        o=solve(acc,R,p2,p3,seed=sd); key=str(o['sole'])
        if key in seen: continue
        seen.add(key); print(R,acc,name,o)
