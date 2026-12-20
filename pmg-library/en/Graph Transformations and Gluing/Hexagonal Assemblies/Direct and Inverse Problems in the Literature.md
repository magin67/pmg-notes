---
title: "Direct and Inverse Problems in the Literature"
date: 2026-12-20
updated: 2026-12-20
revision: 1
translated_revision: 1
status: published
text_prepared_by: ChatGPT
lang: en
translation_key: hex-assemblies-literature
order: 8
description: "Comparing known Tutte and flow polynomial formulas with the inverse problem for core graphs."
---

What data on the core graph $H$ can one extract from a single vector toponome $F_G$ of the assembled graph? The works located cover gluing models, chain invariance, direct ring formulas and polynomial computations for given core graphs. The main subject of comparison is **the inverse theorem for two independent cycles together with the counterexample for three**. No exact counterpart was found in the sources examined.

[[ru/Преобразования и сочленения графов/Гексагональные сборки/Прямые и обратные задачи в литературе|Русский]] · [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Hexagonal Assemblies|Series guide]]

[[en/Graph Transformations and Gluing/Hexagonal Assemblies/Recovering the Toponome of the Core Graph|Mathematical overview]] · [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Trees of Cores and the Subgraph Component Polynomial|Trees and the component polynomial]]

> [!note] Scope of the assessment
> The assessment assumes unit edges, a simple connected $H$, disjoint seams on each hexagon and no additional contacts. The polynomial counts all forests by edge count, including the empty forest. The vertex toponome $\det(I+tL_G)$ and recovery of SLR words form a separate problem. Failure to find a counterpart does not establish priority. The mathematical verification status is given separately from the literature assessment.

## What was compared

Denote the Tutte polynomial of $G$ by $\mathcal T_G(x,y)$. With $n=|V(G)|$ and connected $G$,

$$
F_G(t)=t^{n-1}\mathcal T_G(1+1/t,1)
$$

Our assemblies have even $n$. Hence

$$
-F_G(-1)=\mathcal T_G(0,1),\qquad
F'_G(-1)=(n-1)\mathcal T_G(0,1)+\partial_x\mathcal T_G(0,1)
$$

For known $n$ we can therefore ask the question in standard terminology. Do the low-degree coefficients of $\mathcal T_G(x,1)$ determine the polynomial $\mathcal T_H(x,1)$ of **another graph**? The conversion between derivatives and coefficients is invertible at every order because $1+1/t$ has a simple zero at $-1$. Equivalently, one can use the final entries of the $h$-vector of the independence complex of the graphic matroid. For the connection with internal activity see [Klivans, p. 68](https://www.dam.brown.edu/people/cklivans/Chip-Firing.pdf#page=78).

Flow polynomials are also useful at $-1$. The differentiation coordinate matters. The flow polynomial uses the slice $x=0$ of the Tutte polynomial, while the forest polynomial uses $y=1$. Their intersection gives a common value. A derivative along either slice alone does not supply the derivative along the other.

## Assessment of individual results

| Statement in this series | Findings | Role in the series |
|---|---|---|
| Hexagons, bends and twisted seams | Already described in the broader CCHC class [1] | Model with additional restrictions |
| Independence of $F_G$ from bends in an open chain | Došlić [2] proves the stronger equality of full Tutte polynomials. Dobrynin and Vesnin [3] explain it by 2-isomorphism | Known starting point |
| For a tree $-F_G(-1)=2^{N-1}$ | Direct consequence of planar duality and colouring the cone over a tree | Short lemma |
| Tree component polynomial formula and recovery of the branching count | The polynomial itself and equal-polynomial trees are known [7]. The specific substitution and grade 14 were not located in the works examined | Additional consequence. Comparison with the full text of [4] is pending |
| Value for ordinary and twisted rings | Exact specialization of Chang and Shrock [5] | Specialization at zero |
| Size and one value determine the length of a ring with attachments | No explicit inverse statement found. After [5] and the bridge rule, rounding suffices | Introductory theorem |
| Classification at low rank and computation of $F_H$ from lengths | Yarahmadi and Mir [6] give related direct formulas for the core graphs themselves | Direct count from lengths |
| Degree, value and first derivative recover $F_H$ at rank 2 for unrestricted lengths | No direct counterpart found. The main step excludes coincidences with different lengths and unknown gluings | Main theorem. The [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Checking the Proof\|internal review]] confirmed length separation |
| Rank 3. The second derivative fails. The minimal pair on ten hexagons gives 55 and 56 and extends to every $N\ge10$ | No exact counterpart found. The explicit pair, extension proof and computational minimality are logically separable | Main negative result |
| Rank 3. Up to 24 edges on cycles the sharp order is 3 in general and 1 without twists | No counterpart found. The positive statements depend on finite enumeration and a formula for arbitrary trees | Computation with reproducible supporting code |
| Gluing and the branching correction | The general splitting technique is known [8]. The specific reduction through order three with correction $1+ru^3/8$ was not found in the works examined | Lemma enabling a finite check for unrestricted bridge count |

