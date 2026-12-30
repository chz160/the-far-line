from itertools import permutations,product
from functools import lru_cache
from collections import Counter
@lru_cache(None)
def one(aim,alive,p):
    c=Counter()
    for o in permutations(sorted(alive)):
        n=1
        for i in range(2,len(alive)+1): n*=i
        def rec(k,al,by,pr):
            if k==len(o): c[(al,by)]+=pr; return
            s=o[k]; t=aim[s]
            if s not in al or t is None or t not in al: return rec(k+1,al,by,pr)
            rec(k+1,al-{t},by|{(s,t)},pr*p); rec(k+1,al,by,pr*(1-p))
        rec(0,alive,frozenset(),1/n)
    return dict(c)
# rule "first": bonus only for dropping someone who aimed at you in draw 1 (either draw); rule "any": any draw
def out(aim,p=.7,two='shoot'):
    r=Counter()
    for (al,by),pr in one(aim,frozenset(range(3)),p).items():
        d1=frozenset(x for x in by if aim[x[1]]==x[0])
        if len(al)==1: r[(al,d1,d1)]+=pr; continue
        if len(al)==3: a2=aim
        else:
            x,y=sorted(al); a2=[None]*3; a2[x]=y;a2[y]=x
            if two=='truce': r[(al,d1,d1)]+=pr; continue
        for (al2,by2),q in one(tuple(a2),al,p).items():
            f=d1|frozenset(x for x in by2 if aim[x[1]]==x[0]); an=d1|frozenset(x for x in by2 if a2[x[1]]==x[0])
            r[(al2,f,an)]+=pr*q
    return r
def ev(aim,i,cut,rule,un,two='shoot'):
    e=0;att=[j for j in range(3) if aim[j]==i]
    for (al,f,an),pr in out(aim,two=two).items():
        if i in al and len(al)<3:
            d=f if rule=='first' else an
            ok=any(s==i for s,_ in d) or (un and not att)
            e+=pr/len(al)*(1 if ok else 1-cut)
    return e*100
for aim in ((1,2,0),(1,0,0),(1,0,1)):
    c=Counter(); 
    for (al,_,_),pr in out(aim).items(): c[tuple(sorted(al)) if len(al)<3 else 'all']+=pr
    print(aim,{k:round(v*100,1) for k,v in c.items()})
r=one((1,2,0),frozenset(range(3)),.7);c=Counter()
for (al,_),pr in r.items(): c[len(al)]+=pr
print('after first draw ring',c)
r=one((1,0,0),frozenset(range(3)),.7);c=Counter()
for (al,_),pr in r.items(): c[len(al)]+=pr
print('after first draw mutual',c)
for two in('shoot',):
 for rule in('first','any'):
  for un in(0,1):
   for cut in(.25,.4,.5):
    f=lambda aim:ev(aim,0,cut,rule,un,two)
    a,b=f((1,0,1)),f((2,0,1)); 
    print(two,rule,un,cut,f'attacker {a:.1f} other {b:.1f} gap {a-b:.1f} none {f((1,2,1)):.1f} both {f((1,0,0)):.1f} pass {f((None,0,1)):.1f} mutual-other-shoots-attackerless',)
    eq=[]
    for aim in product((1,2,None),(0,2,None),(0,1,None)):
        g=lambda i,t:ev(aim[:i]+(t,)+aim[i+1:],i,cut,rule,un,two)
        if all(g(i,aim[i])>=max(g(i,t) for t in [None]+[j for j in range(3) if j!=i])-1e-9 for i in range(3)): eq.append(aim)
    print('  eq',len(eq),(1,2,0) in eq)
