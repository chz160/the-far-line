import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('rules_table.py').read())
def show(name,payf,acc=E,mode='seq'):
    print(name)
    for b in (0,2):
        for c in (0,1):
            print('  B->%s C->%s'%('ABC'[b],'ABC'[c]),[ (n,round(100*payf(game(acc,{0:t,1:b,2:c},mode))[0],2)) for n,t in (('A->B',1),('A->C',2),('pass',None))])
show('split pot equal .7',pay)
sole=lambda r:[r.get((i,),0) for i in range(3)]
show('sole win only',sole)
show('gap 80/70/60',pay,(.8,.7,.6)); 
def ne(acc,payf,cont=False):
    o=[]
    for t in product((1,2,None),(0,2,None),(0,1,None)):
        b=payf(game(acc,dict(enumerate(t)),'seq',cont))
        if all(payf(game(acc,{**dict(enumerate(t)),i:d},'seq',cont))[i]<=b[i]+1e-9 for i in range(3) for d in (0,1,2,None) if d!=i): o.append(t)
    return o
print('sole NE',ne(E,sole))
# reward for direct kills: pot 1, plus w per hit? compute retarget variant: if target fallen, no shot. one draw only:
def onedraw(acc,t,payf): return payf(draw((0,1,2),acc,dict(enumerate(t)),'seq'))
def surv(r): return [sum(v for k,v in r.items() if i in k) for i in range(3)]
for b in (0,2):
  for c in (0,1): print('1 draw survival B->%s C->%s'%('ABC'[b],'ABC'[c]),[round(100*onedraw(E,(t,b,c),surv)[0],1) for t in (1,2,None)])
# sim check
import random
def mc(t,n=400000):
    w=[0]*3
    for _ in range(n):
        al=[0,1,2];tt=list(t)
        for d in range(2):
            o=al[:];random.shuffle(o)
            for i in o:
                if i in al and tt[i] in al and random.random()<.7: al.remove(tt[i])
            if len(al)!=2: break
            tt[al[0]],tt[al[1]]=al[1],al[0]
        if len(al)<3:
            for i in al:w[i]+=1/len(al)
    return [round(x/n*100,1) for x in w]
for t in product((1,2),(0,2),(0,1)): print(t,mc(t),[round(100*x,1) for x in pay(game(E,dict(enumerate(t)),'seq'))])
# grudge bonus: revenge/bounty value to make reading matter: "return fire" bonus x if you hit someone who aimed at you
def hitprob(t):
    # prob A lands a hit
    pass
