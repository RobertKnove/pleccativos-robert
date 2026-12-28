# Validacao algébrica final pós-promocao (28/12/2026) — seeds novas 20261270, Fraction exato
import random, itertools
from fractions import Fraction as F
r=random.Random(20261270)
def Delta(x1,x2): return (abs(x1)+abs(x2)-abs(x1+x2))/2
def coll(z1,z2): return (z1[0]+z2[0], z1[1]+z2[1]+Delta(z1[0],z2[0]))
def E(z): return abs(z[0])+2*abs(z[1])
def D(z1,z2): return E(z1)+E(z2)-E(coll(z1,z2))
def pred(z1,z2):
    d=Delta(z1[0],z2[0]); return (z1[1]>=0 and z2[1]>=0) or (d==0 and z1[1]<=0 and z2[1]<=0)
print("== item 3 (O1): caracterizacao D=0, 100k pares seed 20261270 ==")
bad=neg=0
for i in range(100000):
    sc=10**r.choice([0,0,0,3,6,9,12]) if i%113==0 else 1
    def rv(): return F(r.randint(-80,80)*sc, r.randint(1,9))
    a=(rv(),rv()); b=(rv(),rv()); d=D(a,b)
    if d<0: neg+=1
    if (d==0)!=pred(a,b): bad+=1
print(f" discordancias={bad} D<0={neg}")
print("== item 2 (otimalidade): c=1 meme + c>1 quebra ==")
for c in [F(1),F(3,2),F(2)]:
    negc=sum(1 for _ in range(20000) if (lambda a,b: E(a)+E(b)-E((a[0]+b[0],a[1]+b[1]+c*Delta(a[0],b[0])))<0)(
        (F(r.randint(-10,10),r.randint(1,3)),F(r.randint(-10,10),r.randint(1,3))),
        (F(r.randint(-10,10),r.randint(1,3)),F(r.randint(-10,10),r.randint(1,3)))) )
    print(f" c={c}: meme={c*Delta(F(1),F(-1))} D<0={negc}/20000")
print("== item 1 (multivariado): k=2,3,4,5 ==")
def Emv(z): return abs(z[0])+2*sum(abs(y) for y in z[1:])
for k in (2,3,4,5):
    ok=0; N=20000
    for _ in range(N):
        a=tuple(F(r.randint(-8,8),r.randint(1,4)) for _ in range(k+1))
        b=tuple(F(r.randint(-8,8),r.randint(1,4)) for _ in range(k+1))
        dd=Delta(a[0],b[0])
        res=(a[0]+b[0],a[1]+b[1]+dd)+tuple(a[i]+b[i] for i in range(2,k+1))
        d=Emv(a)+Emv(b)-Emv(res)
        c1=((a[1]>=0 and b[1]>=0) or (dd==0 and a[1]<=0 and b[1]<=0))
        crest=all((a[i]==0 or b[i]==0 or (a[i]>0)==(b[i]>0)) for i in range(2,k+1))
        ok+=((d==0)==(c1 and crest))
    print(f" k={k}: {ok}/{N}")
print("FIM validacao final — veredito nos escopos declarados; nenhum escopo ampliado.")
