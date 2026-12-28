# Teoria dos Números Pleccativos segundo Robert — Manifesto formal
## Robert C. Miranda · versão de trabalho v1 (28/dez/2026)

**Escopo e proteção.** Este manifesto trata **somente** da Teoria dos Números Pleccativos segundo Robert. Este texto não trata de materiais de outros projetos do autor — com uma nota curta (§6b): uma equação do meu projeto de cosmologia foi trazida para cá apenas como instrumento de leitura, para ser testada neste contexto. Toda afirmação vem com prova, derivação/código reproduzível ou selo explícito de problema aberto. Origem pública do terceiro sinal: **Snowval (@kittenfacerb) no X, 30/nov/2026** — crédito integral neste texto e nos posts.

> Como ler: **[provado]** = demonstração/derivação completa em ℙ; **[verificado]** = conferido em aritmética exata (`Fraction`) nos casos indicados; **[aberto O1/O2/O3]** = enunciado preciso sem prova geral; **[analogia]** = origem intuitiva, não é afirmação matemática.

---

## 1. A pergunta de origem [analogia → formalização]

As pessoas veem números mudando; aqui se observa a **transição entre eles**.

- De 1 para 2 só muda o número exibido — a transição some do registro.
- **“5 quase 6”**: não é 5 nem 6; é o 5 já tendendo ao 6.
- Ver um **10** não diz se ele está virando 9 ou 11; ver um **20** não diz se subiu ou caiu. O celular só denuncia a direção pelo contexto (carregando ↓/↑ tende a subir; fora do carregador tende a cair) — o número, sozinho, não a contém.
- No paquímetro a transição é visível; na vida real, em geral, não.
- Um censo de 1 a 5 que registra “5” não distingue quem já tendia a 5 (caminho completo) de quem saltou rápido e só foi visto na conclusão.

**Formalização da pergunta:** guardar, junto do valor nominal `x`, a transição retida `y|`, com sinal, magnitude e direção — para que dois registros com o mesmo `x` possam ser estados diferentes. Um número isolado não contém o futuro: direção e teto vêm da trajetória, do contexto formalizado ou de modelo testável. O ganho é **não apagar** essa informação depois de obtida.

## 2. Definições

Seja ℚ o corpo dos racionais. O **Anel Polarizado** é

  ℙ = ℚ[|] / (|²),

isto é, o conjunto dos pares `z = x + y|`, com `x, y ∈ ℚ`, soma componente a componente e produto

  (x + y|)(u + v|) = xu + (xv + yu)|         (pois |² = 0•).

- `x|`/`x` — **fluxo** (parte livre): onde o estado está.
- `y|` — **tensão**: a transição retida (como chegou / para onde tende).
- `0•` — **zero estacionário/repouso**: o elemento neutro `(0,0)`.
- `y|` com `y ≠ 0` é **não-zero**: tensão pura, distinta do repouso. **[provado — definição]**

**Observação estrutural (transparência).** Como estrutura algébrica, ℙ é isomorfo ao anel dos números duais sobre ℚ. Declarar isso. O que esta formalização adiciona é a leitura e as operações abaixo (dois zeros com papéis distintos, Φ_Y, colisão ⊕, leitura singular ⊘_fib e classificador operacional) — não a invenção de uma estrutura nova do zero.

## 3. Proposições fechadas

**P1 (anel) [provado].** ℙ com as operações acima é um anel comutativo; `0•` é o zero; `|² = 0•`; soma e produto são associativos e comutativos (herdam de ℚ componente a componente).

**P2 (soma simultânea) [provado].** A soma de uma quantidade finita de parcelas em ℙ independe da ordem e dos parênteses.
*Derivação:* `(x₁+y₁|)+(x₂+y₂|) = (x₁+x₂)+(y₁+y₂)|`; iterando, a soma total é `(Σxᵢ)+(Σyᵢ)|`, e a soma em ℚ já é associativa/comutativa. ∎
*Exemplo (resolve o contraexemplo do meme):* `(|3 + (−1)) + 5 = 4+3|` e `|3 + ((−1) + 5) = 4+3|`. No meme (soma “pull”), os dois agrupamentos dão 7 e 1. Aqui a tensão `3|` é **retida**, não puxada nem colapsada. **[verificado em `Fraction`]**
*Limite declarado:* somas finitas. Não se afirma nada sobre somas infinitas.

**P3 (produto / leitura) [provado].** Fluxo×fluxo = fluxo; fluxo×tensão = tensão; tensão×tensão = `0•`.
*Contraste declarado:* na biblioteca pública `pleccative` (Dave Pearson, GitHub/PyPI), `|×| = −` por rotação de 120°. É uma escolha diferente — lá, multiplicação por rotação de fase; aqui, produto nilpotente no anel. As duas geometrias não se misturam (ver §5).

