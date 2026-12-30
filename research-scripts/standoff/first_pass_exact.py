import itertools, functools
# exact pure-NE enumeration + fixed-policy evaluation. order=False: all shots land together. order=True: shots land in a random order, the fallen don't fire
def res(alive,acts,acc,order):
    out={}
    perms=list(itertools.permutations(alive)) if order else [tuple(alive)]
    for perm in perms:
        d={frozenset(alive):1/len(perms)}
        for i in perm:
            if acts[i] is None: continue
            nd={}
            for s,p in d.items():
                if order and i not in s: nd[s]=nd.get(s,0)+p; continue
                h=s-{acts[i]}
                nd[h]=nd.get(h,0)+p*acc[i]; nd[s]=nd.get(s,0)+p*(1-acc[i])
            d=nd
        for s,p in d.items(): out[s]=out.get(s,0)+p
    return out
def mk(acc,order,R,pay):
    @functools.lru_cache(None)
    def fin(r,s): # duel continuation: both fire, to R draws; truel handled by caller
        if r==0 or len(s)<2: return {s:1.0}
        assert len(s)==2
        a,b=sorted(s); o={}
        for q,p in res((a,b),{a:b,b:a},acc,order).items():
            for f,pp in fin(r-1,q).items(): o[f]=o.get(f,0)+p*pp
        return o
    return fin
def pay(s,mode):
    v=[0,0,0]; n=len(s)
    for i in s: v[i]= 1 if n==1 else (mode[0] if n==2 else mode[1])
    return v
def final(acts,acc,order,R,cont):
    fin=mk(acc,order,R,None); o={}
    for q,p in res((0,1,2),acts,acc,order).items():
        if len(q)==3 and R>1: 
            for f,pp in (cont or {q:1.0}).items(): o[f]=o.get(f,0)+p*pp
        else:
            for f,pp in fin(R-1,q).items(): o[f]=o.get(f,0)+p*pp
    return o
def show(o): return 'win A/B/C %s two %.2f three %.2f none %.2f'%('/'.join('%.2f'%o.get(frozenset((i,)),0) for i in range(3)),sum(p for q,p in o.items() if len(q)==2),o.get(frozenset((0,1,2)),0),o.get(frozenset(),0))
nm=lambda a:''.join('-' if x is None else 'ABC'[x] for x in a)
mode=(.5,0)
opts=[(1,2,None),(0,2,None),(0,1,None)]
for order in (False,True):
  for acc in ((.7,.7,.7),(.9,.7,.5),(.8,.7,.6)):
    for R in (1,2):
      print('ORDER' if order else 'SIMUL',acc,'draws',R)
      T={a:final(dict(enumerate(a)),acc,order,R,None) for a in itertools.product(*opts)}
      U={a:[sum(p*pay(q,mode)[i] for q,p in o.items()) for i in range(3)] for a,o in T.items()}
      for a in T:
        if all(U[a][i]>=max(U[a[:i]+(x,)+a[i+1:]][i] for x in opts[i])-1e-9 for i in range(3)): print('  NE',nm(a),show(T[a]))
      av={}
      for a in itertools.product((1,2),(0,2),(0,1)):
        for q,p in T[a].items(): av[q]=av.get(q,0)+p/8
      print('  random targets',show(av))