## Model and direct calculations

**Hexagonal complexes.** In [1] no side belongs to more than two hexagons and no adjacent sides of the same hexagon can both be seams. The authors encode branches, straight segments and bends, and distinguish orientable and nonorientable complexes. Their *blueprint graph* suppresses intermediate degree-two hexagons. Here those hexagons remain vertices of $H$. Path lengths matter. Among other topics [1] studies perfect matchings.

**Chains and trees.** Theorem 2 of [2] establishes equality of Tutte polynomials for uniform polygonal chains of the same length. Pages 847–848 of [3] explain this by preservation of the cycle matroid. Thus independence of the vector toponome from bends has a direct precedent. For an arbitrary catacondensed benzenoid system [4] computes its Tutte polynomial and spanning-tree count. Only the abstract and bibliography were available, so overlap with specific tree formulas remains possible.

For a tree of gluings start with one hexagon and attach leaves in the outer face. Simplifying parallel edges in the plane dual gives the tree $H$ plus one vertex adjacent to every vertex of the tree. Its chromatic polynomial is $q(q-1)(q-2)^{N-1}$. Dividing by $q$ gives the flow polynomial of the original assembly. Its absolute value at zero is $2^{N-1}$. This explains the assessment of the tree normalization.

**Rings.** Suppressing degree-two vertices leaves a prism or a Möbius ladder. Denote the flow polynomial of [5] by $\Phi$. At $q=0$, equations (2.6), (4.2), (5.2.5) and (5.2.6) of the arXiv version give

$$
\Phi(0)=(-2)^k-(-3)^k+\varepsilon(-1)^k,\qquad
\varepsilon=1\ \text{or}\ -1
$$

Here $+1$ corresponds to the ordinary ring. The ladder has cycle rank $k+1$, so $\mathcal T_G(0,1)=3^k-2^k-\varepsilon$ for a ring without attachments. Subdivision preserves the flow polynomial. Attachments are handled separately. The inverse step finds $k$ by rounding a logarithm.

## The distinction in the inverse problem

The title of [6] is especially close. The authors start from a bicyclic or tricyclic graph and compute its own Tutte polynomial. Theorems 2.4 and 2.6 and Corollary 2.7 cover separate cycles, cycles sharing a path and overlapping cycles combined with a separate ring. These results clarify **what** to recover once the lengths are known.

Our problem requires finding the lengths themselves. With six hexagons two distinct core graphs give the same $F_G(-1)=-648$. In one case $H$ has nine spanning trees and in the other eight. The first derivatives differ. The general theorem must rule out any remaining coincidences with different $F_H$ at arbitrary lengths after including the first derivative. This is the main difficulty.

Paper [8] derives splitting formulas for the Tutte polynomial along shared vertices, including at $y=1$. For a seam we can keep the shared edge in one part and delete it from the other. The boundary then has two vertices. The two-state rule follows naturally from such a splitting. This series uses the subsequent cancellation in the expansion at $t=-1$ and its application to arbitrarily many bridges.

The term *spanning tree of a dualist* has another use. In [9] a spanning tree of the dual graph encodes polycycles. This accounts for some keyword matches. A result comparable to ours needs both input data from $G$ and recovery of an invariant of $H$.

## Limits of the conclusions