**P4 (inverso e singular) [provado].** `x + y|` é invertível em ℙ **se e somente se** `x ≠ 0`; nesse caso o inverso é `1/x − (y/x²)|`.
*Derivação:* `(x+y|)(1/x − (y/x²)|) = 1 + (x·(−y/x²) + y·(1/x))| = 1 + 0| = 1`. Se `x = 0, y ≠ 0`: `(y|)(u+v|) = uy|`, cuja parte livre é zero e portanto não é `1` para todo `u+v|`, logo não há inverso. ∎ **[verificado: `(2+3|)(½ − ¾|) = 1`]**
*Consequência:* um determinante puramente tensional (ex.: `11|`) **não tem inverso** no anel. O que o pacote verificou foi solução regularizada de um sistema concreto (§4) — não inverso geral.

**P5 (cálculo exato) [provado, sob hipótese].** Se `f` é derivável em `x`, então `f(x + y|) = f(x) + y·f'(x)|`.
*Derivação:* série de Taylor truncada; `|² = 0•` anula os termos de ordem ≥ 2. ∎ É isto que dá leitura de derivada à componente de tensão. No pacote v10 há ainda a identidade trigonométrica pleccativa `sin² + cos² = 1+` verificada com 40+ casas — ela pertence ao nível de leitura (§5), não decorre só de P5.

## 4. Colisão ⊕ e leitura singular ⊘_fib — casos verificados, geral aberto

**Colisão.** Define-se o peso `E(z) = |x| + 2|y|` (tensão pesa 2: presente + transição ainda não descarregada — **[analogia]** para o fator 2) e a razão `Ψ(z) = |y|/|x|`.
- **Conservação em P₊ [verificado]:** `(2+1|) ⊕ (3+2|) = 5+3|`; `E: 4+7 = 11 → 11`.
- **Dissipação [verificado]:** `1| ⊕ (−1|) = 0•`; `E: 2+2 = 4 → 0`, dissipação `D = 4`.
- **Caracterização de D=0 em geral [provado].** `D=0 ⟺ |y₁|+|y₂|+Δ = |y₁+y₂+Δ|`, e isso vale ⟺ (i) `y₁,y₂ ≥ 0`, ou (ii) `Δ=0` e `y₁,y₂ ≤ 0`. *Prova:* a igualdade é a igualdade na desigualdade triangular aplicada a `y₁, y₂, Δ` (com `Δ≥0`). Se `y₁,y₂≥0`, os dois lados são iguais termo a termo. Se `y₁,y₂≤0` e `Δ=0`, `|y₁+y₂|=|y₁|+|y₂|`. Nos demais casos um lado quebra estritamente: sinais opostos dão `|y₁+y₂|<|y₁|+|y₂|`; `y₁,y₂≤0` com `Δ>0` (não ambos nulos) dá `|y₁+y₂+Δ| < |y₁|+|y₂|+Δ` nos dois subcasos `y₁+y₂+Δ≤0` e `>0`. ∎ **Corolário:** conservação **não** é privilégio de ℙ₊ — há conservação fora dele (ex.: `(1−1|)⊕(2−2|)=(3−3|)`, `E:9→9`); ℙ₊ é o domínio onde ela vale *incondicionalmente*.
- **Verificação experimental (bateria O1, 28/dez, seed 20261231, autorizada):** grade exata −5..5 (14.641 pares) + busca racional (20.000 pares): **0 contraexemplos** à caracterização acima, **0** casos `D<0`; comutatividade/associatividade conferidas em 3.000 casos triplos. Script `bateria_O1_colisao.py`, gráfico e resumo no Laboratório. **[verificado]** (a matemática acima é a prova; os números são a conferência)
- **Não-distributividade** de ⊕ sobre ⊗ nos casos verificados.
- **Otimalidade da regra `+Δ` [provado dentro da classe declarada].** Entre as regras de desvio `c·Δ` (c=0 é a soma de anel), c=1 é a **única** que satisfaz simultaneamente: (i) `D ≥ 0` em todos os casos, (ii) associatividade de ⊕, e (iii) o caso `1+ ⊕ 1− = 1|` (o cancelamento frontal deixa rastro integral no eixo `|`). Fora da classe: `c>1` cria energia (`D<0` em grade −5..5: 1.824 casos p/ c=3/2; 2.042 p/ c=2) e `c<1` apaga ou parte o rastro — e nenhuma regra `c·Δ` global domina c=1 com `D≥0` preservado (grade exata, `bateria` 28/dez). Regras por quadrante com `c` variável por caso melhoram `D` pontualmente (6.050/14.641 casos), mas quebram a simplicidade associativa que o desenho original escolheu. **O1 fica fechado nestes termos; o residual é decisão de desenho declarada, não lacuna.**

