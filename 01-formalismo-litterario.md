# Teoria dos Números Pleccativos segundo Robert
## Formalismo literário — definições, proposições e demonstrações

**Robert C. Miranda · 28 de dezembro de 2026**

> Nota de leitura. Este documento é a versão **literária** da teoria: apenas definições, proposições e demonstrações em linguagem matemática, sem código de computador. Os programas (pacote v11 e notebooks de exploração) existem unicamente como **instrumento de conferência** de casos finitos, à maneira de uma régua de cálculo — a matemática está aqui, escrita. Onde houver selo, ele significa: **[provado]** — demonstração completa em prosa abaixo; **[verificado]** — conferido caso a caso em aritmética racional exata, sem pretensão de prova geral; **[aberto]** — enunciado preciso sem prova, declarado como tal.
>
> Origem do terceiro sinal: **Snowval (@kittenfacerb)**, na rede X, em 30 de novembro de 2026. A formalização que se segue é do autor, com o crédito devido.

---

## 1. A pergunta de origem

As pessoas veem números mudando; aqui se observa a **transição entre eles**.

Um escalar isolado registra o estado parado, mas apaga o caminho: ver um 20 não diz se o estado subiu ou desceu até ali, ver um 5 não distingue quem já tendia a 5 de quem saltou e só foi visto na conclusão. A pergunta que funda esta teoria é, pois:

> *Como guardar, junto do valor nominal, a transição retida — com sinal, magnitude e direção — de modo que dois registros com o mesmo valor nominal possam ser estados diferentes?*

Um número isolado não contém o futuro: direção e teto pertencem à trajetória, ao contexto formalizado ou a um modelo testável. O ganho formal é **não apagar** essa informação depois de obtida.

## 2. Definições fundamentais

**Definição 1 (Anel Polarizado).** Seja ℚ o corpo dos números racionais. O *Anel Polarizado* é a álgebra

\[
\mathbb{P} \;=\; \mathbb{Q}[|] \,\big/\, (|^{2}),
\]

isto é, o conjunto dos pares ordenados \(z = x + y|\), com \(x,y\in\mathbb{Q}\), munido da soma componente a componente e do produto

\[
(x + y|)(u + v|) \;=\; xu + (xv + yu)|,
\]

pois \(|^{2} = 0\bullet\) por definição do quociente.

**Definição 2 (fluxo, tensão, repouso).** Para \(z = x + y|\):
- \(x\) é o **fluxo** (parte livre): onde o estado está;
- \(y|\) é a **tensão** (transição retida): como chegou e para onde tende o estado;
- \(0\bullet = (0,0)\) é o **zero estacionário**: o repouso, elemento neutro.

Um elemento \(y|\) com \(y \neq 0\) é **não-nulo**: tensão pura, distinta do repouso. Eis a primeira tese da teoria: *zero de fluxo não é zero de estado*.

**Observação estrutural.** Como estrutura algébrica pura, \(\mathbb{P}\) é isomorfo ao anel dos números duais sobre ℚ. Declara-se isto com transparência. O que esta teoria adiciona não é uma álgebra nova do zero, e sim a **leitura** (dois zeros com papéis distintos) e as **operações** construídas sobre ela: a colisão \(\oplus\), a projeção \(\Phi_Y\) e a regularização de fibra \(\oslash_{\mathrm{fib}}\).

## 3. Proposições fundamentais

**Proposição 1 (anel).** \(\mathbb{P}\) com as operações da Definição 1 é um anel comutativo unitário; \(0\bullet\) é o seu zero; \(|^{2} = 0\bullet\); soma e produto são associativos e comutativos.

*Demonstração.* As operações são definidas componente a componente a partir das de ℚ, que é corpo; a associatividade e a comutatividade herdadas de ℚ valem em cada coordenada, e o termo misto \(xv+yu\) é simétrico. A nilpotência \(|^{2}=0\bullet\) é a relação de definição do quociente. ∎

**Proposição 2 (soma simultânea).** A soma de uma quantidade finita de parcelas em \(\mathbb{P}\) independe da ordem e dos parênteses.