1. Given rank 2 and the size, only the constant and linear coefficients of $\mathcal T_G(x,1)$ are needed.
2. At rank 3 a counterexample disproves sufficiency of the second derivative. Minimality at ten cores is established separately.
3. The sharp orders for a bounded cyclic part use a computer-assisted proof. The number 24 refers to distinct edges of $H$ lying on cycles. The number of bridges is arbitrary.
4. A separate program rechecked the bounds and coverage of all lengths in the [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Separating the Lengths|arithmetic lemma]]. External review and comparison with papers available only in abstract form would help assess reliability and priority. The bound for linear forms comes from [E. M. Matveev, 2000](https://doi.org/10.1070/IM2000v064n06ABEH000314). The inequality used in the appendix appears in [Theorem 1 of this paper](https://link.springer.com/article/10.1007/s00025-024-02156-w). The review also checked [Theorem 9.4 of Bugeaud, Mignotte and Siksek](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=16).

The precise statement at rank two is that the degree, value and first derivative at $-1$ determine the vector toponome of the core graph in the specified model. Claims of priority, applicability to all graphs made of hexagons or recovery of the core graph itself are unwarranted.

## Sources and scope of the search

The search of 20 December 2026 covered SciSpace, arXiv, journal pages, available full texts and bibliographies. Search terms included *catacondensed chemical hexagonal complexes*, *blueprint graph*, *inner dual*, *dualist*, *Tutte polynomials of benzenoid systems*, *polygonal chains*, *forest polynomial*, *matroid h-vector*, *flow polynomial*, *cyclic and Möbius strips*, *bicyclic and tricyclic graphs*, *reconstruction* and *subgraph component polynomial*. Only results with comparable assumptions, input and conclusion counted as direct matches. This is a targeted review. Index coverage, full-text availability and differences in terminology limit negative conclusions.

1. C. S. Anstöter, N. Bašić, P. W. Fowler, T. Pisanski (2020). [Catacondensed Chemical Hexagonal Complexes. A Natural Generalisation of Benzenoids](https://arxiv.org/pdf/2104.13290#page=7). *Croatica Chemica Acta* 93, 289-301. Conditions (S1), (S2), (S6), (S8), Figures 4–6 and Theorem 1. [SciSpace](https://scispace.com/papers/catacondensed-chemical-hexagonal-complexes-a-natural-2aa7jeblwb).
2. T. Došlić (2013). [Planar polycyclic graphs and their Tutte polynomials](https://www.researchgate.net/publication/257591730_Planar_polycyclic_graphs_and_their_Tutte_polynomials). *Journal of Mathematical Chemistry* 51, 1599-1607. Section 3, Theorem 2. The statement and proof were checked. [Publisher](https://doi.org/10.1007/s10910-013-0167-2).
3. A. A. Dobrynin, A. Yu. Vesnin (2014). [On Deletion-Contraction Polynomials for Polycyclic Chains](https://match.pmf.kg.ac.rs/electronic_versions/Match72/n3/match72n3_845-864.pdf#page=3). *MATCH Communications in Mathematical and in Computer Chemistry* 72, 845-864. Pages 847–848, Corollaries 4–6. Authors checked against the title page. [SciSpace](https://scispace.com/papers/on-deletion-contraction-polynomials-for-polycyclic-chains-1twlc1y6at).
4. H. Ren, D. Xu, W. Yang (2021). [The Tutte polynomials of catacondensed benzenoid systems](https://link.springer.com/article/10.1007/s10910-020-01205-3). *Journal of Mathematical Chemistry* 59, 529-541. Abstract and bibliography only. The full text was not checked. [SciSpace](https://scispace.com/papers/the-tutte-polynomials-of-catacondensed-benzenoid-systems-vp2v00frjt).
5. S.-C. Chang, R. Shrock (2003). [Flow Polynomials and Their Asymptotic Limits for Lattice Strip Graphs](https://arxiv.org/abs/cond-mat/0205424). *Journal of Statistical Physics* 112, 815-879. Sections 2, 4 and 5.2 and examples in Section 19.1 of the arXiv version were checked. [Journal record](https://researchconnect.stonybrook.edu/en/publications/flow-polynomials-and-their-asymptotic-limits-for-lattice-strip-gr/) · [SciSpace](https://scispace.com/papers/flow-polynomials-and-their-asymptotic-limits-for-lattice-jh1mf0uru7).
6. Z. Yarahmadi, S. Mir (2020). [A classification for bicyclic and tricyclic graphs with respect to Tutte polynomial](https://dergipark.org.tr/en/download/article-file/970526). *Hacettepe Journal of Mathematics and Statistics* 49, 1649-1659. The problem statement, Section 2 and conclusions were checked. [Journal page](https://dergipark.org.tr/en/pub/hujms/article/537824).
7. P. Tittmann, I. Averbouch, J. A. Makowsky (2011). [The enumeration of vertex induced subgraphs with respect to the number of components](https://arxiv.org/pdf/0812.4147#page=5). *European Journal of Combinatorics* 32, 954-974. Definition of $Q$ and Propositions 2–3 of the arXiv version on trees up to ten vertices. [SciSpace](https://scispace.com/papers/the-enumeration-of-vertex-induced-subgraphs-with-respect-to-e0n5wqsnn6).
8. J. M. Burgos (2018). [Singularities in Negami's splitting formula for the Tutte polynomial](https://arxiv.org/pdf/1605.05499#page=11). *Discrete Applied Mathematics* 237, 65-74. Equation (2), Theorem 4.2 and the matrix for two shared vertices in the arXiv version. [SciSpace](https://scispace.com/papers/singularities-in-negami-s-splitting-formula-for-the-tutte-3end32e8dj).
9. S. Nikolić, N. Trinajstić, J. V. Knop (1990). [On the concept of the weighted spanning tree of dualist](https://scispace.com/papers/on-the-concept-of-the-weighted-spanning-tree-of-dualist-30jdefjsji). *Journal of Mathematical Chemistry*. Compared the abstract on encoding and enumerating polycycles.

Additional direct problems checked in abstracts include [Fath-Tabar, Gholam-Rezaei and Ashrafi, 2012, On the Tutte polynomial of benzenoid chains](https://scispace.com/papers/on-the-tutte-polynomial-of-benzenoid-chains-1u4zha3hbl) and [Gong, Jin and Zhang, 2016, Tutte polynomials for benzenoid systems with one branched hexagon](https://scispace.com/papers/tutte-polynomials-for-benzenoid-systems-with-one-branched-41482zeu73). A later [paper on pericondensed hexagonal systems, 2026](https://www.sciencedirect.com/science/article/abs/pii/S0166218X25007632) considers a different contact model.
