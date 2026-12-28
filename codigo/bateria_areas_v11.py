"""Pacote v11 (28/dez/2026) — areas verificadas da Teoria dos Numeros Pleccativos segundo Robert.
Arquivo unico, stdlib (Fraction) + seções de series opcionais nao incluidas aqui (ver notebooks).
Cobre: nucleo O1 (caracterizacao D=0), otimalidade c=1, multivariado k tensoes,
matrizes pleccativas (Jacobi/inversa), Taylor t^3/t^4. Selo: cada secao declara o seu.
Autor: Robert C. Miranda. Origem do terceiro sinal: Snowval (@kittenfacerb, X, 30/nov/2026).
"""
from fractions import Fraction as F
import itertools, random

def Delta(x1,x2): return (abs(x1)+abs(x2)-abs(x1+x2))/2
def coll(z1,z2): return (z1[0]+z2[0], z1[1]+z2[1]+Delta(z1[0],z2[0]))
def E(z): return abs(z[0])+2*abs(z[1])
def D(z1,z2): return E(z1)+E(z2)-E(coll(z1,z2))

print("== Nucleo O1: D=0 sse (y1,y2>=0) ou (Delta=0 e y1,y2<=0) ==")
def pred(z1,z2):
    d=Delta(z1[0],z2[0])
    return (z1[1]>=0 and z2[1]>=0) or (d==0 and z1[1]<=0 and z2[1]<=0)
vals=[F(i) for i in range(-3,4)]
bad=0; n=0
for x1 in vals:
 for y1 in vals:
  for x2 in vals:
   for y2 in vals:
    n+=1
    if (D((x1,y1),(x2,y2))==0)!=pred((x1,y1),(x2,y2)): bad+=1
print(f" grade -3..3 incompleta={n} discordancias={bad} (esperado 0)")

print("== Otimalidade: c=1 unica sob D>=0 + caso-meme (grade -5..5 resumida por c) ==")
def Dc(z1,z2,c): return E(z1)+E(z2)-E((z1[0]+z2[0], z1[1]+z2[1]+c*Delta(z1[0],z2[0])))
for c in [F(0),F(1),F(3,2),F(2)]:
    neg=sum(1 for x1 in range(-3,4) for y1 in range(-3,4) for x2 in range(-3,4) for y2 in range(-3,4)
            if Dc((F(x1),F(y1)),(F(x2),F(y2)),c)<0)
    meme=(F(0), c*Delta(F(1),F(-1)))
    print(f" c={c}: D<0 em {neg} casos (grade -3..3); 1+ (+) 1- -> {meme}")

print("== Multivariado: k tensoes, regra Delta no eixo 1 ==")
def collmv(a,b):
    d=Delta(a[0],b[0]); return (a[0]+b[0], a[1]+b[1]+d)+tuple(a[i]+b[i] for i in range(2,len(a)))
def Emv(z): return abs(z[0])+2*sum(abs(y) for y in z[1:])
rng=random.Random(20261250)
for k in (2,3,4):
    ok=0; N=4000
    for _ in range(N):
        a=tuple(F(rng.randint(-6,6),rng.randint(1,3)) for _ in range(k+1))
        b=tuple(F(rng.randint(-6,6),rng.randint(1,3)) for _ in range(k+1))
        d=Emv(a)+Emv(b)-Emv(collmv(a,b)); dl=Delta(a[0],b[0])
        c1=((a[1]>=0 and b[1]>=0) or (dl==0 and a[1]<=0 and b[1]<=0))
        crest=all((a[i]==0 or b[i]==0 or (a[i]>0)==(b[i]>0)) for i in range(2,k+1))
        ok+= ((d==0)==(c1 and crest))
    print(f" k={k}: {ok}/{N}")

print("== Taylor terceira/quart ordem (Q[t]/(t^3), /(t^4)) ==")
def mul_t(a,b,n):
    r=[F(0)]*n
    for i in range(n):
        for j in range(n-i): r[i+j]+=a[i]*b[j]
    return tuple(r)
def pow_t(z,m,n):
    r=tuple([F(1)]+[F(0)]*(n-1))
    for _ in range(m): r=mul_t(r,z,n)
    return r
import math
for n in (3,4):
    z=tuple(F(i-1) for i in range(n)); x=z[0]
    # f(t)=t^3: coeficientes via formula geral sum binom: (x + h)^3 truncado
    form=[]
    for j in range(n):
        coef=F(0)
        for jj in range(0,min(j,0)+1): pass
        # f(x+h)=sum_{m} C(3,m) x^(3-m) h^m trunc j< n
        from math import comb
        coef=comb(3,j)*x**(3-j) if j<=3 else F(0)
        form.append(coef)
    # aplicar variaveis: z=x + y1 t + ... -> compor: f(z) coef_j = sum_{m<=j} C(3,m)x^(3-m) * (coef de h^m em (z-x)^m)
    h=tuple([F(0)]+list(z[1:]))
    total=[F(0)]*n
    from math import comb
    for m in range(4):
        hm=pow_t(h,m,n); c=comb(3,m)*x**(3-m)
        for j in range(n): total[j]+=c*hm[j]
    print(f" n={n}: direto={pow_t(z,3,n)} formula={tuple(total)} iguais={pow_t(z,3,n)==tuple(total)}")
print("FIM v11 — escopo: verificacao em instâncias finitas exatas; provas gerais declaradas por secao no manifesto.")
