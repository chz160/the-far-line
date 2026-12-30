from itertools import permutations,product
from functools import lru_cache
def draw(alive,acc,tg,mode):
    out={}
    if mode=='sim':
        for hits in product([0,1],repeat=len(alive)):
            p=1;dead=set()
            for i,h in zip(alive,hits):
                a=acc[i] if tg[i] is not None else 0
                p*=a if h else 1-a
                if h: dead.add(tg[i])
            k=tuple(x for x in alive if x not in dead)
            if p: out[k]=out.get(k,0)+p
    else:
        ps=list(permutations(alive))
        for o in ps:
            st={frozenset(alive):1/len(ps)}
            for i in o:
                n={}
                for s,p in st.items():
                    if i in s and tg[i] in s:
                        n[s-{tg[i]}]=n.get(s-{tg[i]},0)+p*acc[i]; n[s]=n.get(s,0)+p*(1-acc[i])
                    else: n[s]=n.get(s,0)+p
                st=n
            for s,p in st.items():
                k=tuple(sorted(s)); out[k]=out.get(k,0)+p
    return out
def game(acc,tg,mode,cont=False):
    r={}
    for s,p in draw((0,1,2),acc,tg,mode).items():
        if len(s)==2 :
            a,b=s
            for s2,q in draw(s,acc,{a:b,b:a},mode).items(): r[s2]=r.get(s2,0)+p*q
        elif len(s)==3 and cont:
            r2=draw(s,acc,tg,mode)
            for s2,q in r2.items(): r[s2]=r.get(s2,0)+p*q
        else: r[s]=r.get(s,0)+p
    return r
def summ(r):
    return [round(100*r.get((i,),0),1) for i in range(3)]+[round(100*sum(v for k,v in r.items() if len(k)==n),1) for n in (2,3,0)]
def pay(r): return [sum(v/len(k) for k,v in r.items() if i in k and len(k)<3) for i in range(3)]
ring={0:1,1:2,2:0}; E=(.7,)*3; U=(.9,.7,.5)
for cont in (False,True):
    print('cont',cont)
    print('sim ring',summ(game(E,ring,'sim',cont)));print('seq ring',summ(game(E,ring,'seq',cont)))
    print('strongest',summ(game(U,{0:1,1:0,2:0},'seq',cont)))
    tot={}
    for t in product((1,2),(0,2),(0,1)):
        for k,v in game(U,dict(enumerate(t)),'seq',cont).items(): tot[k]=tot.get(k,0)+v/8
    print('random',summ(tot))
    print('collude',summ(game(E,{0:2,1:2,2:0},'seq',cont)), 'C->B',summ(game(E,{0:2,1:2,2:1},'seq',cont)))
    # colluders sharing pool: do not shoot each other at 2nd draw
    for acc,m in ((E,'sim'),(E,'seq'),(U,'seq'),((.8,.7,.6),'seq'),((.75,.7,.65),'seq'),((.71,.7,.69),'seq')):
        S=list(product((1,2,None),(0,2,None),(0,1,None)));ne=[]
        for t in S:
            b=pay(game(acc,dict(enumerate(t)),m,cont));ok=True
            for i in range(3):
                for d in (0,1,2,None):
                    if d==i: continue
                    u=list(t);u[i]=d
                    if pay(game(acc,dict(enumerate(u)),m,cont))[i]>b[i]+1e-9: ok=False
            if ok: ne.append(t)
        print(acc,m,len(ne),ne)
