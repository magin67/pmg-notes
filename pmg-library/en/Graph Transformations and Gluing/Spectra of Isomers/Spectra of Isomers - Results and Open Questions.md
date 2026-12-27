---
title: 'Spectra of Isomers: Results and Open Questions'
date: '2026-11-02'
updated: 2026-12-27
revision: 14
translated_revision: 15
status: draft
text_prepared_by: ChatGPT
lang: en
translation_key: isomer-spectra-results-and-open-questions
order: 0
description: "What the vector toponome preserves, which bends the vertex toponome detects and when boundary data suffice to recover a chain."
tags:
- spectra
- boundary-data
- forests-and-spanning-trees
- reconstruction
---

For open chains with a fixed number of hexagons, the **vector toponome** $F_G(t)$ is the same for all admissible seam positions. The **vertex toponome** $P_G(t)$ determines how many times the chain bends. Can we recover the whole chain from it?

[[ru/Преобразования и сочленения графов/Спектры изомеров/Спектры изомеров - результаты и открытые вопросы|Русская версия]]

## Contents and reading routes

The series has 16 notes. Choose a part by the data you have.

- [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions#Part I. Toponomes and spectra of chains|I. The SLR code is known]]. How do we compute the toponomes and the spectrum?
- [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions#Part II. Reconstruction from boundary data|II. Data at a marked boundary are known]]. How do we recover the code and the length of the chain?
- [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions#Part III. Spectral distinguishability of chains|III. The vertex toponome or its coefficient sum is known]]. Which bends can we recover without a boundary marking?

### Part I. Toponomes and spectra of chains

Start with two ways of assembling three hexagons. The chains share a vector toponome but have different vertex toponomes. From this example we move to calculations for arbitrary codes and then to chains with repeating segments.

| Note | Main problem |
|---|---|
| [[en/Graph Transformations and Gluing/Spectra of Isomers/Two Isomers of Three Hexagons\|Two Isomers of Three Hexagons]] | The two normalizations of the toponome and the first difference in grade four |
| [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Transfer to a New Boundary\|Spectral Transfer to a New Boundary]] | Sufficient data for attachment and a change of active pair |
| [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains\|SLR Codes of Hexagonal Chains]] | Orientations, symmetries, and graph classification |
| [[en/Graph Transformations and Gluing/Spectra of Isomers/Toponomes of Hexagonal Chains and Their Recurrences\|Toponomes of Hexagonal Chains and Their Recurrences]] | How to compute both toponomes from the code and test polynomial membership |
| [[en/Graph Transformations and Gluing/Spectra of Isomers/Weaving SLR Chains and Constant Turns\|Weaving SLR Chains and Constant Turns]] | A fixed runner and recurrences for constant families |
| [[en/Graph Transformations and Gluing/Spectra of Isomers/Periodic SLR Chains - Recurrences and Spectra\|Periodic SLR Chains: Recurrences and Spectra]] | Period matrix, phase, end cores and growth of the coefficient sum |

To compute the toponomes from a code, start by [[en/Graph Transformations and Gluing/Spectra of Isomers/Toponomes of Hexagonal Chains and Their Recurrences#One step and three outputs|choosing the output seam]]. The vector toponome depends only on length. For the vertex toponome, [[en/Graph Transformations and Gluing/Spectra of Isomers/Toponomes of Hexagonal Chains and Their Recurrences#Three recurrence matrices for the code|three matrices]] show how the choice of output affects the continuation.

### Part II. Reconstruction from boundary data

On the last hexagon mark the [[en/Graph Transformations and Gluing/Spectra of Isomers/Reconstructing a Chain from Its Boundary Response#The chain model and the boundary location|edge opposite the input seam]] and order its endpoints by the S rule. For one hexagon choose any ordered edge. With this marking, five integers in the boundary state or three exact rational entries of the response determine the oriented SLR code and the length of the chain.

| Note | Main problem |
|---|---|
| [[en/Graph Transformations and Gluing/Spectra of Isomers/Rooted Forests and Decoding the Boundary State\|Rooted Forests and Decoding the Boundary State]] | How four boundary counts supplement the coefficient sum and allow decoding |
| [[en/Graph Transformations and Gluing/Spectra of Isomers/Reconstructing a Chain from Its Boundary Response\|Reconstructing a Chain from Its Boundary Response]] | Three exact values, their interpretation and the effect of measurement error |

Follow the inverse steps in the [[en/Graph Transformations and Gluing/Spectra of Isomers/Rooted Forests and Decoding the Boundary State#Example: recovering the code SLR|example of the code SLR]]. For measured responses, see [[en/Graph Transformations and Gluing/Spectra of Isomers/Reconstructing a Chain from Its Boundary Response#Guarantees under error bounds|the precision needed when length is bounded]].

### Part III. Spectral distinguishability of chains

Neither end of the chain is marked. The aim is to recover the code up to reversal and reflection. We may know all coefficients of the vertex toponome or, given the number of hexagons, a single value. The coefficient sum $P_G(1)$ and the value $P_G(5)$ give different problems.

| Note | Main problem |
|---|---|
| [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains\|Spectral Differences of SLR Chains]] | Detecting bends in the full and vertex toponomes and the effect of straightening |
| [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains\|Spectral Distinguishability of SLR Chains]] | Initial coefficients, the entire vertex toponome and its coefficient sum |
| [[en/Graph Transformations and Gluing/Spectra of Isomers/Locating a Bend in an SLR Chain by Counting Rooted Forests\|Locating an SLR Chain Bend from the Sum of the Vertex Toponome Coefficients]] | How the coefficient sum locates a single bend |
| [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome\|Recovering Two Bends from the Vertex Toponome]] | How the distance between turns sets the grade of the first difference |
| [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Three Bends from the Vertex Toponome\|Recovering Three Bends from the Vertex Toponome]] | How to recover the order of the gaps and the directions of the turns |
| [[en/Graph Transformations and Gluing/Spectra of Isomers/Subwords of the SLR Code and Coefficients of the Vertex Toponome\|Subwords of the SLR Code and Coefficients of the Vertex Toponome]] | When a subword first appears and how to recover a chain with many bends but few changes of direction |
| [[en/Graph Transformations and Gluing/Spectra of Isomers/Suffix Reflection and Extremal Vertex Toponomes\|Suffix Reflection and Extremal Vertex Toponomes]] | How to compare turn directions and find the chains with the smallest and largest coefficients |
| [[en/Graph Transformations and Gluing/Spectra of Isomers/How Many Vertex Toponome Coefficients Determine the SLR Code\|How Many Vertex Toponome Coefficients Determine the SLR Code?]] | The bound $4N-10$, the origin of degree 12 and checks through 20 hexagons |

**Why the fourth coefficient?** On [[en/Graph Transformations and Gluing/Spectra of Isomers/Two Isomers of Three Hexagons#What the fourth coefficient measures on other graphs|paths, cycles and complete graphs]] it counts four-edge forests by the same rule. For chains, a [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#Why a bend appears in grade four|direct count]] explains why adjacency between endpoints of two seams first matters here. In the full toponome the types are still separate and [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#What the full toponome retains before types are combined|a bend is already visible in grade three]].

To compare chains, start with [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#Straightening a bend and reflecting the suffix|straightening a bend]]. To locate a single bend, turn to [[en/Graph Transformations and Gluing/Spectra of Isomers/Locating a Bend in an SLR Chain by Counting Rooted Forests#Two continuants for a straight arm|two continuants for a straight arm]]. They explain why the coefficient sum of the vertex toponome strictly decreases as the bend moves toward the middle.

At fixed bend positions, [[en/Graph Transformations and Gluing/Spectra of Isomers/Suffix Reflection and Extremal Vertex Toponomes#When the bend positions are fixed|suffix reflection]] compares directions while keeping every turn in place. For two bends, the difference between the two coefficient sums recovers [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome#Locating the bends from the difference of two values|both arms]] even when the length is unknown.

**Short route.** For [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome#Arms and gap|two bends]] compare equal and opposite turns at fixed positions. For [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Three Bends from the Vertex Toponome#What the third bend adds|three bends]] see how swapping the gaps moves the middle bend. Both notes open with statements and diagrams. Expand the proofs on a second reading. For arbitrary bend counts, start with the [[en/Graph Transformations and Gluing/Spectra of Isomers/Subwords of the SLR Code and Coefficients of the Vertex Toponome#Distance between seams|two shortest paths in LRL]]. They explain why the subword first contributes in degree 12 and where the factor 4 comes from.

> [!note] What can already be recovered
> At a given length, each bend reduces the coefficient $p_4$ of the vertex toponome by one relative to the straight chain. Once the bend count is known, $p_6$ gives the number of adjacent pairs turning in the same direction. Straightening a bend and reflecting the suffix strictly increases every $p_j$ for $4\le j\le n-2$, where $n$ is the vertex count.
>
> Given the length, the coefficient sum $P_G(1)$ alone identifies a straight chain or locates a single bend. For $N\ge4$ [[en/Graph Transformations and Gluing/Spectra of Isomers/How Many Vertex Toponome Coefficients Determine the SLR Code#At most three bends|the initial coefficients]] $p_1,\ldots,p_{4N-10}$ recover the code of any chain with at most three bends up to reversal and reflection.
>
> If every interior hexagon bends and direction changes at most twice, $P_G(5)$ recovers the code among all chains of the given length. This theorem places no bound on the number of bends.

## Objects and scope of the statements

The main class consists of finite open chains of cycles $C_6$ with unit conductances. Adjacent cores share exactly one edge, counted once. The input and output seams of an intermediate core have no common vertices; nonadjacent cores do not intersect. There are no other identifications. The construction specifies an abstract graph. A nonoverlapping development by regular hexagons is not required; the graph itself admits a planar embedding with deformed faces.

For the number of cores $N\ge2$, the number of vertices $n$, and the internal word $u$, the conventions are

$$
n=4N+2,\qquad |E(G)|=5N+1,\qquad w=Su,\qquad |u|=N-2
$$

The initial S in the full code $w$ is a marker. Internal letters select the output seam: S is the opposite edge, and L and R are the two side outputs. For reconstruction, the ordered terminal pair is chosen on the free edge of the last core opposite its input seam, under the agreed orientation convention. A single hexagon is treated as a separate initial case.

Let $\bar u$ exchange L and R, and let $u^{\leftarrow}$ reverse letter order. The proved classification is

$$
G(Su)\cong G(Sv)
\quad\Longleftrightarrow\quad
v\in\{u,\bar u,u^{\leftarrow},\overline{u^{\leftarrow}}\}
$$

Reflected and reversed descriptions of the same graph are not counted as different isomers. The classification applies to the specified class of open chains; its proof is in [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains|SLR Codes of Hexagonal Chains]]. Spatial illustrations of constant turns and the correspondence between the code and assembly from paths are discussed in [[en/Graph Transformations and Gluing/Spectra of Isomers/Weaving SLR Chains and Constant Turns|Weaving SLR Chains and Constant Turns]].

One result has a wider scope. In [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Transfer to a New Boundary|Spectral Transfer to a New Boundary]], closure of five coordinates is proved for attachment of an arbitrary core at exactly two input vertices, with a new output pair in that core and no other contacts. The output may intersect the input. The decoding theorems and scalar conjectures do not have this generality: they use the specific SLR transitions.

## How the data and problems are related

![Connections between configurations, boundary data, spectra, and reconstruction](images/Connections%20between%20Results%20in%20Spectra%20of%20Isomers.svg)

Each chain gives polynomials for the whole graph. Extending it also requires knowing where the next core will attach. The spectral passport retains data at that pair. The two-way link in the diagram between five integers and three rational entries applies to states reached by admissible assembly.

The [[en/Polyform Algebra and Combinatorics/Polynomial toponomes/Vector and Vertex Normalizations of Toponomes#One-variable toponomes|two one-variable normalizations]] of the full toponome $T_G$ of the forest expansion of $\exp L_G$ give $F_G(t)$ at $x_k=t^k$ and $P_G(t)$ at $x_k=(k+1)t^k$. For the Laplacian matrix $\mathbf L_G$ the vertex toponome and characteristic polynomial satisfy

$$
\chi_G(\xi)=\det(\xi\mathbf I_n-\mathbf L_G),\qquad
P_G(t)=\det(\mathbf I_n+t\mathbf L_G)
$$

$$
\chi_G(\xi)=\xi^nP_G(-1/\xi),\qquad
P_G(1)=(-1)^n\chi_G(-1)=\chi_G(-1)
$$

The change of variable gives a polynomial identity valid also at $\xi=0$. The last equality uses the evenness of $n$. The vector toponome $F_G(t)=\sum_j f_jt^j$ counts forests by edge count. In the vertex toponome $P_G(t)=\sum_j p_jt^j$ each forest with $j$ edges is weighted by the number of ways to choose one root per component. This gives the names “ordinary forest coefficients” for $f_j$ and “rooted forest coefficients” for $p_j$. For a connected chain the spectrum with multiplicities and the vertex toponome determine each other.

The five polynomial passport coordinates are denoted by $(A,B,C,D,E)$. The first is $\chi_G$; the others are principal minors and a mixed cofactor of the pencil $\xi\mathbf I_n-\mathbf L_G$. Deleting rows and columns does not entail recomputing vertex degrees. Jacobi's identity gives

$$
AE-BC+D^2=0
$$

Thus the five coordinates are not claimed to be algebraically independent. Their sufficiency for linear transfer also does not establish minimality among all possible encodings.

> [!info] Which data determine the code
> **Established status.** The full marked boundary vector at $\xi=-1$ recovers the oriented word and its length: this is proved in [[en/Graph Transformations and Gluing/Spectra of Isomers/Rooted Forests and Decoding the Boundary State|Rooted Forests and Decoding the Boundary State]]. Equivalent recovery from three exact rational data values is proved in [[en/Graph Transformations and Gluing/Spectra of Isomers/Reconstructing a Chain from Its Boundary Response|Reconstructing a Chain from Its Boundary Response]].
>
> For four or more bends, does the vertex toponome, equivalently $\chi_G$, suffice for reconstruction? At known length, does the sum $P_G(1)$ suffice for two or more bends? See the [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains#Two conjectures on full distinguishability|two open conjectures]].

In the positive forest normalization, the full vector is $\mathbf Z=(a,b,c,d,e)^{\mathsf T}=(A,-B,-C,-D,E)^{\mathsf T}|_{\xi=-1}$. For the terminal pair $\mathcal B=(x,y)$, the three rational data values form the symmetric matrix

$$
\mathbf K_{\mathcal B}
=\bigl((\mathbf I_n+\mathbf L_G)^{-1}\bigr)_{\mathcal B\mathcal B}
=\frac1a\begin{pmatrix}b&d\\d&c\end{pmatrix}
$$

This is a block of the inverse matrix $\mathbf I_n+\mathbf L_G$. Under the convention $\mathbf M_G(\xi)=\xi\mathbf I_n-\mathbf L_G$, the resolvent block at $\xi=-1$ is $-\mathbf K_{\mathcal B}$. The matrix $\mathbf K_{\mathcal B}^{-1}$ is the shifted boundary response. Primitivity of the reachable integer vector recovers the scale lost by division by $a$. Neither $N$ nor $P_G(1)$ needs to be known in advance. Exact rationals may have large denominators; three numbers do not mean a bounded amount of information or a fixed measurement precision.

The response can be obtained by processing dynamics on the original graph: two initial excitations, one at each contact, give four time records, and reciprocity makes the two cross-records equal. Three integrals specify the matrix; minimality of the data count is not claimed. An auxiliary electrical model with a separate unit resistor between every vertex and a common ground realizes the same matrix $\mathbf I_n+\mathbf L_G$. This is one interpretation of the spectral shift; it imposes no minimum-neighbor condition on the original vertices. Ordinary resistance between the endpoints of the chosen free terminal edge depends only on $N$ and does not distinguish the turn order. The electrical, dynamic, and probabilistic interpretations are reconciled in [[en/Graph Transformations and Gluing/Spectra of Isomers/Reconstructing a Chain from Its Boundary Response|Reconstructing a Chain from Its Boundary Response]].

## Summary of results

“Proved” below refers to a general statement under the assumptions of its note. Finite calculations additionally check implementations; they do not replace proofs for all lengths.

### Computing the toponomes and spectrum

| Result and scope | Status | Where to read |
|---|---|---|
| The specified pair of three-hexagon chains has the same matroid parameters but different spectra; $\chi_{\mathrm A}-\chi_{\text{B}}=\xi^2(\xi^2-5\xi+5)^4$ | Formula proved; polynomials independently checked by rooted forests | [[en/Graph Transformations and Gluing/Spectra of Isomers/Two Isomers of Three Hexagons\|Two Isomers of Three Hexagons]] |
| Five polynomial coordinates are closed under the stated two-vertex attachment and change of active pair | Proved for an arbitrary attached core under the theorem's assumptions | [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Transfer to a New Boundary\|Spectral Transfer to a New Boundary]] |
| Every SLR word defines an admissible chain; isomorphism is equivalent to membership in one orbit of four symmetries | Proved for all lengths in the main class | [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains\|SLR Codes of Hexagonal Chains]] |
| For a given polynomial and normalization we can decide whether a chain exists | Exact finite criterion. Uniqueness is tested separately | [[en/Graph Transformations and Gluing/Spectra of Isomers/Toponomes of Hexagonal Chains and Their Recurrences#Recognizing the toponome of a chain\|Recurrence test]] |
| A fixed marked runner gives a constant SLR turn; minimal homogeneous orders are 4 for S and 5 for L, R | Proved over $\mathbb Q(\xi)$ for the specified families | [[en/Graph Transformations and Gluing/Spectra of Isomers/Weaving SLR Chains and Constant Turns\|Weaving SLR Chains and Constant Turns]] |
| Transfer for every period has multiplier 1 and a reciprocal quartet; for LR, SL, LLS the minimal homogeneous order is 5 | General structure proved; minimality established for the three named periods | [[en/Graph Transformations and Gluing/Spectra of Isomers/Periodic SLR Chains - Recurrences and Spectra\|Periodic SLR Chains: Recurrences and Spectra]] |
| Phases $(LLS)^m$ and $(LSL)^m$ have different finite spectra at $m\ge1$, but the same limiting growth of rooted forest counts per core | Proved for all $m$ in the specified families | [[en/Graph Transformations and Gluing/Spectra of Isomers/Periodic SLR Chains - Recurrences and Spectra\|Periodic SLR Chains: Recurrences and Spectra]] |

### Reconstruction at a marked boundary

| Result and scope | Status | Where to read |
|---|---|---|
| The full marked vector of five integers determines the oriented code and length; a terminating reachability criterion exists | Proved for every finite length | [[en/Graph Transformations and Gluing/Spectra of Isomers/Rooted Forests and Decoding the Boundary State\|Rooted Forests and Decoding the Boundary State]] |
| Three exact rational entries of $\mathbf K_{\mathcal B}$ determine the same code and length | Sufficiency proved; minimality of three data values not established | [[en/Graph Transformations and Gluing/Spectra of Isomers/Reconstructing a Chain from Its Boundary Response\|Reconstructing a Chain from Its Boundary Response]] |
| No uniform positive absolute response accuracy suffices for all lengths; for bounded $N$, a sufficient error bound exists | Both statements proved; no optimality claimed | [[en/Graph Transformations and Gluing/Spectra of Isomers/Reconstructing a Chain from Its Boundary Response\|Reconstructing a Chain from Its Boundary Response]] |

### Distinguishability from whole-graph data

| Result and scope | Status | Where to read |
|---|---|---|
| The local S/L difference has rank 2; mixed differences obey recurrences depending on the orientation convention | Proved matrix identities | [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains\|Spectral Differences of SLR Chains]] |
| Straightening with suffix reflection increases each $p_j$ for $4\le j\le n-2$. The straight chain uniquely maximizes $Q_G(z)$ for each $z>0$ | Proved for fixed $N$ | [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#Straightening a bend and reflecting the suffix\|Two-edge switch]] |
| Reflecting the suffix to change equal turns to opposite turns across $g$ straight hexagons strictly increases precisely $p_{4g+6},\ldots,p_{n-2}$ | Proved for any number of bends | [[en/Graph Transformations and Gluing/Spectra of Isomers/Suffix Reflection and Extremal Vertex Toponomes#Which coefficients change\|Successive turns]] |
| For $N\ge4$ the word $L^{N-2}$ minimizes $P_G(t)$ for $t>0$ and each $p_j$ for $6\le j\le n-2$ | Proved unique up to symmetries. At fixed bend positions alternating turns attain the maximum | [[en/Graph Transformations and Gluing/Spectra of Isomers/Suffix Reflection and Extremal Vertex Toponomes#When only the number of hexagons is fixed\|Extremal chains]] |
| The full toponome coefficient $[x_3]T_G=14N-8+b$ gives the number of bends $b$ at fixed $N$ | Proved for open SLR chains | [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#What the full toponome retains before types are combined\|Grade three]] |
| For a fixed number of cores, $p_4$ gives the bend count and together with $p_6$ also the number of adjacent LL or RR pairs | Proved using the fourth and sixth moments | [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains\|Spectral Distinguishability of SLR Chains]] |
| No fixed number of initial vertex toponome coefficients suffices for all sufficiently long chains | Proved for each fixed number of coefficients | [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains\|Spectral Distinguishability of SLR Chains]] |
| At each $N\ge4$ some pairs first differ at $p_{4N-10}$ | Proved at each length | [[en/Graph Transformations and Gluing/Spectra of Isomers/How Many Vertex Toponome Coefficients Determine the SLR Code#A pair attaining the bound\|Two-bend pair]] |
| The first $4N-10$ coefficients determine a code with at most three bends | Proved for $N\ge4$ | [[en/Graph Transformations and Gluing/Spectra of Isomers/How Many Vertex Toponome Coefficients Determine the SLR Code#At most three bends\|At most three bends]] |
| With positions given the same bound suffices for the directions | Proved for four bends or pairwise distinct gaps | [[en/Graph Transformations and Gluing/Spectra of Isomers/How Many Vertex Toponome Coefficients Determine the SLR Code#Four bends at prescribed positions\|Repeated gaps]] |
| The same bound suffices for words $uS^k$ with $k\ge4\lvert u\rvert$ | Proved within the family | [[en/Graph Transformations and Gluing/Spectra of Isomers/How Many Vertex Toponome Coefficients Determine the SLR Code#A long straight end\|Straight end]] |
| At every $4\le N\le20$ the first $4N-10$ coefficients suffice | Exact enumeration of 145 307 288 classes | [[en/Graph Transformations and Gluing/Spectra of Isomers/How Many Vertex Toponome Coefficients Determine the SLR Code#Exact computation and the open question\|Initial segment check]] |
| Given $N$, $P_G(1)$ identifies straight and one-bend chains among all chains of that length | Proved for arbitrary length | [[en/Graph Transformations and Gluing/Spectra of Isomers/Locating a Bend in an SLR Chain by Counting Rooted Forests\|One bend]] |
| $N$ and $P_G(1)$ determine $\min\{b,10\}$, where $b$ counts bends | Proved. Strict ordering of values can fail at 10 and 11 bends | [[en/Graph Transformations and Gluing/Spectra of Isomers/Locating a Bend in an SLR Chain by Counting Rooted Forests\|Bounding the bend count]] |
| The vertex toponome determines the code up to reversal and reflection for two or three bends | Proved for arbitrary length | [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome\|Two bends]] · [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Three Bends from the Vertex Toponome\|Three bends]] |
| The difference of two sums $P_G(1)$ on reversing the second of two turns determines the arms and, for known $N$, the bend positions | Proved for a pair of graphs | [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome#Locating the bends from the difference of two values\|Two measurements]] |
| The contribution of a subword to $\log P_G(t)$ starts in degree $2d+2$, where $d$ is the distance between seams | Proved for all open SLR chains | [[en/Graph Transformations and Gluing/Spectra of Isomers/Subwords of the SLR Code and Coefficients of the Vertex Toponome#Distance between seams\|Subwords and shortest paths]] |
| At known $N$, $P_G(5)$ determines the code if every interior hexagon bends and direction changes at most twice | Proved among all chains of this length | [[en/Graph Transformations and Gluing/Spectra of Isomers/Subwords of the SLR Code and Coefficients of the Vertex Toponome#Why one value at 5 suffices\|Comparison at 5]] |
| The vertex toponome determines the lengths and the position of a single longer run | Proved within the family with no straight steps and all other runs of equal length | [[en/Graph Transformations and Gluing/Spectra of Isomers/Subwords of the SLR Code and Coefficients of the Vertex Toponome#One longer run with any number of changes\|Role of Fibonacci numbers]] |
| Across all 16,150,725 unmarked classes with $2\le N\le18$, the values $P_G(1)$ are distinct | Exhaustive exact computational check of this range | [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains\|Spectral Distinguishability of SLR Chains]] |
| For exactly two bends and each fixed $4\le N\le110$, all values $P_G(1)$ are distinct | Exact enumeration of 212 850 classes in total | [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome#What stays fixed as the gap grows\|Two bends]] |
| The vertex toponome determines the chain up to isomorphism at any length | Conjecture 1 | [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains\|Spectral Distinguishability of SLR Chains]] |
| The coefficient sum $P_G(1)$ determines the chain up to isomorphism for any known $N$ | Conjecture 2, the stronger claim | [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains\|Spectral Distinguishability of SLR Chains]] |

The conjecture about $P_G(1)$ at fixed $N$ does not include recovery of an unknown $N$ from one number. Separation between size ranges is also checked in the finite catalog, but no general result across sizes follows. Likewise, neither conjecture asserts determination of an SLR chain by its spectrum among all graphs.

## Weaving, the exponential, and periodic transfer

Attaching a path $P_6$ with six vertices and five edges to an existing edge adds the next hexagon. The ordered plug specifies the input contact matching, while the socket choice specifies S, L, or R. Repeating a single marked runner realizes a constant turn; repeating a composite runner realizes a periodic word.

The foundations of this description are in the “Chains of Cores” series: [[en/Graph Transformations and Gluing/Chains of cores/Weaving Graphs - Plug Socket and Recurrence|Weaving Graphs: Plug, Socket, and Recurrence]] and [[en/Graph Transformations and Gluing/Chains of cores/The Laplacian Exponential in Graph Weaving|The Laplacian Exponential in Graph Weaving]]. These two notes belong to the neighboring series and support the spectral continuation.

In the polyform exponential, a new attachment multiplies the previous expression by a factor embedded into new vertices. In reduced boundary coordinates, the same process is described by a growth operator. The Laplacian form $L$, its matrix $\mathbf L$, the exterior exponential $\exp L$, and the transfer matrix must be distinguished. A power of the transfer matrix is neither a power of the Laplacian nor a single unchanged factor in a fixed vertex space.

For a period $v=\beta_1\cdots\beta_p$ and the family with internal word $v^m$,

$$
\mathbf V_v=\mathbf U_{\beta_p}\cdots\mathbf U_{\beta_1},\qquad
\chi_{G_m^{(v)}}(\xi)=\mathbf r\mathbf V_v^{\,m}\boldsymbol s_1
$$

Here $N=pm+2$: the two end cores are counted separately. For runners starting directly from an edge, $N=pm$, and the initial conditions differ. The Cayley–Hamilton theorem gives a recurrence in the number of periods. Its minimal order depends on the period itself, the end conditions, and the specialization of $\xi$.

Cyclically shifting the period letters preserves the characteristic polynomial of $\mathbf V_v$ but may change the polynomial of the finite graph. Transfer multipliers describe growth in $m$; Laplacian eigenvalues are the roots of $\chi_G(\xi)$ in $\xi$. Exact examples for LR, SL, and LLS illustrate this distinction in [[en/Graph Transformations and Gluing/Spectra of Isomers/Periodic SLR Chains - Recurrences and Spectra|Periodic SLR Chains: Recurrences and Spectra]].

## Foundations and provenance of the results

The mathematical foundations are determinants and minors, the Schur complement, matrix-forest identities, Newton's identities, and the classical transfer-matrix method. The series applies them to explicitly specified seams, orientations, and end conditions.

| Result | Source or derivation | Role in PMG | Novelty status |
|---|---|---|---|
| Forest meaning of the determinant and cofactors of $\mathbf I+\mathbf L$ | Chebotarev–Shamis Theorems 5–6; attribution in [[en/Graph Transformations and Gluing/Spectra of Isomers/Rooted Forests and Decoding the Boundary State\|Rooted Forests and Decoding the Boundary State]] | Meaning of five integer coordinates and their spectral connection | Classical identities |
| Five coordinates and transfer to a new pair | Jacobi, Schur complement, and a separate determinant derivation in [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Transfer to a New Boundary\|Spectral Transfer to a New Boundary]] | A closed rule for sequential assembly | Derivation provided; priority not established |
| Ternary code and chain symmetries | Classical description of hexagonal chains by Milosavljević–Stevanović; classification and Burnside's lemma in [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains\|SLR Codes of Hexagonal Chains]] | Agreement between oriented words and unmarked graphs | Classical encoding; priority of the specialization not established |
| Recurrences for both toponomes | Transfer of ordinary forests and boundary minors specialized in the [[en/Graph Transformations and Gluing/Spectra of Isomers/Toponomes of Hexagonal Chains and Their Recurrences\|note on recurrences]] | Computation from the code and membership testing | Derivation in PMG notation, no priority claim |
| Scalar recurrences, generating functions, and growth | Cayley–Hamilton and the transfer method; specific coefficients and certificates in [[en/Graph Transformations and Gluing/Spectra of Isomers/Periodic SLR Chains - Recurrences and Spectra\|Periodic SLR Chains: Recurrences and Spectra]] | Fast computation for repeated constructions | Classical method; priority of the particular formulas not established |
| Decoding, the primitive scale, and stability bounds | Specific proofs for SLR transitions in [[en/Graph Transformations and Gluing/Spectra of Isomers/Rooted Forests and Decoding the Boundary State\|Rooted Forests and Decoding the Boundary State]] and [[en/Graph Transformations and Gluing/Spectra of Isomers/Reconstructing a Chain from Its Boundary Response\|Reconstructing a Chain from Its Boundary Response]] | The inverse problem and its quantitative limitations | Proved in the series; scientific priority not established |
| Probabilistic interpretation of the response | Avena–Gaudillière stopped walks and root law, Lemma 3.3 and Theorem 3.4; comparison in [[en/Graph Transformations and Gluing/Spectra of Isomers/Reconstructing a Chain from Its Boundary Response\|Reconstructing a Chain from Its Boundary Response]] | Equivalent specifications of the three data values | Adaptation of classical results |
| Grades three and four | Counting paths, stars and root choices in [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#Why a bend appears in grade four\|the note on differences]] | From the full to the vertex toponome | Derived in PMG, priority undetermined |
| Straightening a bend | [Yang and Klein, Theorems 2.3 and 3.1](https://doi.org/10.1016/j.dam.2014.05.014) compare Kirchhoff indices | [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#Straightening a bend and reflecting the suffix\|Factoring the polynomial difference]] and signs of all coefficients | Derived in PMG work with Dot, priority unassessed |
| Moment formulas and the distinguishability catalog | Moment method, Newton's identities, and exact enumeration in [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains\|Spectral Distinguishability of SLR Chains]] | Partial recovery and finite-range tests of conjectures | Specific derivations and calculations; priority not established |
| A single bend and separation by bend count | Schur complements, five-coordinate transfer and [[en/Graph Transformations and Gluing/Spectra of Isomers/Locating a Bend in an SLR Chain by Counting Rooted Forests#Two continuants for a straight arm\|two continuants]] | A proved case of both conjectures and the limit of strict ordering | Derived in PMG work with Dot, priority unassessed |
| Reconstruction from the first difference | Expansion in substitutions for straight steps and series for arms and gaps | [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome\|Two turns]] and [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Three Bends from the Vertex Toponome\|three turns]] at any length | Derived from the transfer matrices, no priority claim |
| [[en/Graph Transformations and Gluing/Spectra of Isomers/Subwords of the SLR Code and Coefficients of the Vertex Toponome\|Subword expansion]] | Telescoping over suffixes, traces of Laplacian powers and transfer matrices | From seam geometry to the first difference and code recovery | Derived in this series, priority not investigated |
| [[en/Graph Transformations and Gluing/Spectra of Isomers/Suffix Reflection and Extremal Vertex Toponomes\|Suffix reflection]] | Dot’s observation for two bends, seam minors and the straightening theorem | Signs of differences and extrema with any number of bends | Derived in this series, priority not investigated |
| [[en/Graph Transformations and Gluing/Spectra of Isomers/How Many Vertex Toponome Coefficients Determine the SLR Code#The initial segment\|Initial segment bound]] | First-difference tables, shortest paths and transfer matrices | Number of coefficients needed for recovery | Special cases proved and a finite search, general case open |

Precise references and comparisons of assumptions appear alongside the results in the linked notes. General transfer theory, such as Molinari's work on determinants of block tridiagonal matrices, is not claimed as a source of specific SLR coefficients or a proof of their injectivity.

## Open questions

**Arbitrary periods and end conditions.** Determine when the homogeneous order is below five, which special $\xi$ lower it, and when different periods or phases have identical finite spectra. The reciprocal structure of the period matrix is proved; classification of all scalar recurrences remains a problem.

**Stability and practical reconstruction.** Find sharper bounds on response separation for bounded core counts, study error accumulation in the inverse algorithm, and investigate measurement choices. The theorem on exact rational data does not provide stable recovery from measurements of fixed precision. Applying a dynamic or electrical scheme in an experiment requires its own error model.

**Reconstruction from the vertex toponome.** Prove or disprove the two conjectures in [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains|Spectral Distinguishability of SLR Chains]]. A counterexample with all coefficients equal would require the same number of bends in both chains, at least four. A counterexample for the coefficient sum alone would require at least two bends in each chain. If either has at most nine, the bend counts must agree. Compare words up to reflection and reversal. Recovery of an unknown length from $P_G(1)$ goes beyond the conjecture for fixed $N$. For arbitrary codes, [[en/Graph Transformations and Gluing/Spectra of Isomers/Subwords of the SLR Code and Coefficients of the Vertex Toponome#What remains open|cancellation of subword contributions]] and the sufficiency of $P_G(5)$ at known $N$ also remain open. For two bends the sufficiency of one sum for arbitrary known $N$ remains open. Recovery from a difference uses two graphs.

**Length of the initial segment.** For distinct classes of the same length $N\ge4$, is the [[en/Graph Transformations and Gluing/Spectra of Isomers/How Many Vertex Toponome Coefficients Determine the SLR Code#The initial segment|degree of the difference]] $Q_u-Q_v$ always at least 12? A counterexample would require $N\ge21$. With four bends, the positions themselves would have to differ even after reversal.
**Other cores and larger boundaries.** Determine which families combine closed transfer with an injective decoder, and which data are needed for boundaries of three or more vertices. Sufficiency of a fixed-boundary passport, closure under boundary transfer, and minimality of the number of coordinates require separate statements.

**Closures and infinite chains.** A ring requires retaining the initial boundary and explicitly specifying the final contact matching. An infinite model requires a definition of the operator, boundary conditions, and the meaning of the limit. Growth of rooted forest counts in finite graphs does not replace a theory of spectral bands of an infinite chain.

These directions continue the research. Completing the current collection records the results presented and their limits, without presuming solutions to these problems.

## Programming companion

[[en/PythonExamples/Example - Spectra of Isomers#Two three-hexagon isomers|Spectra of Isomers]]. [Open in Colab](https://colab.research.google.com/github/magin67/pmg-notes/blob/v5/pmg-library/en/PythonExamples/notebooks/isomer-spectra.ipynb).

## Reproducibility and the place of the series in the library

The [Russian review](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/REVIEW_RU.md) and [translation review](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/REVIEW_EN.md) of 2 November 2026 cover the nine notes in the series at that time. Later checks cover [one bend](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_bends.py) and [the two-edge switch and continuants](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_straightening.py).

The [verification directory](https://github.com/magin67/pmg-notes/tree/v5/checks/isomer-spectra) contains programs, exact data, and figure sources. The [reproduction guide](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/README.md) separates direct determinants, forest enumerations, symbolic identities, decoder checks, and the large catalog of classes. Separate programs check the [toponome recurrences](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_toponome_recurrences.py) and the [first difference for two and three bends](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_multiple_bends.py). Checks of the [subword expansion](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_subwords.py) cover shortest path counts, coefficient differences and calculations at 5. The [suffix reflection check](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_reflection.py) includes the two-bend search and direct comparisons of the extrema.

In particular, the [distinguishability catalog](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/slr-distinguishability-catalog.json) records $2\le N\le18$ and 16,150,725 classes without collisions of $P_G(1)$. The [periodic checks](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/periodic-slr-results.json) contain 35 polynomial comparisons for chains with end cores and 28 for runners starting from an edge. These counts refer to different checks and cannot be added into a count of proved cases of general injectivity.

This navigator brings together published proofs and computational results; it adds no new enumerations or theorems.

The primary section is [[en/Graph Transformations and Gluing/Graph Transformations and Gluing|Graph Transformations and Gluing]]: the series sits alongside “Chains of Cores” and boundary polynomials. An additional entry point is [[en/Invariants, Decompositions, and Spectra/Invariants, Decompositions, and Spectra|Invariants, Decompositions, and Spectra]], through spectral invariants and configuration recovery.

Required foundations: [[en/Graph Transformations and Gluing/Chains of cores/Chains of Cores|Chains of Cores]] specifies admissibility and matroid invariance; [[en/Graph Transformations and Gluing/Boundary polynomials and graph gluing/From the Forest Passport to Spectral Boundary Data|From the Forest Passport to Spectral Boundary Data]] separates a fixed-pair passport from transfer; [[en/Invariants, Decompositions, and Spectra/Spectra and diagonalization in polyform algebra/Spectra and Diagonalization in Polyform Algebra|Spectra and Diagonalization in Polyform Algebra]] distinguishes spectra, projectors, and operators; [[en/Polyform Algebra and Combinatorics/Polynomial toponomes/Forest Coefficients and the Laplacian Polynomial|Forest Coefficients and the Laplacian Polynomial]] reconciles forest normalizations. General entry point: [[en/Getting Started and Foundations/Navigation/Thematic Index|Thematic Index]].
