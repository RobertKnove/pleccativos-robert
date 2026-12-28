# Equações e cálculos descobertos — Teoria dos Números Pleccativos segundo Robert
## Lista completa, com selo de cada item

**Robert C. Miranda · 28 de dezembro de 2026**
*Origem do terceiro sinal: Snowval (@kittenfacerb, X, 30/nov/2026).*
Selo: **[provado]** demonstração completa · **[verificado]** conferido em aritmética exata finita · **[aberto]** enunciado sem prova.

---

## A. Definições (o vocabulário)

| Símbolo | Nome | Definição |
|---|---|---|
| \(\mathbb{P}\) | Anel Polarizado | \(\mathbb{Q}[|]/(|{}^{2})\); elementos \(z = x + y\|\), \(x,y\in\mathbb{Q}\) |
| \(0\bullet\) | zero estacionário | \((0,0)\) — repouso, distinto de \(y\mid\ (y\neq0)\) |
| \(\mathcal{N}\) | Radical Nilpotente | \(\{0 + y\mid\}\); \(\mathcal{N}^{2} = \{0\bullet\}\) |
| \(\mathbb{P}_{+}\) | Submonoide Positivo | \(\{x + y\mid : y \geq 0\}\) |
| \(\mathbb{P}^{\times}\) | grupo das unidades | \(\{x + y\mid : x \neq 0\}\) |
| \(\tau\) | Conjugado de Alívio | \(\tau(x+y\|) = x - y\mid\) — automorfismo de anel |
| \(\sigma\) | Reflexão Aditiva | \(\sigma(x+y\|) = -x + y\mid\) — involução aditiva, **não** preserva 1 |
| \(\Delta\) | defeito de colisão | \(\Delta(x_1,x_2) = \frac{|x_1|+|x_2|-|x_1+x_2|}{2} \geq 0\) |
| \(E\) | peso formal | \(E(x+y\|) = |x| + 2|y|\) |
| \(\Psi\) | razão pleccativa | \(\Psi(z) = |y|/|x|\) (\(x\neq0\)); \(0\) em \(0\bullet\); \(+\infty\) em \(y\mid\ (y\neq0)\) |
| \(\varepsilon(x)\) | correção de Φ_Y | \(\varepsilon(x) = \min(x,0) = \frac{x-|x|}{2}\) |
| \(\Phi_Y\) | Projeção Cônica em Y | \(\Phi_Y(x+y\|) = x + \bigl(y + \varepsilon(x)\bigr)\omega\), \(\omega = e^{2\pi i/3}\), \(\omega^{2} = -1-\omega\) |
| \(\oslash_{\mathrm{fib}}\) | Regularização de Fibra | operador por casos do §F abaixo |
| \(\alpha, v, w\) | parâmetros do feixe | \(v\in\ker A\), \(w\in\ker A^{\top}\), \(\mathrm{adj}(A) = c\,vw^{\top}\), \(\alpha = \mathrm{tr}(\mathrm{adj}(A)B) = c\,w^{\top}Bv\) |

Operações do anel: \(\;(x_1+y_1|)(x_2+y_2|) = x_1x_2 + (x_1y_2+y_1x_2)|\); soma componente a componente.

## B. O núcleo algébrico **[provado]**

