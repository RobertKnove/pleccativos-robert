"""Bateria O1 - Colisao fora de P+ (pre-registrada 28/dez/2026, autorizada pelo Robert)
Seed: 20261231 | Aritmetica exata (Fraction) | Arquivo unico, stdlib
Definicoes (Compendio v9.1):
  E(z)=|x|+2|y| ; Delta=(|x1|+|x2|-|x1+x2|)/2
  (x1+y1|) (+) (x2+y2|) = (x1+x2) + (y1+y2+Delta)|
  D = E(z1)+E(z2)-E(z1 (+) z2) = 2(|y1|+|y2|+Delta-|y1+y2+Delta|) >= 0
Hipotese H2: D=0  <=>  (y1>=0 e y2>=0) ou (Delta=0 e y1<=0 e y2<=0)
Sanidade H3: D>=0; comutatividade; associatividade conferidas nos casos.
"""
import random, collections, json
from fractions import Fraction as F

def delta(x1,x2): return (abs(x1)+abs(x2)-abs(x1+x2))/2
def coll(z1,z2):
    return (z1[0]+z2[0], z1[1]+z2[1]+delta(z1[0],z2[0]))
def E(z): return abs(z[0])+2*abs(z[1])
def D(z1,z2): return E(z1)+E(z2)-E(coll(z1,z2))
def in_Pplus(z): return z[1] >= 0
def H2_pred(z1,z2):
    d = delta(z1[0],z2[0])
    return (z1[1]>=0 and z2[1]>=0) or (d==0 and z1[1]<=0 and z2[1]<=0)
def classe(z1,z2):
    def s(y): return '+' if y>0 else ('0' if y==0 else '-')
    return f"{s(z1[1])}{s(z2[1])} Δ{'=0' if delta(z1[0],z2[0])==0 else '>0'}"

def avaliar(pares, rotulo):
    stats = collections.defaultdict(lambda: dict(n=0,d0=0,dmin=None,dmax=None,dsum=F(0)))
    contra_H2=[]; contra_Dneg=[]; h1_falhas=[]; 
    for z1,z2 in pares:
        d=D(z1,z2); c=classe(z1,z2)
        st=stats[c]; st['n']+=1; st['d0']+= (d==0)
        st['dmin']= d if st['dmin'] is None or d<st['dmin'] else st['dmin']
        st['dmax']= d if st['dmax'] is None or d>st['dmax'] else st['dmax']
        st['dsum']+=d
        if (d==0) != H2_pred(z1,z2): contra_H2.append((z1,z2,str(d)))
        if d<0: contra_Dneg.append((z1,z2,str(d)))
        # H1 prediz D=0 iff ambos em P+
        if (d==0) != (in_Pplus(z1) and in_Pplus(z2)): h1_falhas.append((z1,z2,str(d)))
    print(f"\n=== {rotulo} (n={sum(s['n'] for s in stats.values())}) ===")
    for c in sorted(stats):
        s=stats[c]; print(f"{c:8s} n={s['n']:6d}  D=0: {s['d0']:6d} ({100*s['d0']/s['n']:5.1f}%)  Dmin={s['dmin']} Dmax={s['dmax']} Dmed={float(s['dsum']/s['n']):.3f}")
    print(f"Contraexemplos a H2: {len(contra_H2)} | D<0: {len(contra_Dneg)} | Falhas da H1 (D=0 fora/nao em P+): {len(h1_falhas)}")
    if contra_H2[:5]:
        for ex in contra_H2[:5]: print("  H2 contra:", ex)
    if h1_falhas[:3]:
        for ex in h1_falhas[:3]: print("  H1 falha (ex):", ex)
    return stats, contra_H2, contra_Dneg, h1_falhas

# 1) Grade exata inteiros -5..5
vals=[F(i) for i in range(-5,6)]
grade=[((x1,y1),(x2,y2)) for x1 in vals for y1 in vals for x2 in vals for y2 in vals]
st_g, cH2_g, cDn_g, h1_g = avaliar(grade, "GRADE EXATA -5..5")

# 2) Busca aleatoria racional, seed 20261231
rng=random.Random(20261231)
def rat():
    return F(rng.randint(-20,20), rng.randint(1,6))
busca=[((rat(),rat()),(rat(),rat())) for _ in range(20000)]
st_b, cH2_b, cDn_b, h1_b = avaliar(busca, "BUSCA ALEATORIA seed 20261231")

# 3) Sanidade: comutatividade + associatividade em amostra da grade
def coll3(a,b,c): return coll(coll(a,b),c)
rng2=random.Random(7)
amostra=[( (F(rng2.randint(-5,5)),F(rng2.randint(-5,5))), (F(rng2.randint(-5,5)),F(rng2.randint(-5,5))), (F(rng2.randint(-5,5)),F(rng2.randint(-5,5)))) for _ in range(3000)]
com_ok=all(coll(a,b)==coll(b,a) for a,b,_ in amostra)
ass_ok=all(coll3(a,b,c)==coll(a,coll(b,c)) for a,b,c in amostra)
print(f"\nComutatividade (3000 casos): {'OK' if com_ok else 'FALHOU'} | Associatividade (3000 casos): {'OK' if ass_ok else 'FALHOU'}")

# 4) Exemplo H1 ja conhecido
z1=(F(1),F(-1)); z2=(F(2),F(-2))
print(f"Exemplo manual: {z1} (+) {z2} = {coll(z1,z2)}  E: {E(z1)}+{E(z2)} -> {E(coll(z1,z2))}  D={D(z1,z2)} (conserva, fora de P+)")

resumo=dict(seed=20261231,
  grade=dict(n=len(grade), contra_H2=len(cH2_g), Dneg=len(cDn_g), falhas_H1=len(h1_g)),
  busca=dict(n=len(busca), contra_H2=len(cH2_b), Dneg=len(cDn_b), falhas_H1=len(h1_b)),
  comutativa=bool(com_ok), associativa=bool(ass_ok))
open('resultados/bateria_O1_resumo.json','w').write(json.dumps(resumo,indent=2))
print("\nRESUMO:", json.dumps(resumo))
