# Nota pública — Bateria de quebra-teste (v13)
**Teoria dos Números Pleccativos segundo Robert · 28/12/2026 · sementes declaradas**
*Script: bateria_quebra_v13.py · resumo: quebra_v13_resumo.json · figuras: quebra_otimalidade.png, quebra_classificador.png*
*Tempos de parede são relatório de execução, não prova; os vereditos algébricos são em Fraction exato. [verificado]*

## Vereditos, um a um
| Frente | Casos | Resultado | Veredito |
|---|---|---|---|
| F1-O1 Monte Carlo | 200.000 pares (1.635 em escala até 10^12) | **0 discordâncias**, 0 D<0 | **sobreviveu** |
| F1 associatividade | 30.000 triplas | **0 falhas** | **sobreviveu** |
| F1 otimalidade | c ∈ {0,¼,½,¾,1,5/4,3/2,2} × 20.000 | c≤1: 0 D<0; **c>1: 2.625–3.215 D<0**; meme íntegro só em c=1 | **sobreviveu** (c=1 único com D≥0 + meme) |
| F2 grade adversarial | 1.296 (6^4) | **0 discordâncias** | **sobreviveu** |
| F2 degenerados | 0•, y|, opostos, ±10^12, 1/10^9 | todos conforme a caracterização (incl. D=1/250.000.000 no caso astronômico oposto) | **sobreviveu** |
| F2 Φ_Y 2-fatores | 2.401 | **0 falhas** da fórmula (com extra −2x1x2 no quadrante --) | **sobreviveu** |
| F2 Φ_Y 3-fatores | 3.000 | igualdade direta só 152/3.000 → defeito **composto**, iterar a fórmula de 2 não fecha | **limitado** — publicado |
| F4 classificador | 8 tipos × 3 σ × 100 séries (N=200) | oscilante/regime dispara mais (51–63%); **uniforme dispara ~63% sempre**; passeio dispara menos (12–26%); gaussiano cresce com σ (25%→59%) | **limitado** — mede oscilação, publicado |
| F5 fibra nova | 9 famílias sorteadas (3×3,4×4,5×5) | 8/9 ordem t¹; **1/9 ordem t²** com α=0 apesar de posto n−1 (trial 3×3 nº0: coefs [0,0,1,−10]) | **limitado** — α pode anular-se; Teorema 5.1 exige α≠0, como declarado |
| F6 somas infinitas sob colisão | somas parciais até 2.000 termos | tensão acumula logaritmicamente (2.000 termos: 11,92 com tensão harmônica; 4,44 alternante) | **empírico** — conjectura de divergência quando Σ\|tensões\| diverge; sem prova |

## Leitura honesta
- **O núcleo algébrico não quebrou** sob Monte Carlo massivo, grade adversarial completa, degenerados e escalas astronômicas — em aritmética exata, sem float nos vereditos.
- **Três limites reais saíram da tentativa de quebra** e ficam publicados: (1) Φ_Y com 3+ fatores não herda a fórmula de 2 fatores (a ponte O3 é mais funda); (2) o classificador dispara em ruído uniforme — ele lê oscilação, não "posição central"; (3) na fibra, α=0 pode ocorrer mesmo com posto n−1 — a hipótese α≠0 do Teorema 5.1 é necessária, não decorativa.
- As sementes e os contraexemplos foram registrados. A proposta e o script completo desta bateria não acompanham esta cópia, portanto os resultados desta nota não são reproduzíveis integralmente a partir dela.

## Pendentes desta bateria (declarados, não escondidos)
- F3 reprodutibilidade independente com rotina reescrita do zero não foi rodada nesta passa (o script foi escrito novo para esta bateria, mas pelo mesmo autor — a nomeação "segundo revisor" fica para quando houver um revisor de verdade, ou uma seed escolhida pelo Robert).
- Curva de tempo × N do classificador não medida sistematicamente (o tempo total da bateria consta no resumo JSON como relatório).
