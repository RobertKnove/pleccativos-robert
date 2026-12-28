# Explicação dos gráficos

Cada gráfico abaixo mostra **o quê**, **de onde veio** (qual JSON/script) e **como ler**.
Todos foram regenerados em 28/12/2026 a partir dos resumos em `resultados/`, com a
grafia **Pleccativo** (dois Cs) nos títulos e rótulos.

## 1. quebra_otimalidade.png
- **O que mostra:** quantos casos violam D≥0 para cada regra de desvio c·Δ
  (20.000 pares sorteados por c; dados de `quebra_v13_resumo.json`, campo F1_otimalidade).
- **Como ler:** barras em c ≤ 1 ficam em zero; a partir de c = 5/4 surgem milhares de
  violações (D<0 = colisão “criando peso”). Só c = 1 tem ao mesmo tempo D≥0, associatividade
  e o rastro integral 1+ ⊕ 1− = 1| — é a Eq. 10 do notebook.
- **Limite:** é conferência em casos finitos; a prova da otimalidade está no formalismo (§4).

## 2. quebra_classificador.png
- **O que mostra:** % de pontos classificados como pleccativos (F1 ou F2) por tipo de série,
  média sobre os σ testados (dados de `quebra_v13_resumo.json`, campo F4_taxas).
- **Como ler:** o ruído **uniforme** dispara ~63% mesmo sem nenhum sinal — esse é o fracasso
  publicado. Séries oscilantes/regime disparam mais; passeio aleatório, menos.
- **Conclusão honesta:** o disparo mede principalmente **oscilação**, não “posição central”.
  Nenhum limiar foi ajustado para melhorar esse gráfico (anti-overfitting).

## 3. fortalecer_somas.png
- **O que mostra:** tensão acumulada sob colisão repetida até N = 5.000 termos, contra N
  (dados de `fortalecer_v13_resumo.json`, campo somas_fit). Três cenários: fluxo alternante
  com tensão harmônica (s≈1,50), fluxo alternante com tensão alternante (s≈0,50) e tensão nula.
- **Como ler:** as duas primeiras curvas crescem como s·ln N — a colisão desvia Δ para a
  tensão a cada encontro e ela acumula; com tensão zero, ela fica zero.
- **Limite:** isto é comportamento **empírico** em truncamentos finitos. A divergência do
  limite de somas infinitas sob colisão segue **conjectura aberta** (Eq. 18 / L5).

## 4. fortalecer_classificador.png
- **O que mostra:** decomposição dos disparos do classificador por modo — só F1 (Estrutural),
  só F2 (Turbulento) e ambos — para uniforme, gaussiano σ=0,15 e mudança de regime σ=0,15
  (dados de `fortalecer_v13_resumo.json`, campo classif_diag; mesma semente da bateria de quebra).
- **Como ler:** no ruído uniforme os **dois modos disparam juntos** (só F1 ≈23%, só F2 ≈25%,
  ambos ≈15%): a média móvel de janela 5 ainda oscila, então F1 enxerga “virada” até no ruído.
- **Conclusão honesta:** não é defeito de um modo só; é a assinatura de que o classificador
  responde à oscilação nos cenários testados. Os limiares dependem da escala.