**Singulares.** Para sistemas com determinante puramente tensional, o pacote verificou **casos** via leitura de fibra `⊘_fib` (analogia do “empurrão infinitesimal” `M(t) = A + tB`, **[analogia]**): casos 2×2 com os dois gauges distinguidos (Moore–Penrose `u₁^MP` vs. perturbação `u₁^pert`; correção registrada: norma² `9/121` vs. `9/242`, `s_MP = 3/22`) e caso 3×3 posto 2, com resíduo `t⁻¹` caracterizado. **[verificado nos casos]** **Famílias novas (28/dez, `bateria_O2_fibra_familias.py`, exato em `Fraction`, sem seed):** 3×3 posto 2 e 4×4 posto 3, montadas do zero com nulidades conhecidas — `det(A+tB)=αt+O(t²)` com α igual ao coeficiente interpolado exato (α=2 e α=−12), regime bloqueado com resíduo `[(wᵀf₀)/α]v` conferido no limite `t·u(t)` (erro 0,015 em t=1/101, →0), regime compatível com `u0` único conferido `Au0=f0` nos dois tamanhos. O Teorema 5.1 sobrevive fora do caso 2×2 canônico. **Família 5×5 posto 4 (28/dez, rodada noturna):** `det(A+tB)=αt+O(t²)` com α=8 conferido por interpolação exata de grau 5. **[verificado]** **Fronteira detectada:** com posto ≤ n−2 a ordem do termo líder **não** é fixada pelo posto sozinho — duas famílias 4×4 posto 2 construídas com nulidades conhecidas deram `det = t²` numa e `det = t³` noutra (interpolação exata). Logo qualquer teoria de "fibra dupla" precisa de hipótese extra além do posto. **[aberto O2]** — condição necessária e suficiente geral de solubilidade via fibra segue não provada; e a extensão a posto ≤ n−2 está demonstradamente fora do alcance do Teorema 5.1 atual.

## 5. As duas geometrias (não misturar)

- **Nível algébrico (2D):** o par `(x, y)` no plano. É onde P1–P5 vivem.
- **Nível de leitura (120°):** `+`, `−`, `|` como três fases separadas por 120° (o “Y” de Φ_Y; vizinho sério: inteiros de Eisenstein, `ω` raiz cúbica de 1, `1+ω+ω²=0`, 1844). O **defeito aditivo exato `−Δω`** quantifica o afastamento na soma, nesse nível.
- **Defeito multiplicativo [verificado, grade −4..4, 6.561 casos, 0 falhas da fórmula]:** com `ε(x)=min(x,0)` e `bᵢ=yᵢ+ε(xᵢ)`, `Φ_Y(z₁⊗z₂) − Φ_Y(z₁)·Φ_Y(z₂) = b₁b₂(1+ω)` **exceto** quando `x₁,x₂<0`, onde soma o extra `−2x₁x₂·ω` — e nesse quadrante o defeito **nunca** zera (0/1.296). Ex.: `(0+1|)⊗(0+1|)`: defeito `1+ω` (tensão×tensão é `0•` em ℙ, mas `ω²=−1−ω` em ℚ[ω]).
- **Conjugação τ/σ via Φ_Y [verificado, 81 casos cada, 0 falhas]:** `Φ_Y(τ(z)) = flip_b(Φ_Y(z)) + (0, 2ε(x))` — τ vira a troca de sinal da coordenada ω, com defeito `(0,2x)` só no meio-plano `x<0`; o conjugado com defeito é involução. Já `Φ_Y(σ(z)) = (−a, b−a)` em coordenadas `(a,b)` de Φ_Y(z): σ **não** tem conjugado limpo de fase (coerente com σ não preservar 1 em ℙ).
- **[aberto O3 residual]** — os defeitos aditivo, multiplicativo e de conjugação estão quantificados; mapa formal completo entre os dois níveis, sem contradição com P3, segue em aberto. Parcial e declarado, não completo e falso.

## 5b. Glossário de nomes e símbolos (fonte: comparativo pleccativo do Laboratório)

