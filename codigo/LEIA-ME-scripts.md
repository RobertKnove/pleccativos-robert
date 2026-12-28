# Explicação dos scripts — parâmetros, sementes e defesa contra overfitting

As sementes e os parâmetros usados nos scripts estão registrados no código e no notebook.
Controles negativos e resultados desfavoráveis também são apresentados. Isso facilita a
avaliação de possíveis ajustes excessivos, mas não elimina, por si só, o risco de overfitting.
A ordem histórica de escolha de todos os parâmetros não foi comprovada neste pacote.

## bateria_O1_colisao.py
- **O que testa:** caracterização de D=0 (Eq. 8): D=0 sse (y₁,y₂≥0) ou (Δ=0 e y₁,y₂≤0).
- **Parâmetros:** grade exata −5..5 (14.641 pares, sem sorteio) + 20.000 pares racionais
  com numerador −20..20 e denominador 1..6.
- **Semente:** 20261231 (busca) e 7 (triplas de associatividade, 3.000 casos).
- **Hipótese:** H2 está declarada no cabeçalho; isso, por si só, não comprova pré-registro independente.
- **Saída:** resumo em resultados/bateria_O1_resumo.json.

## bateria_areas_v11.py
- **O que testa:** núcleo O1 (grade −3..3), otimalidade (c ∈ {0, 1/4…}, meme),
  multivariado k=2,3,4 (4.000 pares/cada) e Taylor t³/t⁴ em ℚ[t]/(t³),(t⁴).
- **Parâmetros:** grades declaradas; sorteio multivariado com numerador −6..6, denominador 1..3.
- **Semente:** 20261250 (multivariado). Sem semente nas partes determinísticas.
- **Escopo:** verificação em instâncias finitas; prova geral está no formalismo.

## validacao_final.py
- **O que testa:** O1 com 100.000 pares (incl. escalas até 10¹² a cada 113 casos),
  otimalidade (20.000 pares por c) e multivariado k=1..5 (20.000/cada).
- **Semente:** 20261270 (nova, independente das anteriores — proposital: sementes novas
  evitam “escolher a sorte que passa”).
- **Parâmetros:** numeradores/denominadores declarados no código; nenhum limiar envolvido
  (tudo é igualdade exata em Fraction).

## Notebook (notebook/pleccativos-robert-notebook.ipynb)
- 20 equações numeradas, cada uma com a sua bateria curta e semente declarada na célula.
- F1/F2: 40 séries/tipo, N=200, semente 20261274; constantes oficiais listadas na Parte 2.
- Aba de limitações: lista o que quebrou/falhou e o porquê — inclusive o disparo em ruído.

**Em resumo:** sementes e parâmetros publicados e controles negativos junto dos positivos.
Reproduzir com a mesma implementação, ambiente e semente permite comparar as saídas;
uma reimplementação independente pode usar outro gerador aleatório e produzir amostras
diferentes, mesmo com a mesma semente. Os scripts completos das baterias v13 não
acompanham esta cópia; seus resumos não bastam para reproduzir todos os resultados.
