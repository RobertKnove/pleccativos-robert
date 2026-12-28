# O que quebrou, o que foi reforçado, o que segue aberto
**Teoria dos Números Pleccativos segundo Robert · 28/12/2026 · rodada de fortalecimento (seguimento da bateria de quebra v13)**
*Scripts e resumos: fortalecer_v13.py / fortalecer_v13_resumo.json (seed 20261260–62). Veredito algébrico em Fraction exato; ajustes empíricos declarados como empíricos.*

## 1. Φ_Y com 3+ fatores — QUEBROU, e agora tem fórmula
Na bateria de quebra, a igualdade direta valeu só em 152/3.000. A derivação correta é **re cursiva**:
- Seja \(D_2(z_1,z_2)=\Phi_Y(z_1\otimes z_2)-\Phi_Y(z_1)\Phi_Y(z_2)=b_1b_2(1+\omega)+\eta_2\omega\), com \(\eta_2=-2x_1x_2\) só no quadrante \(x_1,x_2<0\).
- Para \(k\) fatores, com \(P_{k-1}\) o produto parcial em \(\mathbb{P}\) e \(B_{k-1}=y(P_{k-1})+\varepsilon(x(P_{k-1}))\):
\[
D_k \;=\; \bigl(B_{k-1}b_k(1+\omega)+\eta_k\omega\bigr) \;+\; D_{k-1}\cdot\Phi_Y(z_k),
\]
onde \(\eta_k=-2x(P_{k-1})x_k\) se ambos negativos, senão 0. **Não** é a fórmula de 2 fatores repetida: o defeito anterior é multiplicado por \(\Phi_Y(z_k)\), gerando os termos cruzados que faltavam.
- **Conferência:** 20.000 produtos de 3–5 fatores, **0 falhas** da recursão; defeito total nulo em 754/20.000 (caracterização completa do zero em \(k\) fatores: **[aberto O3]**).
- Estatuto: **[provado por derivação algébrica; verificado em 20.000 casos exatos]** — a ponta que quebrou virou teorema com o escopo certo.

## 2. Fibra — α=0 quantificado, hipótese agora é regra explícita
Varredura de 300 famílias sorteadas com posto exatamente \(n-1\) (3×3 e 4×4):
- ordem \(t^1\): **264/300 (88%)**; ordem \(t^2\): **35/300 (11,7%)**; ordem \(t^3\): **1/300**.
- Conclusão: \(\alpha=0\) **ocorre mesmo com posto \(n-1\)** — não é patologia rara nem erro da bateria. O Teorema 5.1 passa a exigir, explicitamente, a **hipótese \(\alpha\neq0\)** verificada caso a caso; quando \(\alpha=0\), a ordem sobe e a fibra precisa de hipótese extra (posição \(t^2\)/\(t^3\) já catalogada).
- Estatuto: **[verificado na varredura; enunciado como condição necessária declarada]**.

## 3. Classificador — diagnóstico por modo (qual motor dispara no ruído)
Decomposição dos disparos (seed 20261260, mesma da bateria de quebra — comparável):
| Série | % pleccativo | só F1 (Estrutural) | só F2 (Turbulento) | ambos |
|---|---|---|---|---|
| uniforme | 62,8% | 23,0% | 24,5% | 15,3% |
| gaussiano (σ=0,15) | 47,8% | 7,5% | 34,8% | 5,5% |
| mudança de regime (σ=0,15) | 56,9% | 18,8% | 26,5% | 11,7% |
Leitura: no ruído uniforme, **os dois modos disparam juntos** — o F1 lê virada até em ruído porque a média móvel de janela 5 ainda oscila. Não é defeito de um modo só; é a assinatura de que o classificador mede **oscilação em qualquer escala**. Correção de leitura (a única honesta): o estado pleccativo declara "regime variável/borda/transição" — em ruído puro, a declaração é sobre o ruído. **Nenhuma alteração de limiar foi feita para "passar" no teste** — isso seria forçar dado, proibido pelo nosso padrão. O limite fica publicado.
Estatuto: **[verificado nas séries simuladas]**.

## 4. Somas infinitas sob colisão — comportamento quantificado (empírico)
Tensão acumulada sob colisão repetida até \(N=5.000\), ajuste \(\text{tensão}\sim s\ln N + c\):
- fluxo alternante + tensão harmônica: \(s\approx1{,}50\) (tensão 13,3 em \(N=5.000\)) — **diverge** com \(\ln N\);
- fluxo alternante + tensão alternante: \(s\approx0{,}50\) (tensão 4,9 em \(N=5.000\)) — diverge mais devagar, porque o cancelamento do fluxo desvia Δ para a tensão;
- tensão nula: tensão permanece 0 (fluxo harmônico diverge por conta própria, fora de ℙ).
**Conjectura declarada (não prova):** sob colisão, a tensão diverge sse \(\sum_k |y_k|\) diverge ou o cancelamento de fluxo acumula Δ sem teto. Fica como **[aberto]**, com o ajuste empírico como evidência — não como demonstração.

## Síntese de uma linha por ponto
| Ponto que quebrou/limitou | Estado depois desta rodada |
|---|---|
| Φ_Y 3+ fatores | **reforçado** — fórmula recursiva provada e conferida em 20.000 casos; zero do defeito segue O3 |
| Fibra α=0 | **esclarecido** — \(\alpha\neq0\) vira hipótese explícita e mensurada (88% vs 12%) |
| Classificador sob ruído | **diagnosticado** — ambos os modos; limite publicado, sem ajuste de limiar |
| Somas infinitas sob colisão | **quantificado empiricamente** — crescimento \(\sim s\ln N\); prova segue aberta |

*Nenhuma bateria foi "aprovada" à força: onde não houve correção matemática honesta, o limite foi nomeado e mantido no texto.*