| Nome | Símbolo / equação | Papel |
|---|---|---|
| Anel Polarizado | ℙ = ℚ[\|]/(\|²), z = x+y\| | estrutura base: fluxo x + tensão y\| |
| Zero estacionário | 0• | repouso; neutro aditivo — distinto de y\| |
| Projeção Cônica em Y | Φ_Y : ℙ → ℚ[ω] | bijeção linear por partes `Φ_Y(x+y\|) = x + (y+(x−\|x\|)/2)ω`; não é isometria aditiva global — o defeito é exatamente `−Δ(x₁,x₂)ω`; o produto em ℙ é nilpotente (`\|²=0•`) |
| Monoide de Colisão | ⊕ | substitui a seminorma degenerada dos duais clássicos (Clifford 1873 / Study 1903) |
| Energia de colisão | E(z) = \|x\| + 2\|y\| | peso do estado na colisão |
| Fadiga / razão de tensão | Ψ(z) = \|y\|/\|x\| | quanto do estado é tensão vs. fluxo |
| Cálculo exato | f(x+y\|) = f(x) + y·f'(x)\| | Taylor truncado (\|²=0•) — P5 |
| Identidade de Jacobi-Pleccativa | (forma no pacote v10) | identidade algébrica do cálculo pleccativo |
| Regularização de Fibra | ⊘_fib | tratamento de sistemas singulares det(A)=0 (Regra de Cramer Regularizada) |
| Determinante polarizado | det_P (ex.: 11\| no caso verificado) | determinante em ℙ |
| Fator de pleccatividade | f_plecc = min(\|valor − centro\|/limite_plecc, 1) | segunda leitura de \| em séries: marcador de regime variável/borda/transição |
| Telemetria do classificador | Ω1, Ω2, Γd (+ ∇b, Zt no classificador) | saídas por ponto do classificador oficial (§6) |
| Identidade trigonométrica | sin² + cos² = 1+ | verificada com 40+ casas no pacote (nível de leitura) |
| Defeito do Y | −Δω | afastamento exato entre leitura em três fases e plano algébrico |
| Submonoide Positivo | ℙ₊ = {x+y\| : y ≥ 0} | conforme o Compêndio v9.1; domínio onde o peso E é exatamente conservado (D=0) |
| Grupo das Unidades | ℙˣ = {x+y| : x ≠ 0} | invertíveis — P4 |
| Radical Nilpotente | 𝒩 = {0+y|} | tensões puras; 𝒩² = 0• |
| Conjugado de Alívio | τ(x+y|) = x−y| | troca o sinal da tensão |
| Reflexão Aditiva | σ(x+y|) = −x+y| | troca o sinal do fluxo |
| Defeito de colisão | Δ = (\|x₁\|+\|x₂\|−\|x₁+x₂\|)/2 ≥ 0 | quanto fluxo se cancela na colisão |
| Dissipação geral | D(z₁,z₂) = 2(\|y₁\|+\|y₂\|+Δ−\|y₁+y₂+Δ\|) ≥ 0 | vale em geral — fecha o “fora de P₊” só nos casos |
| Variável Direita | z_dir(u), α ∈ [0,1] | unilateral da observação da árvore: u≥0 → u+; u<0 → (α\|u\|)− −((1−α)\|u\|)\| |
| Feixe singular | M(t) = A+tB; det(A+tB)=αt+O(t²) | perturbar para ler o singular (Teorema 5.1) |
| Gauges canônicos | u₁^MP, u₁^pert | Moore–Penrose vs. perturbação |
| Teorema 2.1 | Unicidade de \|²=0• em ℚ[\|]/(\|²−a−b\|) | classificação em 4 casos sobre ℚ (duais, cindida, corpo real, corpo imaginário) |
| Teorema 5.1 | Regularização de Fibra completa | operador ⊘_fib por casos; regimes compatível/bloqueado; inversa dual regular |

**Menção curta (única ponte pública):** **Fator de Desvio — origem e leitura.** Ao desenvolver esta teoria, notei que uma equação do meu projeto de cosmologia se adapta aqui como instrumento de leitura, nos testes realizados. Trouxe-a para cá apenas para testá-la neste contexto; ela não é parte do núcleo pleccativo. Definição operacional usada adiante: \(L\) = carga linear observada; \(\varepsilon = 1 - L\); \(f_{plecc} = \min(|valor-centro|/limite, 1)\). Nada além disso é afirmado aqui sobre o projeto de origem.



#### Correções de símbolo a partir da revisão (Compêndio v9.1)

