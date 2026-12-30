from itertools import permutations,product
def play(aim,p=.7,draws=2):
    # aims fixed; returns list of (prob, alive, dropped{i:by})
    res=[]
    for o in permutations(range(3)):
        def rec(k,alive,by,pr):
            if k==3: res.append((pr,alive,by)); return
            s=o[k]; t=aim[s]
            if s not in alive or t is None or t not in alive: return rec(k+1,alive,by,pr)
            rec(k+1,alive-{t},{**by,t:s},pr*p); rec(k+1,alive,by,pr*(1-p))
        rec(0,frozenset(range(3)),{},1/6)
    if draws==2:
        q=sum(r[0] for r in res if len(r[1])==3); r1=[r for r in res if len(r[1])<3]
        r2=play(aim,p,1); return r1+[(q*a,b,c) for a,b,c in r2]
    return res
def ev(aim,i,cut,unaimed,draws=2):
    e=0; att=[j for j in range(3) if aim[j]==i]
    for pr,al,by in play(aim,draws=draws):
        if i not in al or len(al)==3: continue
        share=1/len(al)
        ok=any(by.get(j)==i for j in att) or (not att and unaimed)
        e+=pr*share*(1 if ok else 1-cut)
    return e*100
for draws in(1,2):
  for cut in(0,.25,.4,.5):
    for un in(0,1):
        # attacker B(1) aims A, C(2) aims B ; A picks B or C
        a=ev((1,0,1),0,cut,un,draws);b=ev((2,0,1),0,cut,un,draws)
        # none aim at A: B->C,C->B ; both aim
        n=ev((1,2,1),0,cut,un,draws); t=ev((1,0,0),0,cut,un,draws); ps=ev((None,0,1),0,cut,un,draws)
        print(draws,cut,'unaimed ok' if un else 'unaimed cut',f'shoot attacker {a:.1f} other {b:.1f} gap {a-b:.1f} none-aim {n:.1f} both {t:.1f} pass {ps:.1f}')
r=play((1,2,0))
import collections
c=collections.Counter()
for pr,al,_ in r:c[len(al)]+=pr
print(c)
for draws in (1,2):
  x=play((1,2,0),draws=1);print('ring all miss',sum(p for p,a,_ in x if len(a)==3))
# hint reliability
for h in (.65,.7,.75): print(h,'majority of 3',h**3+3*h*h*(1-h), 'agree of 2', h*h/(h*h+(1-h)**2))
def eq(cut,un):
    out=[]
    for aim in product((1,2,None),(0,2,None),(0,1,None)):
        if all(ev(aim,i,cut,un)>=max(ev(aim[:i]+(t,)+aim[i+1:],i,cut,un) for t in [None]+[j for j in range(3) if j!=i])-1e-9 for i in range(3)): out.append(aim)
    return out
for cut in(.25,.4,.5):
  for un in (0,1): print(cut,un,eq(cut,un))