*Demonstração.* A soma é componente a componente: somar \(n\) parcelas \((x_i + y_i|)\) resulta \((\sum_i x_i) + (\sum_i y_i)|\), e a soma em ℚ é associativa e comutativa em cada coordenada. ∎

*Exemplo.* \((3| + (-1)) + 5 = 4 + 3|\) e \(3| + ((-1) + 5) = 4 + 3|\). Na soma "puxa-e-cancela" do meme público, os dois agrupamentos dão 7 e 1. Aqui a tensão \(3|\) é **retida**, não puxada nem colapsada — é exatamente essa retenção que torna a soma simultânea bem definida.

**Proposição 3 (leitura do produto).** Fluxo por fluxo é fluxo; fluxo por tensão é tensão; tensão por tensão é \(0\bullet\).

*Demonstração.* É a expansão direta da Definição 1, com \(|^{2}=0\bullet\). ∎

*Contraste declarado.* Na biblioteca pública `pleccative` de Dave Pearson, \(|\times| = -\) por rotação de \(120^{\circ}\). É uma escolha diferente — lá, multiplicação como rotação de fase; aqui, produto nilpotente no anel. As duas geometrias serão tratadas separadamente (§7), sem mistura.

**Proposição 4 (unidades).** O elemento \(x + y|\) é invertível em \(\mathbb{P}\) se, e somente se, \(x \neq 0\); nesse caso seu inverso é \(\dfrac{1}{x} - \dfrac{y}{x^{2}}|\).

*Demonstração.* Se \(x \neq 0\): \((x+y|)(\frac1x - \frac{y}{x^2}|) = 1 + \left(x\cdot\left(-\frac{y}{x^2}\right) + y\cdot\frac1x\right)| = 1 + 0| = 1\bullet\). Reciprocamente, se \(x = 0\) e \(y \neq 0\), então para todo \(u+v|\) tem-se \((y|)(u+v|) = uy|\), cuja parte livre é zero e portanto não pode ser \(1\bullet\); logo \(y|\) não tem inverso. ∎

*Consequência.* Um determinante puramente tensional (por exemplo, \(11|\)) **não tem inverso** no anel. É esta obstrução — não uma dificuldade computacional — que motiva a regularização de fibra do §6.

**Proposição 5 (cálculo exato).** Se \(f\) é derivável em \(x\), então

\[
f(x + y|) \;=\; f(x) + y\,f'(x)|.
\]