- **Φ_Y não é “isometria aditiva”**: é uma bijeção linear por partes `ℙ → ℚ[ω]`. A não-aditividade é medida pela identidade de defeito `Φ_Y(z₁)+Φ_Y(z₂)=Φ_Y(z₁+z₂)−Δ(x₁,x₂)ω`. Chamar Φ_Y de isometria aditiva sem qualificação estava errado e foi corrigido.
- **ℙ₊ = {x + y| : y ≥ 0}** no Compêndio v9.1 (condição na tensão `y`, não na parte livre `x`). A formulação anterior com `x ≥ 0` estava errada.
- **Dois alfas distintos**: `α` da árvore/variável-direita é fator de transmissão em `[0,1]`, observação fora do núcleo obrigatório; `α = tr(adj(A)B) = c·wᵀBv` é o coeficiente matricial do feixe singular. Devem ser desambiguados sempre que aparecerem juntos.
- **Variável-direita (Compêndio §6)**: para `u ≥ 0`, `z_dir(u)=u+`; para `u < 0`, `z_dir(u)=((1−α)|u|+)⊕(|u|−)=(α|u|)− −((1−α)|u|)|`. Portanto uma formulação concorrente “lado u<0 livre/sem reter” não corresponde ao Compêndio. A observação permanece fora do núcleo obrigatório da v9.1.
- **Suíte/tempos**: o retorno do Gemini afirma, em execução local própria, `pleccativo_v9_suite.py` 7 testes e `pleccativo_v9_suite-v2.py` 9 testes aprovados. Tempos de parede dependem da máquina; **não usar 0,118s, 0,125s nem os novos 0,068s/0,094s como prova pública** sem artefacto reproduzível anexado. Sem contradizer o resultado de contagem diretamente por aqui, o manifesto mantém apenas o escopo já verificado no pacote v10.

## 5c. Mapa das áreas — uma álgebra, várias frentes (como a álgebra clássica tem suas variações)

A teoria pleccativa não é uma fórmula só: é um núcleo algébrico com **áreas de trabalho** distintas, cada uma com seu escopo e seu selo. Este mapa é a tabela de conteúdos do que já funciona:

| Área | Objeto | O que funciona hoje | Selo |
|---|---|---|---|
| **Núcleo** | ℙ, ⊕, Δ, D, E, Ψ | caracterização de D=0 provada; otimalidade do +Δ dentro da classe | **[provado — promoção confirmada pelo autor, 28/12/2026]** |
| **Cálculo exato** | f(x+y‖)=f(x)+y·f'(x)‖ (P5) | Taylor dual; estendido a ℚ[t]/(t³) e (t⁴) verificado em Fraction | **[provado] / [verificado]** |
| **Matrizes pleccativas** | det_P, inversa dual | exatas em 3×3 e 4×4 (Jacobi via Vandermonde de grau n) | **[verificado]** |
| **Sistemas singulares** | ⊘_fib, Teorema 5.1 | verificado em 2×2, 3×3, 4×4 e 5×5 posto n−1 | **[verificado nos casos]** |
| **Multivariado** | k tensões paralelas | caracterização de D=0 derivada por eixo; grade exata até k=4 (390.625 pares, 0 falhas) | **[provado — promoção confirmada pelo autor, 28/12/2026]** |
| **Geometria 120°** | Φ_Y → ℚ[ω] | defeitos aditivo, multiplicativo e de conjugação quantificados | **[verificado]** |
| **Classificação de séries** | F1/F2, Ω1/Ω2/Γd | separa fase oscilante de estável; controles refinados publicados | **[verificado, com fracassos declarados]** |
| **Somas** | somas finitas; infinitas | finitas: associativas (P2). Infinitas: limite ⟺ fluxo e tensão convergem | **[provado] / critério [verificado]** |

**Variantes documentadas (não são a regra):** o Δ repartido entre eixos de tensão é associativo e tem `D≥0`, mas **não domina** a regra canônica (Δ no eixo 1) — fica registrado como variante legítima, sem virar definição. **Instrumento separado (não é equação da teoria):** o detector de bloco para salto de nível (acerta salto grande, falha em salto pequeno com ruído alto) — ferramenta de leitura de séries, não parte do núcleo algébrico.

**Aberto, declarado:** critério geral O2 de solubilidade; mapa completo O3 plano↔120°; fibra de posto ≤ n−2; convergência de somas infinitas sob colisão.

## 6. Classificação operacional — o que foi testado (pacote v10)

Classificador de séries em seis estados (`|⤴` P+, `|⤵` P−, `|⇅` P±, `+`, `−`, `•`) com telemetria Ω1/Ω2/Γd. Resultados **tal como saíram**, com semente e critérios declarados no código:

- **Vetor de fase:** `|cos|` e `cos` não separam `(−)` de `(|)` (ambos `cos = −0,5`); o vetor `(cos, sin)` separa — acurácia **1,000** com ruído 0,05 (critério pré-fixado ≥ 0,90). **[verificado]**
- **F1 (mudança de regime):** em dois seeds novos independentes, trechos oscilantes (`F3_MEIO`) foram classificados pleccativos em **73–84%**, bem acima de trechos estáveis (`F1_ALTA`, 33–57%). **[verificado]**
- **Fracassos publicados junto:** o classificador ingênuo V0 **não** supera o controle gaussiano de forma consistente; ruído uniforme dispara a classe pleccativa em ~61–77% (falso-positivo conhecido). **Refino (28/dez, seed 20261232, 40 séries/tipo):** série suave de **mesma variância, sem reversões** dispara só **35,1%** (vs uniforme 64,1%; gaussiano 0,5±0,15 clip 48,4%; oscilante F3 puro 51,1%) — o disparo mede **oscilação**, não só posição no eixo. Script e gráfico `bateria_classificador_controles.py` / `bateria_controles_grafico.png` no Laboratório. Nada disso é escondido — é parte do resultado. **[verificado]**
- **Suíte algébrica (pacote v10):** 7 testes em aritmética exata (`Fraction`/unittest), 0 falhas. Escopo declarado: verifica instâncias finitas e casos exatos — não substitui prova geral nem valida significado físico (nota metodológica do próprio código da suíte). **[verificado nos casos]**

## 6b. Nota — equação emprestada de outro projeto

**Fator de Desvio — origem e leitura.** Ao desenvolver esta teoria, notei que uma equação do meu projeto de cosmologia se adapta aqui como instrumento de leitura, nos testes realizados. Trouxe-a para cá apenas para testá-la neste contexto; ela não é parte do núcleo pleccativo. Definição operacional aqui: \(L\) = carga linear observada, \(\varepsilon = 1 - L\). Como funciona: \(L\) é a carga linear observada; \(\varepsilon = 1 - L\) é o desvio dessa leitura — \(\varepsilon = 0\) quando L = 1, positivo quando L < 1 e negativo quando L > 1. O valor 1 é a referência nesta leitura. É só essa informação de desvio que ela traz para cá, como instrumento de leitura.

**Nota de nomenclatura anti-confusão:** `F1` (Estrutural) e `F2` (Turbulento) da §6 são **modos do classificador de séries** (células 48–50 do notebook de origem) — não confundir com os Teoremas 2.1/5.1 do Compêndio v9.1 nem com a nota de equação emprestada da §6b.

#### F1 e F2 — o que são, exatamente (fonte: código das células 44–50)

Constantes oficiais do classificador (cél. 48–50): eixo `Ec=0,5`; limiar de Robert `τ_R=0,12`; janela de suavização F1 `m=5`; bloco de inversão F1 `Δh=10`; janela de disputa direcional `Σd=5`; tolerância de equilíbrio `Υ=0,12`; margem de estabilidade `Me=0,015`. Saídas por ponto: `Ω1` (intensidade F1), `Ω2` (intensidade F2), `Γd` (razão de predominância), gatilhos `∇b` (F1) e `Zt` (F2). Estados: `|⤴ P+`, `|⤵ P−`, `|⇅ P±`, `+`, `−`, `•`.

- **F1 — Modo Estrutural (gatilho `∇b`, ruptura direcional).** Suaviza a série (média móvel, janela `m=5`), compara a inclinação do bloco atual com a do bloco anterior (blocos de `Δh=10`): `incl_ant · incl_atual < 0` marca **virada de regime** (pico/vale estrutural). Intensidade `Ω1 = min(|incl_ant|, |incl_atual|)` quando ativado; ativa o estado pleccativo se `Ω1 ≥ τ_R=0,12`. Na célula 50 há duas resoluções direcionais para F1: `EQUILIBRIO_GLOBAL` (via `Γd` na janela `Σd`) e `INCLINACAO_BLOCO` (via `S_atu` no bloco `Δh`) — dão fitas diferentes **de propósito**: F1 e F2 existem porque o autor escolheu manter **dois métodos de cálculo** sobre a mesma série, cada um com seu gatilho e sua telemetria, em vez de eleger um único detector. Onde eles discordam, a discordância é informação (estrutura×turbulência), não erro a eliminar.
- **F2 — Modo Turbulento (gatilho `Zt`, oscilação zigue-zague).** Sem suavização: procura **dupla reversão imediata** em 3 passos (`+−+` ou `−+−` nos deltas). Intensidade `Ω2 = min(|Δ1|,|Δ2|,|Δ3|) × peso_05`, onde `peso_05 = 0,15 + 0,85·(prox_05)²` e `prox_05 = clip(1 − 2|x−0,5|, 0, 1)` — ou seja, F2 pesa mais quem está perto do eixo central `Ec=0,5`. Ativa se `Ω2 ≥ τ_R`.
- **Como os dois se combinam (cél. 48):** o estado pleccativo sai quando **qualquer** modo atinge o limiar (`Ω1 ≥ τ_R` ou `Ω2 ≥ τ_R`); o sinal `|⤴/|⤵/|⇅` é decidido pela disputa direcional `Γd` (janela `Σd=5`: equilíbrio → `|⇅`, predomínio de subida → `|⤴`, descida → `|⤵`). Fora de ativação: `+`/`−` pelo sinal do delta unitário (>0,015), senão `•` estacionário.
- **O cruzamento F1×F2 (cél. 47, sinal `mudanca_regime`)** separa “estrutura limpa” (F1 sozinho) de “turbulência pura” (F2 sozinho): σ=0,08 → 40 vs. 1; σ=0,25 → 32 vs. 11 (com 3 em ambas). Estado honesto: sugere separação estrutura×turbulência, com n pequeno e sem teste estatístico registrado na célula.
- **O que os dados das baterias mostraram (não confundir com as fases do sinal):** na Bateria A2 (cél. 48 oficial, seeds novos), quem separou foi a **fase de transição do sinal** (`F3_MEIO` oscilante 73–84% pleccativo ≫ `F1_ALTA` estável) — isso é *onde* na série o pleccativo aparece, não o modo F1. E os fracassos seguem declarados: V0 não supera o gaussiano de forma consistente; controle uniforme dispara ~61–77% (falso-positivo conhecido).