1. **Unicidade de \(|^{2}=0\bullet\) (Teorema 2.1).** Em \(\mathbb{Q}[|]/(|{}^{2}-a-b|)\), exigir (C1) "\(\tau\) é automorfismo de anel" força \(b=0\); exigir (C2) "\(\mathcal{N}=\mathbb{Q}|\) fechado sob multiplicação" força \(a=0\). Logo \((a,b)=(0,0)\) é o único caso com ideal nilpotente não-trivial. Classificação sobre ℚ: \(a=0\) duais · \(a=r^{2}>0\) cindida \(\mathbb{Q}\times\mathbb{Q}\) · \(a>0\) não-quadrado corpo real \(\mathbb{Q}(\sqrt a)\) · \(a<0\) corpo imaginário \(\mathbb{Q}(\sqrt a)\).
2. **Inverso:** \((x+y\|)^{-1} = \dfrac1x - \dfrac{y}{x^{2}}|\) sse \(x\neq0\). Verificação: \((2+3|)(\tfrac12-\tfrac34|) = 1\).
3. **Cálculo exato (Taylor dual):** \(f(x+y|) = f(x) + y f'(x)|\), para \(f\) derivável. Daí: \(f(x+y|) = f(x) + yf'(x)| + \bigl(\tfrac{y^{2}}{2}f''(x) + y_2 f'(x)\bigr)t^{2}\) em \(\mathbb{Q}[t]/(t^{3})\) **[verificado]**.
4. **Identidade trigonométrica de leitura:** \(\sin^{2}\theta + \cos^{2}\theta = 1{+}\) **[verificado numericamente, 40+ casas — nível de leitura, não decorre só de 3]**.
5. **Determinante polarizado:** \(\det\nolimits_{\mathbb{P}}(A+B|) = \det A + \mathrm{tr}\bigl(\mathrm{adj}(A)B\bigr)|\); inversa dual \((A+B|)^{-1} = A^{-1} - (A^{-1}BA^{-1})|\) quando \(\det A \neq 0\) **[verificado: 3×3 29/29, 4×4 30/30, via coeficiente de det(A+tB) por Vandermonde de grau n]**.

## C. Colisão — o coração da teoria **[provado]**

6. **Colisão:** \((x_1+y_1|) \oplus (x_2+y_2|) = (x_1+x_2) + \bigl(y_1+y_2+\Delta(x_1,x_2)\bigr)|\).
7. **Balanço:** \(E(z_1)+E(z_2) = E(z_1\oplus z_2) + D(z_1,z_2)\), com
\[
D(z_1,z_2) = 2\bigl(|y_1|+|y_2|+\Delta - |y_1+y_2+\Delta|\bigr) \geq 0.
\]
8. **Caracterização da conservação (O1):** \(D = 0 \iff |y_1|+|y_2|+\Delta = |y_1+y_2+\Delta| \iff\) **(i)** \(y_1,y_2\geq0\) **ou (ii)** \(\Delta=0\) e \(y_1,y_2\leq0\). *[Prova pela igualdade na desigualdade triangular. Conferência: grade −5..5 (14.641) + busca racional (20.000), 0 contraexemplos.]*
9. **Conservação fora de \(\mathbb{P}_{+}\):** \((1-1|) \oplus (2-2|) = (3-3|)\): \(E: 9 \to 9\), \(D=0\).
10. **Soma simultânea sob ⊕:** para \(n\) parcelas, o desvio total é \(\Delta_{\mathrm{total}} = \frac{\sum|x_i| - |\sum x_i|}{2}\), independente de ordem e agrupamento — **⊕ é associativa e comutativa** **[provado nos casos; identidade algébrica acima]**.
11. **Otimalidade da regra \(+Δ\):** entre as regras \(c\cdot\Delta\), \(c=1\) é a **única** com (i) \(D_c\geq0\) sempre, (ii) associatividade, (iii) \(1{+}\oplus 1{-} = 1|\). Contraexemplos: \(c>1\): fluxos \(1,-1\), \(y_1=y_2=t>0\) ⟹ \(D_c = 2(1-c) < 0\). \(c<0\): \(y_1=y_2=-t\), \(t\) grande ⟹ \(D_c = 2(1+c) < 0\) **[provado dentro da classe]**.
12. **Variante repartida:** \((x_1+y_1|) \oplus_{\mathrm{rep}} (x_2+y_2|)\) com \(\Delta/k\) em cada eixo de tensão: associativa (só nas tensões), \(D\geq0\), zeros ⟺ \(\Delta=0\) e coordenadas de mesmo sinal. **Não domina** a regra canônica — ex.: \(v=(-2,-2), w=(1,2)\): \(D_{\mathrm{eixo1}} = 14\), \(D_{\mathrm{rep}} = 12\); noutros quadrantes inverte **[provado/verificado; fica como variante, não substitui a Definição 6]**.
13. **Não-distributividade** de ⊕ sobre ⊗ nos casos verificados **[verificado]**.

## D. Multivariado **[provado — promoção confirmada pelo autor, 28/12/2026]**

14. Para \(k\) tensões \(z = x + \sum_{i=1}^{k} y_i|_i\), com \(\Delta\) desviado só para o eixo 1:
\[
D = 0 \iff \underbrace{(y_{11},y_{21} \text{ satisfazem o Teorema 8})}_{\text{eixo 1}} \ \wedge\ \underbrace{\forall i\geq2:\ y_{1i}y_{2i} \geq 0}_{\text{demais eixos}}.
\]
*Prova:* \(D/2\) é soma de termos não-negativos por eixo; anula-se sse cada termo se anula. *[Conferência: k=1..4, até 390.625 pares exatos, 0 discordâncias.]*

## E. A ponte de 120° — \(\Phi_Y\) e seus defeitos **[provado/verificado]**

15. **Defeito aditivo:** \(\Phi_Y(z_1)+\Phi_Y(z_2) = \Phi_Y(z_1+z_2) - \Delta(x_1,x_2)\,\omega\). Corolário: \(\Phi_Y(a{+})+\Phi_Y(a{-}) = -a\omega\) (\(a>0\)).
16. **Defeito multiplicativo:** com \(b_i = y_i+\varepsilon(x_i)\),
\[
\Phi_Y(z_1\!\otimes\! z_2) - \Phi_Y(z_1)\Phi_Y(z_2) = \bigl(b_1b_2,\; b_1b_2 + \eta\bigr),\qquad \eta = \begin{cases} -2x_1x_2, & x_1<0 \wedge x_2<0,\\ 0, & \text{demais casos.}\end{cases}
\]
No quadrante \(x_1,x_2<0\) o defeito **nunca** é \(0\): se \(b_1b_2=0\), resta \(\eta\neq0\). *[Prova por expansão direta com \(\omega^{2}=-1-\omega\); conferência 6.561 casos exatos, 0 falhas.]*
16b. **Defeito multiplicativo para k fatores [provado — promoção autorizada pelo autor, 28/dez/2026].** Com \(P_{k-1}=z_1\otimes\cdots\otimes z_{k-1}\), \(B_{k-1}=y(P_{k-1})+\varepsilon(x(P_{k-1}))\), \(b_k=y_k+\varepsilon(x_k)\) e \(\eta_k=-2x(P_{k-1})x_k\) se \(x(P_{k-1})<0\) e \(x_k<0\), senão 0:
\[
D_k = \Phi_Y(P_k)-\Phi_Y(z_1)\cdots\Phi_Y(z_k) = \bigl(B_{k-1}b_k(1+\omega)+\eta_k\omega\bigr) + D_{k-1}\,\Phi_Y(z_k).
\]
*Derivação:* Proposição 7 aplicada aos blocos \(P_{k-1}\) e \(z_k\), com \(\Phi_Y(P_{k-1})=\Phi_Y(z_1)\cdots\Phi_Y(z_{k-1})+D_{k-1}\). *Conferência:* 20.000 produtos de 3–5 fatores e 72.000 permutações de 4 fatores, 0 falhas (Fraction). *Aberto no escopo:* quando \(D_k=0\) com \(k\) fatores (O3).

17. **Conjugação:**
 - \(\Phi_Y(\tau(z)) = \bigl(a,\ -b + 2\varepsilon(a)\bigr)\) em coordenadas \((a,b)\) de \(\Phi_Y(z)\); o conjugado com defeito é involução.
 - \(\Phi_Y(\sigma(z)) = (-a,\ b-a)\) — \(\sigma\) **sem** conjugado limpo de fase.
18. **Norma de Eisenstein × peso pleccativo:** \(N(a+b\omega) = a^{2}-ab+b^{2}\) **não** é \(E\): ex. \(z=0+1|\): \(N(\Phi_Y(z)) = 1\) mas \(E(z) = 2\); \(z=(2,-1)\): \(N=7\), \(E=4\). São pesos de geometrias distintas — não misturar **[verificado]**.

**Limites conhecidos de Φ_Y (bateria de quebra v13, 28/dez/2026):** a fórmula de 2 fatores **não** se repete para 3+ fatores sem o termo transportado do item 16b (igualdade direta em só 152/3.000 na bateria); a condição de anulamento do defeito total segue **[aberto O3]**.

## F. Sistemas singulares — \(\oslash_{\mathrm{fib}}\) e o Teorema 5.1 **[verificado nos casos]**

19. **Operador (por casos):** para \(z_2 \neq 0\bullet\):
 - \(x_2 \neq 0:\ z_1 \oslash_{\mathrm{fib}} z_2 = z_1 \otimes z_2^{-1}\);
 - \(x_2 = 0,\ y_2\neq0,\ x_1=0:\ z_1 \oslash_{\mathrm{fib}} z_2 = (y_1/y_2){+}\);
 - \(x_2 = 0,\ y_2\neq0,\ x_1\neq0:\ z_1 \oslash_{\mathrm{fib}} z_2 = (x_1/y_2)|\).
20. **Termo líder:** \(\det(A+tB) = \alpha t + O(t^{2})\) sob \(\mathrm{posto}(A)=n-1\), \(\alpha = \mathrm{tr}(\mathrm{adj}(A)B) \neq 0\) **[verificado: α=2 (3×3), α=−12 (4×4), α=8 (5×5), por interpolação exata]**.
21. **Regimes:** compatível (\(w^{\top}f_0=0\)): \(u_0\) único; \(u_1(s) = u_{1,\mathrm{part}} + s\,v\). Bloqueado: resíduo \(\left[\frac{w^{\top}f_0}{\alpha}\right]v\). Gauges: \(u_1^{\mathrm{MP}} = u_{1,\mathrm{part}} - \frac{v^{\top}u_{1,\mathrm{part}}}{v^{\top}v}v\); \(u_1^{\mathrm{pert}} = u_{1,\mathrm{part}} - \frac{w^{\top}Bu_{1,\mathrm{part}}}{w^{\top}Bv}v\) (correção registrada: norma² \(9/121\) vs \(9/242\)).
22. **Inversa dual regular:** \((A+B|)^{-1} = A^{-1} - (A^{-1}BA^{-1})|\) para \(\det A \neq 0\).
23. **Fronteira (resultado negativo):** posto \(\leq n-2\) ⟹ \(\mathrm{adj}(A)=0\), \(\alpha\equiv0\); e o posto **não** fixa a ordem: famílias 4×4 posto 2 com \(\det = t^{2}\) e \(\det = t^{3}\) **[verificado — qualquer fibra dupla precisa de hipótese extra]**.

## G. Somas infinitas **[critério provado; convergência aberta]**

24. **Critério:** \(\sum_k z_k\) converge em \(\mathbb{P}\) ⟺ convergem separadamente \(\sum x_k\) e \(\sum y_k\).
25. **Caso misto sai de \(\mathbb{P}\):** fluxos \((-1)^k/k\) (convergem) com tensões \(1/k\) (divergem) ⟹ sem limite em \(\mathbb{P}\). **Sob colisão repetida** (Δ acumulado): convergência **[aberta]** — truncamentos exatos mostram acúmulo, não provam divergência.

## H. Classificação de séries — F1 e F2 **[verificado, com fracassos]**

26. **F1 (Estrutural):** \(\Omega_1 = \min(|\mathrm{incl}_{ant}|,|\mathrm{incl}_{atual}|)\) (média móvel \(m=5\), blocos \(\Delta h=10\)); ativa se \(\Omega_1 \geq \tau_R = 0{,}12\) e \(\mathrm{incl}_{ant}\cdot\mathrm{incl}_{atual} < 0\) (gatilho \(\nabla b\)).
27. **F2 (Turbulento):** \(\Omega_2 = \min_i|\Delta_i| \cdot \bigl(0{,}15 + 0{,}85\,\mathrm{prox}_{0{,}5}^{2}\bigr)\), \(\mathrm{prox}_{0{,}5} = \mathrm{clip}(1-2|x-0{,}5|,0,1)\); ativa se \(\Omega_2 \geq 0{,}12\) (gatilho \(Z_t\): dupla reversão em 3 passos).
28. **Decisão:** pleccativo se \(\Omega_1\geq\tau_R\) **ou** \(\Omega_2\geq\tau_R\); sinal por \(\Gamma_d\) (janela \(\Sigma_d=5\), equilíbrio \(\Upsilon=0{,}12\) → \(|\!\rightleftharpoons\)); fora: \(|\Delta|>M_e=0{,}015\) → fluxo com sinal, senão \(\bullet\). Eixo \(E_c=0{,}5\).
29. **Resultados:** vetor \((\cos,\sin)\) separa \((-)\) de \((|\))\): acurácia 1,000 (ruído 0,05; critério ≥0,90). Fase oscilante do sinal: 73–84% pleccativo vs 33–57% estável (2 sementes novas). **Fracassos publicados:** V0 não supera o gaussiano consistentemente; uniforme dispara ~64%; controle suave de mesma variância sem reversões dispara 35,1% ⟹ o disparo mede **oscilação**. As duas resoluções do F1 (`EQUILIBRIO_GLOBAL` × `INCLINACAO_BLOCO`): mesma taxa média 57,22%, concordância 89,4%.

## I. Nota — equação emprestada

30. **Fator de Desvio — origem e leitura.** Ao desenvolver esta teoria, notei que uma equação do meu projeto de cosmologia se adapta aqui como instrumento de leitura, nos testes realizados. Trouxe-a para cá apenas para testá-la neste contexto; ela não é parte do núcleo pleccativo. Definição operacional aqui: \(\varepsilon = 1 - L\), com \(L\) = carga linear observada. Como funciona: \(L\) é a carga linear observada; \(\varepsilon = 1 - L\) é o desvio dessa leitura — \(\varepsilon = 0\) quando L = 1, positivo quando L < 1 e negativo quando L > 1. O valor 1 é a referência nesta leitura. É só essa informação de desvio que ela traz para cá, como instrumento de leitura. Ela não pertence ao núcleo pleccativo.

## J. Instrumento separado (não é equação da teoria)

31. **Detector de bloco:** \(S(t) = \left|\mathrm{mean}\bigl(x_{t+1:t+h}\bigr) - \mathrm{mean}\bigl(x_{t-h+1:t}\bigr)\right|\), \(h=10\). Curva salto×ruído (400 séries): salto 0,30/σ=0,04 → 20/20; salto 0,05/σ=0,25 → 3/20. Detecta salto de nível onde F1/F2 não concentram (gatilhos 52,4% na janela vs 68,7% fora) **[verificado nas séries simuladas; ferramenta de leitura, não entra no núcleo]**.

## K. Problemas abertos (enunciados precisos, sem prova)

- **O2:** condição necessária e suficiente de solubilidade via \(\oslash_{\mathrm{fib}}\) (o §F cobre posto \(n-1\), \(\alpha\neq0\)).
- **O3:** mapa formal completo plano↔120° compatível com a Proposição 3 (os defeitos do §E estão quantificados; a ponte completa, não).
- **Fibra posto ≤ n−2:** que hipótese fixa a ordem do termo líder?
- **Somas infinitas sob colisão:** convergência do limite pleccativo.
- **Extensão de Φ_Y a \(\mathbb{Q}[t]/(t^{3})\):** a tentativa coeficiente a coeficiente já falha no grau 0 — existe forma canônica?

---
*Verificado finitamente em aritmética racional exata (`Fraction`) ≠ prova geral, salvo onde a derivação está escrita acima. Nenhum tempo de execução é afirmado como prova.*
