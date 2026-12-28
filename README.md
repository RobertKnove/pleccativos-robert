# Teoria dos Números Pleccativos segundo Robert

**Robert C. Miranda · versão pública v14 revisada · 28/12/2026**

> O terceiro sinal `|` foi apresentado publicamente por Snowval (@kittenfacerb) no X, em 30/11/2026. Este repositório contém a formalização matemática desenvolvida pelo autor a partir dessa ideia pública, com crédito integral à origem.

## O que este repositório contém

Esta é uma teoria algébrica para registrar não apenas o valor presente de um estado, mas também a transição associada a ele. Em vez de representar apenas um número nominal `x`, representamos também a tensão retida `y|`, preservando informação sobre direção, magnitude e trajetória.

## Os documentos

1. **Formalismo literário** (`01-formalismo-litterario.md`) — definições, proposições e demonstrações escritas em linguagem matemática, sem depender de código.
2. **Equações e cálculos descobertos** (`02-equacoes-descobertas.md`) — as principais fórmulas e resultados, identificados como provados, verificados ou abertos.
3. **Manifesto em português** (`03-manifesto.md`) — apresentação pública, escopo, fontes, limites conhecidos e problemas abertos.
4. **Manifesto curto em inglês** (`04-manifesto-EN.md`) — versão resumida para leitura internacional.

## Resultados já verificados

- O Anel Polarizado ℙ = ℚ[|]/(|²), com distinção entre repouso `0•` e tensão `y|`.
- O Monoide de Colisão ⊕, que desvia o cancelamento frontal para o eixo da tensão em vez de simplesmente apagá-lo.
- A caracterização dos casos em que a dissipação é zero.
- A otimalidade da regra `+Δ` dentro da classe especificada no formalismo.
- Fórmulas exatas para defeitos da leitura geométrica de 120°, incluindo uma recursão para produtos com vários fatores.

## Limites publicados

Os limites fazem parte da teoria e estão declarados abertamente:

- a leitura de 120° com três ou mais fatores exige a fórmula recursiva;
- a hipótese `α ≠ 0` é necessária na leitura da fibra e não vale em todos os casos;
- o classificador de dois modos dispara em ruído uniforme e mede principalmente oscilação;
- a convergência de somas infinitas sob colisão permanece uma conjectura.

## Problemas abertos

- O2 — critério geral de ocorrência da fibra quando o determinante é puramente tensional;
- O3 — condições sob as quais o defeito total da leitura de 120° se anula;
- fibras de posto até `n−2`;
- comportamento limite de somas infinitas sob colisão.

## Código

A pasta `codigo/` contém baterias em aritmética exata usando `Fraction`, com resultados e sementes declarados. O código serve como conferência dos cálculos; a matemática está definida no formalismo literário. Os scripts completos das baterias v13 não estão incluídos: seus resumos e gráficos, sozinhos, não permitem reproduzir integralmente essas baterias.

Execute, por exemplo:

```bash
python3 codigo/validacao_final.py
```

## Escopo e proteção

Este repositório contém somente a camada pública da Teoria dos Números Pleccativos segundo Robert. Materiais de outros projetos do autor não estão incluídos nesta publicação.

Uso pretendido: estudo, verificação e desenvolvimento pacífico, com atribuição à origem pública do sinal `|` e à formalização de Robert C. Miranda.

## Citação sugerida

Robert C. Miranda, *Teoria dos Números Pleccativos segundo Robert*, versão pública v14 revisada, 2026. Repositório: `github.com/RobertKnove/pleccativos-robert`


## Gráficos

A pasta `figuras/` traz quatro gráficos (otimalidade, classificador, somas e decomposição por modo). Cada um está explicado em `figuras/LEIA-ME-graficos.md`: o que mostra, de qual resumo veio e como ler — incluindo os limites.