## Limites conhecidos (bateria de quebra v13, 28/dez/2026 — publicados, sem ajuste de limiar)

Tentativa deliberada de quebra (Monte Carlo exato, grade adversarial, escalas até 10^12; `bateria_quebra_v13.py`, seed 20261260). O núcleo algébrico sobreviveu: O1 em 200.000 pares com **0 discordâncias**, associatividade em 30.000 triplas sem falhas. Os limites que saíram ficam registrados aqui, como parte da teoria:

- **Φ_Y com 3+ fatores:** a fórmula de 2 fatores não se repete sozinha (152/3.000 em igualdade direta). A forma correta é recursiva (defeito anterior transportado por Φ_Y(z_k) + incremento novo) — Proposição 7b do formalismo literário. Quando o defeito total zera segue aberto (O3).
- **Fibra:** em 300 famílias sorteadas de posto n−1, 88% deram ordem t^1, **11,7% ordem t^2 e 1 caso t^3** (α=0). A hipótese **α≠0** do Teorema 5.1 é necessária e deve ser verificada caso a caso.
- **Classificador (F1/F2):** ruído uniforme dispara ~63% (os dois modos juntos: só F1 23,0% · só F2 24,5% · ambos 15,3%); gaussiano sobe com σ. O disparo mede **oscilação**, não posição central. Nenhum limiar foi ajustado para "passar" no teste.
- **Somas infinitas sob colisão:** tensão acumulada cresce ~ s·ln N empiricamente (s≈1,50 com tensão harmônica; s≈0,50 com alternante; N até 5.000). Conjectura declarada, sem prova — O4 segue aberto.

## 7. Problemas abertos (agenda pública — nada disto é afirmação)

- **O1 — Colisão fora de P₊ (FECHADO 28/dez nos termos declarados).** A fórmula geral `D(z₁,z₂) = 2(|y₁|+|y₂|+Δ−|y₁+y₂+Δ|) ≥ 0` fecha a contabilidade, e o conjunto `{D=0}` ficou caracterizado e provado (§4): `(y₁,y₂≥0)` ou `(Δ=0 e y₁,y₂≤0)`, confirmado por bateria exata (seed 20261231, 34.641 casos, 0 contraexemplos). **Otimalidade:** provada dentro da classe de regras `c·Δ` sob (D≥0 + associatividade + caso-meme) — ver §4. O que resta é só a observação de que regras por quadrante poderiam melhorar D pontualmente ao custo da associatividade simples.
- **O2 — Fibra geral (escopo verificado ampliado 28/dez).** Condição necessária e suficiente de solubilidade via `⊘_fib` quando o determinante é puramente tensional — segue aberta como critério geral; verificado em 2×2 canônico, 3×3 posto 2, 4×4 posto 3 e 5×5 posto 4; posto ≤ n−2 demonstradamente fora do alcance atual (ordem t² vs t³ não fixada pelo posto).
- **O3 — Ponte 2D ↔ 120° (defeitos quantificados 28/dez).** Defeito aditivo `−Δω`, defeito multiplicativo com fórmula fechada e defeitos de conjugação τ/σ verificados (§5); mapa formal completo, compatível com P3, segue aberto.
- **O4 — Limites.** Somas infinitas e qualquer extensão física/clínica estão **fora** do que este manifesto afirma.

