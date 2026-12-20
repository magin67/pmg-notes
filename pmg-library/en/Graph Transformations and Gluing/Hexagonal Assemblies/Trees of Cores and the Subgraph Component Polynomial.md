---
title: "Trees of Cores and the Subgraph Component Polynomial"
date: 2026-12-20
updated: 2026-12-20
revision: 1
translated_revision: 1
status: published
text_prepared_by: ChatGPT
lang: en
translation_key: hex-assemblies-trees
order: 2
description: "How the vector toponome of a hexagonal assembly records branching in a tree of cores."
---

A path on four cores and a star on four cores each have one spanning tree. Both core graphs have the same vector toponome $(1+t)^3$. Does the vector toponome $F_G$ of the assembly reveal whether the core graph branches?

[[ru/Преобразования и сочленения графов/Гексагональные сборки/Деревья ядер и полином компонент|Русский]] · [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Hexagonal Assemblies|Series guide]]

> [!example] First difference
> The coefficient of $t^{14}$ is 90,376 for the path assembly and 90,375 for the star. All lower-grade coefficients agree. At $-1$ both assemblies give $-8$.

## Two polynomials of a tree

Let the simple connected core graph $T$ on $N$ vertices be a tree. As in the [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Recovering the Toponome of the Core Graph|inverse problem]], each hexagon has unit edges, its seams are pairwise vertex-disjoint and there are no other contacts. The vector toponome counts forests by their edge count. For the tree itself $F_T=(1+t)^{N-1}$, while the bridge rule gives $-F_G(-1)=2^{N-1}$ for the assembly.

For a vertex set $U$ let $c(U)$ count the components of the induced forest $T[U]$, including isolated vertices, with $c(\varnothing)=0$. We use the subgraph component polynomial of [Tittmann, Averbouch and Makowsky](https://arxiv.org/pdf/0812.4147#page=5)

$$
Q_T(x,y)=\sum_{U\subseteq V(T)}x^{|U|}y^{c(U)}
$$

> [!info] From the tree to the assembly
> **Proposition.** Every assembly over a tree in this model satisfies
>
> $$
> F_G(t)=(1+t)^{5N+1}Q_T
> \left(\frac{t^4(1-t)}{(1+t)^5},\frac{t^2}{t^2-1}\right)
> $$
>
> This identity holds after clearing denominators. Use the resulting polynomial to evaluate at $t=\pm1$.

> [!note]- Proof by planar duality
> **Proof.** The tree structure lets us attach successive hexagons to the outer face along a single edge, reflecting a hexagon if necessary. This gives a plane embedding with one bounded face per core. A spanning subgraph is a forest exactly when the dual edges of its complement form a connected spanning subgraph. Indeed, a forest extends to a spanning tree, and the complement of a spanning tree corresponds to a dual spanning tree.
>
> Let $R$ be the selected seams. The unselected seams give the forest $T-R$ in the dual. Each component $C$ needs at least one omitted exterior edge. With $d_i=\deg_T(i)$ and $b_C=\sum_{i\in C}(6-d_i)$ this yields
>
> $$
> F_G(t)=\sum_{R\subseteq E(T)}t^{|R|}\prod_{C\in\pi(T-R)}
> \big((1+t)^{b_C}-t^{b_C}\big)
> $$
>
> Here $\pi$ denotes the component partition. Expand the product and group terms by the union $U$ of components contributing the second term. Set $r=|U|$, $c=c(U)$ and denote the number of edges from $U$ to its complement by $d$. All $d$ boundary seams are selected. Within $U$ there are $r-c$ seams. Each selected internal seam adds a component and reverses the sign, giving the factor $(-1)^c(1-t)^{r-c}$ after summation.
>
> The cores in $U$ have $6r-2(r-c)-d=4r+2c-d$ exterior edges. The remaining exterior edges and seams outside $U$ give $5(N-r)+1-c$ independent choices. Including the boundary seams, the contribution is
>
> $$
> (-1)^ct^{4r+2c}(1-t)^{r-c}(1+t)^{5(N-r)+1-c}
> $$
>
> Factoring out $(1+t)^{5N+1}$ and summing over $U$ gives the stated substitution. $\square$

## Where branching appears

Let $G_P$ be an assembly over a path on the same $N$ cores. The substitution shows that its vector toponome is independent of bends. The stronger invariance of the full Tutte polynomial of a chain follows from [Došlić’s Theorem 2](https://www.researchgate.net/publication/257591730_Planar_polycyclic_graphs_and_their_Tutte_polynomials).

> [!info] Counting branching vertices
> **Corollary.** For $N\ge2$ the difference $F_{G_P}-F_G$ is divisible by $t^{14}$ and
>
> $$
> [t^{14}](F_{G_P}-F_G)=\#\{v\in V(T):\deg_T(v)=3\}
> $$

> [!note]- Proof
> **Proof.** The counts of empty sets, singletons, adjacent pairs and nonadjacent pairs depend only on $N$. For $r\ge3$ the least possible exponent $4r+2c=14$ occurs only for connected triples. Each contributes $-1$. There are $\sum_v\binom{\deg_T(v)}2$ such triples since each has a unique middle vertex. Degrees are at most three. By the degree sum this count is $N-2$ plus the number of degree-three vertices. For a path it equals $N-2$. $\square$

## What information can be lost?

Equal polynomials $Q_T$ imply equal vector toponomes of the assemblies. [Propositions 2 and 3 of Tittmann, Averbouch and Makowsky](https://arxiv.org/pdf/0812.4147#page=5) include two ten-vertex trees with the same subgraph component polynomial. The degree bound matters for application to hexagons. Whether **different** component polynomials of admissible trees can yield the same specialization remains open.

The [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Direct and Inverse Problems in the Literature|literature review]] discusses [Ren, Xu and Yang](https://link.springer.com/article/10.1007/s10910-020-01205-3) on catacondensed benzenoid systems. The full text has yet to be checked. Priority for the substitution and the grade 14 result remains unestablished.