*Demonstração.* A série de Taylor de \(f\) em torno de \(x\), truncada no termo de primeira ordem, dá \(f(x+y|) = f(x) + yf'(x)| + \frac{y^2 f''(x)}{2}|^2 + \cdots\); como \(|{}^{2} = 0\bullet\), todos os termos de ordem \(\geq 2\) se anulam. ∎

É isto que confere leitura de derivada à componente de tensão: a tensão carrega, embutida, a taxa de variação local.

## 4. O monoide de colisão

**Definição 3 (defeito, colisão, peso).** Para \(z_i = x_i + y_i|\), define-se:
- o **defeito** \(\Delta(x_1,x_2) = \dfrac{|x_1| + |x_2| - |x_1+x_2|}{2} \geq 0\) — a parcela de fluxo que se cancela no encontro frontal;
- a **colisão** \(\oplus\), monoide comutativo e associativo, por
\[
(x_1 + y_1|) \oplus (x_2 + y_2|) \;=\; (x_1+x_2) + \bigl(y_1 + y_2 + \Delta(x_1,x_2)\bigr)|,
\]
isto é: o fluxo cancela, e **o cancelado é desviado para o eixo da tensão**, somando-se a ela;
- o **peso** (ou energia formal) \(E(z) = |x| + 2|y|\), e a **razão pleccativa** \(\Psi(z) = |y|/|x|\) para \(x\neq 0\).

O fator 2 em \(E\) lê-se assim: a tensão pesa o presente (ainda não descarregada) mais a transição pendente. **[analogia — o fator 2 é escolha de desenho, declarada]**.

**Definição 4 (dissipação).** \(D(z_1,z_2) = E(z_1) + E(z_2) - E(z_1 \oplus z_2)\). Um cálculo direto dá a forma fechada

\[
D(z_1,z_2) \;=\; 2\bigl(|y_1| + |y_2| + \Delta - |y_1 + y_2 + \Delta|\bigr) \;\geq\; 0,
\]

onde \(\Delta = \Delta(x_1,x_2)\). A não-negatividade é a desigualdade triangular aplicada a \(y_1, y_2, \Delta \geq 0\). ∎

**Teorema 1 (caracterização da conservação).** \(D(z_1,z_2) = 0\) se, e somente se, vale uma das duas condições:
(i) \(y_1 \geq 0\) e \(y_2 \geq 0\) — ambos os estados estão no *Submonoide Positivo* \(\mathbb{P}_{+} = \{x + y| : y \geq 0\}\);
(ii) \(\Delta = 0\) e \(y_1 \leq 0\), \(y_2 \leq 0\) — tensões não-positivas e fluxos sem cancelamento frontal.

*Demonstração.* \(D = 0\) equivale à igualdade \(|y_1| + |y_2| + \Delta = |y_1+y_2+\Delta|\), isto é, à igualdade na desigualdade triangular para os três termos \(y_1, y_2, \Delta\) (com \(\Delta \geq 0\)). Se \(y_1, y_2 \geq 0\), os dois lados são iguais termo a termo, e \(D = 0\). Se \(y_1, y_2 \leq 0\) e \(\Delta = 0\), então \(|y_1+y_2| = |y_1|+|y_2|\) e \(D = 0\). Nos demais casos a igualdade quebra estritamente: tensões de sinais opostos dão \(|y_1+y_2| < |y_1|+|y_2|\); e \(y_1,y_2 \leq 0\) com \(\Delta > 0\) dá \(|y_1+y_2+\Delta| < |y_1|+|y_2|+\Delta\) nos dois subcasos \(y_1+y_2+\Delta \leq 0\) e \(y_1+y_2+\Delta > 0\) (no primeiro, \(|y_1+y_2+\Delta| = -(y_1+y_2+\Delta) < -(y_1+y_2) + \Delta\); no segundo, \(y_1+y_2+\Delta < \Delta \leq |y_1|+|y_2|+\Delta\) com ao menos um dos termos estrito). ∎

**Corolário 1.** A conservação **não** é privilégio de \(\mathbb{P}_{+}\): há conservação fora dele. Por exemplo, \((1 - 1|) \oplus (2 - 2|) = (3 - 3|)\), com \(E: 3 + 6 = 9 \to 9\) e \(D = 0\). O submonoide \(\mathbb{P}_{+}\) é o domínio onde a conservação vale *incondicionalmente* — é esse o seu papel na teoria.

**Corolário 2 (otimalidade da regra).** Considere as regras de desvio generalizadas \((x_1+y_1|) \oplus_c (x_2+y_2|) = (x_1+x_2) + (y_1+y_2 + c\Delta)|\) para \(c \in \mathbb{Q}\). Entre elas, \(c = 1\) é a **única** que satisfaz simultaneamente: (i) \(D_c \geq 0\) em todos os casos; (ii) associatividade de \(\oplus_c\); (iii) \(1{+} \oplus_c 1{-} = 1|\) (o cancelamento frontal unitário deixa rastro integral no eixo da tensão).

*Demonstração.* A condição (iii) força \(c\,\Delta(1,-1) = 1\); como \(\Delta(1,-1) = 1\), segue \(c = 1\), o que já dá a unicidade ante (iii). Resta ver que \(c = 1\) de fato satisfaz (i) e (ii), e que valores de \(c\) fora de \([0,1]\) violam (i) — donde nenhuma outra regra da classe cumpre as três condições. Para (i): \(D_c = 2\bigl(|y_1|+|y_2| + c\Delta - |y_1+y_2+c\Delta|\bigr)\); se \(c > 1\), tome fluxos opostos unitários (\(\Delta = 1\)) e \(y_1 = y_2 = t > 0\): então \(D_c = 2(2t + 1 - (2t + c)) = 2(1-c) < 0\), violação direta. Se \(c < 0\), tome \(y_1 = y_2 = -t\) com \(t > 0\) e \(\Delta = 1\): \(D_c = 2(2t + c - |{-2t} + c|)\); para \(t\) grande, \(|{-2t}+c| = 2t - c\), logo \(D_c = 2(2c) < 0\), violação direta. Para \(0 \leq c \leq 1\), \(D_c \geq 0\) segue da desigualdade triangular com o peso \(c\Delta \in [0,\Delta]\). Para (ii): o desvio total acumulado sobre \(n\) parcelas é \(c\cdot\frac{\sum|x_i| - |\sum x_i|}{2}\), independente do agrupamento, para todo \(c\); logo \(\oplus_c\) é associativa para todo \(c\), e é a condição (iii) — o rastro integral — que seleciona \(c = 1\). \u220e **[provado dentro da classe declarada]**

**Observação.** Regras que deixam \(c\) depender do quadrante de sinais melhoram \(D\) pontualmente, mas ao custo da associatividade simples que o desenho original escolheu. A otimalidade acima é, portanto, *dentro da classe* das regras de desvio uniforme — declarada como tal, não como teorema absoluto sobre toda regra concebível.

## 5. Extensão multivariada

**Definição 5.** Para \(k \geq 2\), seja \(\mathbb{P}^{(k)}\) o conjunto dos tuplos \(z = x + y_1|_1 + \cdots + y_k|_k\), com \(|_i^{2} = 0\bullet\) e \(|_i |_j = 0\bullet\) para \(i \neq j\). O peso é \(E(z) = |x| + 2\sum_i |y_i|\). A colisão canônica desvia o defeito de fluxo apenas para o **primeiro** eixo de tensão:

\[
z_1 \oplus z_2 = (x_1+x_2) + (y_{11}+y_{21}+\Delta)|_1 + \sum_{i\geq 2}(y_{1i}+y_{2i})|_i .
\]

**Teorema 2 (caracterização multivariada).** \(D(z_1,z_2) = 0\) se, e somente se: (i) no primeiro eixo vale a condição do Teorema 1 para \((y_{11}, y_{21}, \Delta)\); e (ii) em cada eixo \(i \geq 2\), as tensões \(y_{1i}, y_{2i}\) têm o mesmo sinal ou uma delas é nula.

*Demonstração.* \(D/2\) é a soma, sobre os eixos, dos termos \(|y_{1i}|+|y_{2i}|-|y_{1i}+y_{2i}+\delta_i|\), com \(\delta_1 = \Delta\) e \(\delta_i = 0\) para \(i \geq 2\). Cada termo é não-negativo pela desigualdade triangular, logo a soma é nula se, e somente se, cada termo é nulo. Para \(i \geq 2\), \(|y_{1i}|+|y_{2i}| = |y_{1i}+y_{2i}|\) se, e somente se, \(y_{1i}y_{2i} \geq 0\). Para \(i = 1\), é o Teorema 1. ∎ **[provado — promoção confirmada pelo autor, 28/12/2026]**

*Variante documentada.* Desviar \(\Delta/k\) para cada eixo (regra "repartida") também define um monoide associativo com \(D \geq 0\), mas **não domina** a regra canônica: em sinais mistos, cada regra dissipa menos em alguns casos e mais em outros. Fica registrada como variante legítima, sem substituir a Definição 5.

## 6. Sistemas singulares e a regularização de fibra

Seja \(M(t) = A + tB\) um feixe de matrizes racionais, com \(\mathrm{posto}(A) = n-1\). Escreva \(\mathrm{adj}(A) = c\,v w^{\top}\) com \(v \in \ker A\), \(w \in \ker A^{\top}\), \(c \neq 0\), e \(\alpha = \mathrm{tr}(\mathrm{adj}(A) B) = c\, w^{\top} B v \neq 0\).

**Teorema 3 (extração do termo líder).** \(\det(A + tB) = \alpha t + O(t^{2})\). Para o sistema \(M(t)u(t) = f_0 + t f_1\):
- **regime compatível** (\(w^{\top} f_0 = 0\)): \(u(t)\) tem limite finito \(u_0\), único módulo \(\ker A\);
- **regime bloqueado** (\(w^{\top} f_0 \neq 0\)): \(u(t)\) tem polo simples, com resíduo \(\left[\frac{w^{\top} f_0}{\alpha}\right] v \in \ker A\).

*Esboço de demonstração.* A expansão do determinante é a identidade de Jacobi \(\frac{d}{dt}\det M(t)\big|_{t=0} = \mathrm{tr}(\mathrm{adj}(A)B) = \alpha\), com \(\det A = 0\). Multiplicando o sistema por \(w^{\top}\): \(w^{\top}M(t)u(t) = w^{\top}f_0 + t\,w^{\top}f_1\); como \(w^{\top}A = 0\), o lado esquerdo é \(t\,(w^{\top}Bu(t))\), donde \(w^{\top}Bu(t) = \frac{w^{\top}f_0}{t} + w^{\top}f_1\). Se \(w^{\top}f_0 = 0\), \(u(t)\) satisfaz uma equação não-singular no limite e converge; se \(w^{\top}f_0 \neq 0\), \(u(t)\) diverge como \(t^{-1}\) ao longo de \(v\) (a única direção não controlada por \(A\)), com o coeficiente anunciado. Este é o conteúdo do operador \(\oslash_{\mathrm{fib}}\) do Compêndio v9.1. ∎ **[verificado em famílias 2×2, 3×3, 4×4 e 5×5 com nulidades construídas, em aritmética exata]**

**Fronteira (resultado negativo, declarado).** Se \(\mathrm{posto}(A) \leq n-2\), então \(\mathrm{adj}(A) = 0\) e \(\alpha \equiv 0\): o Teorema 3 não se aplica. Mais: duas famílias \(4\times4\) de posto 2, construídas com nulidades conhecidas, têm \(\det M(t) = t^{2}\) uma e \(\det M(t) = t^{3}\) outra — *o posto sozinho não determina a ordem do termo líder*. Qualquer "fibra dupla" exigirá hipótese adicional. **[aberto]**

## 7. A geometria de 120° e os defeitos da tradução

Seja \(\omega = e^{2\pi i/3}\), raiz cúbica de 1, com \(\omega^{2} = -1-\omega\) e \(1 + \omega + \omega^{2} = 0\) (vizinho sério: os inteiros de Eisenstein, 1844). Defina \(\varepsilon(x) = \min(x,0) = \frac{x-|x|}{2}\) e a **Projeção Cônica em \(Y\)**

\[
\Phi_Y(x + y|) \;=\; x + \bigl(y + \varepsilon(x)\bigr)\omega \;:\; \mathbb{P} \longrightarrow \mathbb{Q}[\omega].
\]

**Proposição 6 (defeito aditivo).** \(\Phi_Y(z_1) + \Phi_Y(z_2) = \Phi_Y(z_1+z_2) - \Delta(x_1,x_2)\,\omega\). Em particular, \(\Phi_Y(a{+}) + \Phi_Y(a{-}) = -a\omega\) para \(a > 0\): opostos exatos colapsam sobre o eixo \(\omega\).

*Demonstração.* \(\varepsilon(x_1) + \varepsilon(x_2) - \varepsilon(x_1+x_2) = -\Delta(x_1,x_2)\), identidade elementar conferida por casos de sinal. ∎

**Proposição 7 (defeito multiplicativo).** Escrevendo \(b_i = y_i + \varepsilon(x_i)\) (a coordenada \(\omega\) de \(\Phi_Y(z_i)\)), tem-se

\[
\Phi_Y(z_1\otimes z_2) - \Phi_Y(z_1)\,\Phi_Y(z_2) \;=\; b_1 b_2 (1+\omega) \;+\; \eta\,\omega,
\]

onde \(\eta = 0\) exceto quando \(x_1 < 0\) e \(x_2 < 0\), caso em que \(\eta = -2x_1x_2 < 0\). Em particular, no quadrante \(x_1,x_2 < 0\) a componente em \(\omega\) do defeito é \(b_1b_2 - 2x_1x_2\), e o defeito **nunca** se anula por inteiro: se a constante \(b_1b_2 = 0\), resta \(-2x_1x_2 \neq 0\).

*Demonstração.* Expandindo \(\Phi_Y(z_1\otimes z_2) = x_1x_2 + (x_1y_2 + y_1x_2 + \varepsilon(x_1x_2))\omega\) e \(\Phi_Y(z_1)\Phi_Y(z_2) = [x_1x_2 - b_1b_2] + [x_1b_2 + b_1x_2 - b_1b_2]\omega\) (com \(\omega^{2} = -1-\omega\)), a diferença tem componente constante \(b_1b_2\) e componente em \(\omega\) igual a \(\varepsilon(x_1x_2) - x_1\varepsilon(x_2) - \varepsilon(x_1)x_2 + b_1b_2\). O termo extra \(\varepsilon(x_1x_2) - x_1\varepsilon(x_2) - \varepsilon(x_1)x_2\) anula-se fora do quadrante \(x_1,x_2<0\) (onde \(\varepsilon\) é linear e os casos de sinal se cancelam) e, dentro dele, vale \(\varepsilon(x_1x_2) - x_1\varepsilon(x_2) - \varepsilon(x_1)x_2 = 0 - x_1x_2 - x_1x_2 = -2x_1x_2\) (onde \(\varepsilon(x_i) = x_i\) e \(\varepsilon(x_1x_2) = 0\), pois \(x_1x_2 > 0\)). ∎ **[verificado em grade exata −4..4, 6.561 casos; a derivação acima é a prova]**

**Proposição 7b (defeito multiplicativo para k fatores — recursão).** Sejam z₁,…,zₖ ∈ P, com Φ_Y(zᵢ) = xᵢ + bᵢω. Sejam P_{j} = z₁⊗⋯⊗zⱼ (produto parcial em P), Xⱼ e Yⱼ suas coordenadas, Bⱼ = Yⱼ + ε(Xⱼ), e ηₖ = −2X_{k-1}xₖ se X_{k-1}<0 e xₖ<0, senão 0. Então o defeito total Dₖ = Φ_Y(Pₖ) − Φ_Y(z₁)⋯Φ_Y(zₖ) satisfaz, para k ≥ 2:
\[
D_k \;=\; \bigl(B_{k-1}\,b_k\,(1+\omega) + \eta_k\,\omega\bigr) \;+\; D_{k-1}\,\Phi_Y(z_k),\qquad D_1 = 0.
\]
Em palavras: o defeito ao acrescentar um fator é o defeito de dois fatores entre o produto parcial e o fator novo, **mais o defeito anterior transportado** pelo produto com Φ_Y(zₖ) — os termos cruzados que a fórmula ingênua de 2 fatores omitia.

*Demonstração.* Agrupando \(P_k = P_{k-1}\otimes z_k\), a Proposição 7 aplicada aos dois blocos \(P_{k-1}\) e \(z_k\) dá \(\Phi_Y(P_k) = \Phi_Y(P_{k-1})\Phi_Y(z_k) + B_{k-1}b_k(1+\omega) + \eta_k\omega\). Como \(\Phi_Y(P_{k-1}) = \Phi_Y(z_1)\cdots\Phi_Y(z_{k-1}) + D_{k-1}\) por definição de \(D_{k-1}\), substituindo e rearranjando obtém-se a recursão. A Proposição 7 é o caso \(k=2\). ∎ **[provado; verificado em 20.000 produtos de 3–5 fatores (0 falhas) e em 72.000 permutações de 4 fatores (0 falhas), aritmética exata — promoção autorizada pelo autor, 28/12/2026]**

**Proposição 8 (conjugação).** Sejam \(\tau(x+y|) = x - y|\) (Conjugado de Alívio) e \(\sigma(x+y|) = -x + y|\) (Reflexão Aditiva). Em coordenadas \((a,b)\) de \(\Phi_Y(z) = a + b\omega\):
- \(\Phi_Y(\tau(z)) = (a,\, -b + 2\varepsilon(a))\): \(\tau\) vira a troca de sinal da coordenada \(\omega\), com defeito \((0, 2x)\) exatamente no meio-plano \(x < 0\); o conjugado com defeito é involução;
- \(\Phi_Y(\sigma(z)) = (-a,\, b - a)\): \(\sigma\) **não** tem conjugado limpo de fase em \(\mathbb{Q}[\omega]\) — coerente com \(\sigma\) não preservar \(1\) em \(\mathbb{P}\).

*Demonstração.* Cálculo direto a partir da definição de \(\Phi_Y\) e de \(\varepsilon(-x) - \varepsilon(x) = -x\). ∎

**Leitura.** A tradução entre o plano e o "Y" de \(120^{\circ}\) não é um isomorfismo — e agora **cada desvio tem fórmula exata**: na soma, \(-\Delta\omega\); no produto de dois fatores, \(b_1b_2(1+\omega)\) mais o extra do quadrante negativo (Proposição 7); no produto de \(k\) fatores, a recursão da Proposição 7b; na conjugação, o defeito concentrado em \(x<0\). O mapa formal completo entre os dois níveis — em particular, quando o defeito total se anula com \(k\) fatores — segue **[aberto O3]**.

## 8. Somas infinitas

**Proposição 9.** Uma série \(\sum_k z_k\) em \(\mathbb{P}\) converge se, e somente se, convergem separadamente a série dos fluxos e a série das tensões.

*Demonstração.* A topologia de \(\mathbb{P}\) é a produto das de ℚ em cada coordenada; convergência coordenada a coordenada é necessária e suficiente. ∎

**Exemplo (o caso misto sai de \(\mathbb{P}\)).** Fluxos alternantes \((-1)^k/k\) convergem (para \(-\ln 2\)), mas tensões harmônicas \(1/k\) divergem: a soma parcial tem fluxo convergente e tensão \(\sim \ln N \to \infty\), logo **não há limite em** \(\mathbb{P}\). A convergência de somas infinitas *sob colisão repetida* (onde cada encontro parcial desvia \(\Delta\) para a tensão) segue **[aberta]** — truncamentos exatos mostram acúmulo de tensão, sem prova de divergência do limite.

## 9. Matrizes pleccativas

Para matrizes \(A, B\) sobre ℚ, o determinante polarizado é \(\det\nolimits_{\mathbb{P}}(A + B|) = \det A + \mathrm{tr}(\mathrm{adj}(A)\,B)|\), e a inversa dual, quando \(\det A \neq 0\), é \((A+B|)^{-1} = A^{-1} - (A^{-1}BA^{-1})|\). A identidade de Jacobi \(\frac{d}{dt}\det(A+tB)|_{t=0} = \mathrm{tr}(\mathrm{adj}(A)B)\) garante o coeficiente; a inversa verifica-se multiplicando. **[verificado em aritmética exata para matrizes 3×3 e 4×4 sorteadas com semente declarada; a prova é a álgebra das matrizes sobre ℚ, coordenada a coordenada]**

## 10. Classificação de séries (F1 e F2)

Uma série temporal é lida por **dois métodos mantidos de propósito** pelo autor — não por um detector único:

- **F1 (Estrutural; gatilho \(\nabla b\)):** suaviza a série (média móvel, janela 5), compara inclinações de blocos consecutivos (tamanho 10) e marca virada de regime quando o produto das inclinações é negativo; intensidade \(\Omega_1 = \min(|\mathrm{incl}_{ant}|, |\mathrm{incl}_{atual}|)\), ativa se \(\geq 0{,}12\).
- **F2 (Turbulento; gatilho \(Z_t\)):** sem suavizar, procura dupla reversão imediata em 3 passos; intensidade \(\Omega_2 = \min|\Delta_i| \cdot \bigl(0{,}15 + 0{,}85\,\mathrm{prox}_{0{,}5}^{2}\bigr)\), ativa se \(\geq 0{,}12\).

O estado pleccativo sai quando **qualquer** modo ativa; o sinal (\(|\!\uparrow\), \(|\!\downarrow\), \(|\!\rightleftharpoons\)) é decidido pela disputa direcional \(\Gamma_d\) em janela 5. Onde F1 e F2 discordam, a discordância lê-se como informação — estrutura × turbulência — e não como erro a eliminar.

**Resultados tal como saíram** (sementes declaradas no código): trechos oscilantes de sinal foram classificados pleccativos em 73–84% dos pontos, contra 33–57% em trechos estáveis, em dois sementes independentes novos. **[verificado]** Publicam-se junto os fracassos: o classificador ingênuo não supera o controle gaussiano de forma consistente; ruído uniforme dispara a classe pleccativa em ~64% — e o controle refinado (série suave de mesma variância, sem reversões) dispara só ~35%, donde se conclui que o disparo mede **oscilação**, não apenas posição central na escala. Um detector de salto de nível (derivada entre blocos) é instrumento **separado**, não parte desta classificação: acerta saltos grandes e falha em saltos pequenos sob ruído alto (curva salto×ruído de 400 séries sintéticas). **[verificado nos casos simulados]**

## 11. Problemas abertos

- **O2.** Condição necessária e suficiente geral de solubilidade via \(\oslash_{\mathrm{fib}}\) quando o determinante é puramente tensional (o Teorema 3 cobre posto \(n-1\) com \(\alpha \neq 0\)).
- **O3.** Mapa formal completo entre o plano algébrico e a leitura em três fases, compatível com a Proposição 3 (os defeitos do §7 estão quantificados; a ponte completa, não).
- **Fibra de posto \(\leq n-2\).** A ordem do termo líder não é fixada pelo posto (§6): que hipótese adicional a fixa?
- **Somas infinitas sob colisão.** Convergência ou divergência do limite pleccativo quando \(\Delta\) se acumula a cada encontro.
- **Terceira ordem.** Não há extensão canônica conhecida de \(\Phi_Y\) a \(\mathbb{Q}[t]/(t^{3})\) (a tentativa coeficiente a coeficiente já falha no grau 0): existe alguma?

## 12. Fontes e contraste

O terceiro sinal \(\);\,|\) como "terceiro tipo de número" é criação pública de **Snowval (@kittenfacerb)**, X, 30 de novembro de 2026 — documentada em Know Your Meme e na linha do tempo do `pleccative.js` de MothePro. Vizinho algébrico sério: os **inteiros de Eisenstein** (1844), grade hexagonal com \(1+\omega+\omega^{2}=0\). Construções da comunidade consultadas e creditadas: a soma "pull/cancelamento" do meme; o magma \(A\times\mathbb{N}\) ("Actually Making Sense…", r/mathmemes); o quociente \(C_3\times\mathbb{N}\) ("a rigorous construction", r/mathmemes); o modelo de colapso/superposição (r/mathematics); a biblioteca `pleccative` de Dave Pearson (rotação de \(120^{\circ}\), \(|\times| = -\)); o livro e a trigonometria pleccativos de Karan Vora. Michael Penn apontou (YouTube, dez/2026) por que "todo par cancela" quebra a álgebra — a Proposição 2 e os dois zeros desta teoria respondem a esse problema conhecido, com o crédito devido.

**Afirmo apenas o que está provado ou verificado acima, com o selo ao lado de cada afirmação. O resto está escrito como aberto.**

— *Robert C. Miranda, Teoria dos Números Pleccativos segundo Robert.*

## Nota — equação emprestada

**Fator de Desvio — origem e leitura.** Ao desenvolver esta teoria, notei que uma equação do meu projeto de cosmologia se adapta aqui como instrumento de leitura, nos testes realizados. Trouxe-a para cá apenas para testá-la neste contexto; ela não é parte do núcleo pleccativo. Definição operacional aqui: \(L\) = carga linear observada, \(\varepsilon = 1 - L\). Como funciona: \(L\) é a carga linear observada; \(\varepsilon = 1 - L\) é o desvio dessa leitura — \(\varepsilon = 0\) quando L = 1, positivo quando L < 1 e negativo quando L > 1. O valor 1 é a referência nesta leitura. É só essa informação de desvio que ela traz para cá, como instrumento de leitura.