## 8. Fontes e contraste (completo, sem apropriação)

- Origem do terceiro sinal: **Snowval (@kittenfacerb)**, X, 30/nov/2026 (“i made a third type of number”) — >68 mil curtidas na primeira semana; documentado em Know Your Meme e na linha do tempo do pleccative.js.
- Vizinho algébrico sério: **inteiros de Eisenstein** (1844) — grade hexagonal, `1+ω+ω²=0`; modelo seguido pelo pleccative.js (MothePro) e pelo vídeo “pleccative numbers done right” (TheGrayCuber).
- Construções da comunidade consultadas: soma “pull/cancelamento” (`|3+4=1`); magma `A×ℕ` (“Actually Making Sense…”, r/mathmemes); quociente `C₃×ℕ` (“a rigorous construction”, r/mathmemes); modelo de colapso/superposição (r/mathematics); biblioteca Python `pleccative` (Dave Pearson) — rotação 120°, `|×| = −`; livro e trigonometria pleccativos de Karan Vora (LinkedIn). Michael Penn (YouTube, dez/2026) apontou por que “todo par cancela” quebra a álgebra — P2/dois zeros respondem a esse problema conhecido, com crédito.
- Dados e código próprios: pacote `pleccativos-robert-v10.zip` (congelado em 27/dez/2026) — bateria com seed 20261228, A2 com seed 20261229, A3 com seed 20261230, suíte v9 (7/7). Números deste manifesto são reproduzíveis a partir desse pacote.

## 9. Leitura em uma frase

> As pessoas veem números mudando; esta teoria guarda a transição entre eles — `x` diz onde está, `y|` diz como chegou e para onde tende — com provas onde há prova, código onde há teste, e problemas abertos declarados onde ainda não há nenhum dos dois.

— Robert C. Miranda, *Teoria dos Números Pleccativos segundo Robert*.

### Auditoria da resposta completa do Gemini (PDF de 9 páginas, 28/dez)

Fonte externa arquivada no Laboratório como **Gemini - Explicacao completa auditada Pleccativos.pdf**. Ela declara limites de contexto e separa (R) fala do autor, (A) analogia, (P) provado, (V) verificado e (O) aberto. Integração somente dos pontos abaixo, após conferência independente:

- **Confirmado e compatível:** Teorema 2.1 e classificação em 4 casos; Φ_Y como bijeção linear por partes com defeito `−Δω`; Taylor/Jacobi; Teorema 5.1 sob posto `n−1` e `α≠0`; distinção F1/F2 (modos) de F1_ALTA/F2_QUEDA/F3_MEIO (fases); Σd, Me, τ_R e Ec; dois alfas.
- **Correção numérica no exemplo de conservação “item 54” do PDF:** barrado como prova pública na forma colada. Recálculo independente: `(3+1|)⊕(2+4|)=(5+5|)`, `Δ=0`, `E_in=5+10=15`, `E_out=15`, `D=0`. O exemplo v10 `(2+1|)⊕(3+2|)=(5+3|)` permanece o caso canônico citado.
- **Ponto que exige artefato antes de afirmar:** a contagem “suíte v2: 9/9” é relato de execução local do Gemini. Sem o arquivo/código anexado ao pacote público, o manifesto mantém apenas **7/7 do pacote v10 verificado** e não publica tempos de execução.
- **Nota curta sobre a equação emprestada:** a nota da §6b registra apenas que ela veio do projeto de cosmologia do autor, foi testada aqui e se adaptou como instrumento de leitura. Nada além disso é afirmado neste manifesto.
- **z_dir(u): prevalece o Compêndio §6**, não a formulação “lado livre sem reter” da resposta do Gemini. Observação fora do núcleo obrigatório.
- **F1/F2:** a resposta confirma a leitura de dois métodos mantidos de propósito, mas declara scripts/logs/seeds das baterias ausentes da sua sessão; portanto não altera os resultados já verificados aqui (vetor de fase, A2/A3 e fracassos).


---
**Promoção confirmada pelo autor (28/12/2026):** os três itens abaixo foram aprovados pelo autor para [provado] sem asterisco de revisão pendente — (1) caracterização multivariada de D=0 (Teorema 2 do formalismo literário); (2) otimalidade da regra +Δ na classe c·Δ (Corolário 2 do formalismo; §4 deste manifesto); (3) caracterização geral de D=0 / fechamento do O1 nos termos declarados (Teorema 1; §4 e agenda). Nenhum escopo foi ampliado por esta promoção: os enunciados já estavam provados e conferidos; o que mudou é apenas a aprovação formal do autor.
