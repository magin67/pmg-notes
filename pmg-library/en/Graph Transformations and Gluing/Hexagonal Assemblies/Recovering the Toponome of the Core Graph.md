---
title: "Recovering the Toponome of the Core Graph"
date: 2026-12-20
updated: 2026-12-20
revision: 1
translated_revision: 1
status: published
text_prepared_by: ChatGPT
lang: en
translation_key: hex-assemblies-reconstruction
order: 1
description: "Values and derivatives at minus one for trees and core graphs with one, two or three independent cycles."
---

Two assemblies of six hexagons have the same vector toponome value at $-1$. Both give $-648$. Yet the first core graph has nine spanning trees and the second has eight. The first derivative distinguishes them. In fact, given the size, the value and first derivative together solve the problem for every admissible assembly whose core graph has two independent cycles.

[[ru/Преобразования и сочленения графов/Гексагональные сборки/Восстановление топонома графа ядер|Русский]] · [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Hexagonal Assemblies|Series guide]]

> [!info] The inverse problem
> **Given.** The cycle rank of the core graph $H$, the degree of the vector toponome of the assembled graph $G$ and the first few terms of its expansion at $t=-1$.
>
> **Goal.** Recover the vector toponome $F_H$ and in particular the spanning-tree count $\tau(H)$. The layout, bends and closure types are unknown.

| Independent cycles in $H$ | Data needed in addition to the degree | Scope |
|---:|---|---|
| 0 | The degree suffices | All trees of cores |
| 1 | The value $F_G(-1)$ | Unrestricted lengths and attached trees |
| 2 | Value and first derivative | Unrestricted lengths. The proof uses computation |
| 3 | Value and derivatives through order three | Sufficiency verified for $p\le24$. Order two already fails on ten hexagons |
| 3 without twists | Value and first derivative | Sufficiency verified for $p\le24$. The value alone already fails on seven hexagons |

Here $p$ counts **distinct edges of the core graph** lying on at least one cycle. Shared segments count once. The number of bridges is unrestricted.

The mathematical status of a result and its priority are separate questions. The [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Direct and Inverse Problems in the Literature|literature review]] relates this problem to work on the Tutte polynomial, flows and hexagonal complexes. This note gives the main arguments. The appendices give full proofs for two and three independent cycles.

## Two graphs of one assembly

> [!info] Cores and seams
> **Definition.** Let $H$ be a finite simple connected graph. Replace each vertex of $H$ by a hexagon $C_6$. Each edge of $H$ identifies a side of one hexagon with a side of its neighbour. Either endpoint correspondence is allowed. Each seam remains a single unit edge. Seams on each hexagon are pairwise vertex-disjoint. There are no additional contacts. Write $G$ for the resulting graph.

A hexagon has at most three seams, so degrees in $H$ are at most three. This model falls within the class of hexagonal complexes (CCHCs) described by [Anstöter, Bašić, Fowler and Pisanski](https://arxiv.org/pdf/2104.13290#page=7). The graph $H$ retains every intermediate core of a chain. For a plane tree of hexagons $H$ is the inner dual. With holes or twists it is safer to define $H$ directly by seams.

An **untwisted** assembly admits orientations of all hexagons such that the two incident hexagons traverse each common edge in opposite directions. Equivalently, every ring isolated along a simple cycle of $H$ leaves two circuits after its seam edges are deleted. The general class also admits rings leaving one circuit. An embedding in the plane hexagonal lattice implies the first condition and is a stronger requirement.

Write $N=|V(H)|$, $s=|E(H)|$, $n=|V(G)|$ and $m=|E(G)|$, and let $r=s-N+1$ be the cycle rank of $H$. Each seam reduces the vertex count by two and the edge count by one. Thus

$$
n=6N-2s,\qquad m=6N-s,\qquad
\deg F_G=4N+1-2r
$$

For fixed $r$ the degree determines $N$ and $s$. Given the entire $F_G$, we have $n=\deg F_G+1$ and $m=[t]F_G$, hence $N=(2m-n)/6$ and $s=m-n$. Membership in the model is assumed.

## Why evaluate at minus one?

The vector toponome $F_X(t)$ gives each acyclic edge set of $X$ weight $t$ raised to the number of edges in the set. The empty set contributes one. For a connected graph on $v$ vertices the leading coefficient is $\tau(X)$. In standard terminology this is the ordinary forest polynomial, a specialization of the Tutte polynomial $\mathcal T_X$.

$$
F_X(t)=\sum_{A\subseteq E(X),\ A\ \text{forest}}t^{|A|}
=t^{v-1}\mathcal T_X(1+1/t,1)
$$

For an assembly $n$ is even. Define

$$
B=-F_G(-1),\qquad C=mB-F'_G(-1)
$$

Then $B=\mathcal T_G(0,1)$ and $\partial_x\mathcal T_G(0,1)=F'_G(-1)-(n-1)B$. Given the degree, an equivalent question asks whether the constant and linear coefficients of $\mathcal T_G(x,1)$ determine the whole of $\mathcal T_H(x,1)$.

> [!info] Two cancellations
> **Lemma.** For a graph with a bridge the value $F(-1)$ vanishes. Subdividing one edge once changes the sign of $F(-1)$. Also,
>
> $$
> C=-\sum_{e\in E(G)}F_{G-e}(-1)
> $$

> [!note]- Proof
> **Proof.** A bridge can be chosen independently, giving a factor $1+t$. Replace an edge by two edges in series. Incomplete selections have total weight $1+2t$ and the full selection has weight $t^2$. At $-1$ the weights are $-1,1$, the negatives of the former weights $1,-1$. For the last identity, a forest with $j$ edges occurs in the deletion sum $m-j$ times. $\square$

This explains the loss of geometric information at $-1$. A bend changes the two side lengths of a hexagon from $(2,2)$ to $(1,3)$ or $(3,1)$. Only the parity of the total number of subdivisions affects the value. In the derivative calculation, deleting the only edge on a short side can already give a nonzero contribution.

## A tree and a single ring

Cutting along a seam corresponding to a bridge of $H$ gives two parts $X,Y$. Write $B_X=-F_X(-1)$ and $C_X=|E(X)|B_X-F'_X(-1)$, and similarly for $Y$. The gluing rule is

$$
B_G=2B_XB_Y,\qquad
C_G=2C_XB_Y+2B_XC_Y+B_XB_Y
$$

> [!note]- Derivation of the gluing rule
> **Proof.** Let $e$ be the edge used for gluing and set $U_X=F_{X-e}$. Forests of $X-e$ separating the ends of $e$ have total weight $(F_X-U_X)/t$. If the seam is absent, at least one part must separate the ends. If present, both must do so. Eliminating the sums over separating forests gives
>
> $$
> \begin{aligned}
> t^2 F_G={}&(t-1)F_XF_Y+F_XU_Y+F_YU_X\\
> &-(t+1)U_XU_Y
> \end{aligned}
> $$
>
> Before gluing, the ends of $e$ have degree two in each part. Deleting it leaves two pendant edges. Hence $U_X$ and $U_Y$ are divisible by $(1+t)^2$. Evaluate and differentiate once, using $|E(G)|=|E(X)|+|E(Y)|-1$. $\square$

A single hexagon has $B=1$ and $C=0$. Each leaf added doubles $B$. If $H$ is a tree, then

$$
\frac{-F_G(-1)}{2^{N-1}}=1,\qquad
F_H(t)=(1+t)^{N-1},\qquad \tau(H)=1
$$

Different [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Trees of Cores and the Subgraph Component Polynomial|tree assemblies]] can yield different full polynomials $F_G$. For chains of equal length, equality follows from [Došlić’s Theorem 2 on the Tutte polynomial](https://www.researchgate.net/publication/257591730_Planar_polycyclic_graphs_and_their_Tutte_polynomials).

> [!info] Recovering a ring
> **Proposition.** Suppose $H$ has one cycle of length $k$. Set $\varepsilon=1$ for an ordinary closure and $\varepsilon=-1$ for a twisted one. Then
>
> $$
> B=2^{N-k}(3^k-2^k-\varepsilon)
> $$
>
> Given $N$, the number $B$ uniquely determines $k$, $\varepsilon$ and
>
> $$
> F_H(t)=(1+t)^{N-k}\big((1+t)^k-t^k\big),\qquad \tau(H)=k
> $$

> [!note]- Derivation from the flow polynomial
> **Proof.** Remove pendant branches. Suppressing degree-two vertices in the ring gives a prism or a Möbius ladder. Substituting $q=0$ in [Chang and Shrock](https://arxiv.org/abs/cond-mat/0205424), equations (2.6), (4.2), (5.2.5) and (5.2.6), gives $3^k-2^k-\varepsilon$ for $\mathcal T(0,1)$. Subdivisions preserve this value. Restore the $N-k$ leaves one by one using the gluing rule.
>
> For the inverse step put $\Omega=B/2^N$. Then
>
> $$
> 1+\Omega=(3/2)^k(1-\varepsilon/3^k)
> $$
>
> For $k\ge3$ the last factor lies strictly between $\sqrt{2/3}$ and $\sqrt{3/2}$. Thus rounding $\log_{3/2}(1+\Omega)$ gives $k$. The original equality fixes the sign. Testing the candidates $3\le k\le N$ allows the computation to use integers throughout. A forest of the ring excludes only the simultaneous selection of all $k$ edges. $\square$

## Two independent cycles

Pruning leaves from $H$ leaves exactly two vertices of degree three. Indeed, the sum of $d(v)-2$ is two, and all remaining degrees are two or three. Replacing each intervening path by one edge gives one of two multigraphs, either two loops joined by an edge or three parallel edges.

Denote the two ring lengths in the first case by $a,b$ and the three path lengths in the second by $a,b,c$. The graph $\Theta$ has three simple cycles. Each pair of paths gives a cycle, and the symmetric difference of two cycles is the third. Hence only two are independent.

> [!info] Main result
> **Computer-assisted theorem.** If $r=2$, the triple
>
> $$
> \big(\deg F_G,\ F_G(-1),\ F'_G(-1)\big)
> $$
>
> determines the type of the cyclic part of $H$, the unordered lengths of the two rings or three paths and the total number of bridges $h$. Thus it recovers $F_H$ and $\tau(H)$. Both lengths and bridge counts are unrestricted. Twisted closures are allowed.

Let $U_j=(1+t)^j-t^j$. For two rings joined by a path,

$$
F_H=(1+t)^h U_a U_b,\qquad \tau(H)=ab
$$

For $\Theta$ with $L=a+b+c$ the full selection of any two paths is forbidden. Inclusion-exclusion gives

$$
\begin{aligned}
F_H=(1+t)^h\big[&(1+t)^L-t^{a+b}(1+t)^c-t^{a+c}(1+t)^b\\
&-t^{b+c}(1+t)^a+2t^L\big],\\
\tau(H)&=ab+ac+bc
\end{aligned}
$$

Direct formulas for Tutte polynomials of graphs of these types appear in [Yarahmadi and Mir, Theorems 2.4 and 2.6](https://dergipark.org.tr/en/download/article-file/970526). The inverse step requires finding the lengths from data on $G$.

> [!note]- Proof outline and the role of computation
> **Proof outline.** Normalize $B$ by the factor $2^{-s}$. Bridges drop out. For rings of lengths $a,b$ with parameters $e,d$ this leaves
>
> $$
> \frac{(3^a-2^a-e)(3^b-2^b-d)}{2^{a+b}}
> $$
>
> For three paths, summing over four states of each path gives a second explicit expression. Two sources of ambiguity arise.
>
> 1. Rings of lengths $a,b$ have the same normalized value as $\Theta$ with lengths $1,a-1,b-1$ and appropriate signs. Subtracting the common contribution to $C$ and removing powers of two gives different residues modulo 3.
> 2. Once these pairs are identified, two distinct triples $(1,2,4)$ and $(2,2,3)$ remain with specific signs. Both give $B/2^s=2348/2^7$. Their sets of possible $C$ are disjoint.
>
> The [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Separating the Lengths|arithmetic lemma on length separation]] proves that this list is exhaustive. It combines bounds for unrestricted lengths with finite checks. The [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Reconstruction and the First Derivative|combinatorial argument]] provides the weight table, sign conventions and resolution of both coincidences. A [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Checking the Proof|second check]] separates lengths differently and expresses the derivative by shortening paths. $\square$

### Why the value alone falls short

In the first graph a bridge joins two triangles. In the second the triangles share an edge and each of the two vertices outside the common edge has a leaf attached. The diagram shows the core graphs. Each vertex stands for one hexagon.

```mermaid
graph LR
    subgraph D["Two rings joined by a bridge"]
        d0((0)) --- d1((1)) --- d2((2)) --- d0
        d2 --- d3((3))
        d3 --- d4((4)) --- d5((5)) --- d3
    end
    subgraph Q["Three paths with two leaves"]
        q0((0)) --- q1((1))
        q0 --- q2((2)) --- q1
        q0 --- q3((3)) --- q1
        q2 --- q4((4))
        q3 --- q5((5))
    end
```

The intermediate hexagons in the first example are straight. In the second, the two hexagons on paths of length two are bent after detaching the leaves. The [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Reconstruction and the First Derivative|assembly specifications]] fix closure types and endpoint correspondences.

| Quantity | Two rings | Three paths |
|---|---:|---:|
| $\deg F_G$ | 21 | 21 |
| $F_G(-1)$ | $-648$ | $-648$ |
| $F'_G(-1)$ | 17 172 | 15 920 |
| $\tau(H)$ | 9 | 8 |

The difference $F_{H_D}-F_{H_\Theta}$ is $t^4(1+t)$. Even the leading coefficient alone cannot be recovered from the size and value at $-1$.

## Three independent cycles

A natural extension would add the second derivative. An obstruction arises even within a single type of core graph. Let a bridge join $\Theta$ to a separate ring. The first graph has path lengths $1,2,3$ and ring length 5. The second has path lengths $1,2,4$ and ring length 4.

> [!example] Ten hexagons
> For the [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Three Cycles - A Counterexample on Ten Hexagons|explicit gluings A and B]] the degree is 35 and the following data agree.
>
> $$
> \begin{aligned}
> F_G(-1)&=-244\,224,\\
> F'_G(-1)&=10\,166\,048,\\
> F''_G(-1)&=-412\,220\,560
> \end{aligned}
> $$
>
> Yet $F_{H_B}-F_{H_A}=t^5(1+t)^4$. The core graphs have spanning-tree counts $11\cdot5=55$ and $14\cdot4=56$. The third derivatives differ by $347\,064$. Each assembly contains a twisted ring.

> [!info] A family of counterexamples
> **Proposition.** For every $N\ge10$ there are two admissible rank-three assemblies with identical data through the second derivative and different spanning-tree counts of the core graphs.

> [!note]- Proof
> **Proof.** Insert a hexagon with opposite seams between the parts joined along a bridge of the core graph. The gluing rule for $u=1+t$ gives
>
> $$
> F_{G'}\equiv t^4(1-t)F_G\pmod{u^4}
> $$
>
> The [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Three Cycles - A Counterexample on Ten Hexagons|derivation of the insertion formula]] uses divisibility of $U_X,U_Y$ by $u^2$. After equally many insertions the difference of the assembly polynomials remains divisible by $u^3$. Every new bridge is mandatory in a spanning tree of either core graph. The counts remain 55 and 56. $\square$

Minimality at ten cores follows from a [finite check of smaller sizes](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/check_rank3_minimum.py). The existence proof for the family is independent of this check.

> [!info] Range of sufficiency
> **Computer-assisted result.** Among rank-three assemblies with $p\le24$ the smallest sufficient derivative order, starting with the value and taking consecutive derivatives, is 3. In the untwisted subclass with the same bound it is 1. The degree is known in both cases.

For $N\le22$ the condition $p\le24$ holds automatically. For larger assemblies both core graphs being compared must satisfy it. In the untwisted case a [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Three Cycles - How Many Derivatives Suffice|pair on seven hexagons]] gives the lower bound with common value $-20\,682$ and core spanning-tree counts 40 and 44.

The following observation enables a finite check. Removing all bridges of $H$ leaves cyclic components and isolated cores. Fix the components and the bridge attachment sites. After accounting for the bridge count, the contribution of branching outside the cyclic components through degree three in $u$ is the factor

$$
1+\frac{b}{8}u^3,
$$

where $b$ counts vertices of $H$ incident with three bridges. Each such core adds the same correction. Comparing cubic coefficients modulo this correction accounts for trees of arbitrary size. The [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Three Cycles - How Many Derivatives Suffice|full formula and checks of both bounds]] specify the normalization and enumeration.

## What has been recovered?

Forest data from the assembly determine an invariant of the core graph. They may leave the positions of individual hexagons ambiguous. Even among trees every graph of the same size has the same $F_H$. Cycles can reveal more, down to individual path lengths at rank two, although attachment sites of trees are irrelevant to computing $F_H$.

At rank three with unrestricted $p$, sufficiency of the third derivative together with the preceding data remains open in the general class. Without twists the same question remains open for the first or second derivative. The ten-hexagon example does not settle reconstruction from the entire assembly polynomial, since the two full $F_G$ differ.

## Appendices

- [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Reconstruction and the First Derivative|Reconstruction with two independent cycles]] · [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Separating the Lengths|Separating the lengths]] · [Reconstruction algorithm](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/recover_bicyclic.py).
- [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Checking the Proof|Checking the two-cycle proof]] · [Separate implementation](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/audit_bicyclic.py) · [Comparison of calculations](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/audit_bicyclic_compare.py).
- [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Three Cycles - A Counterexample on Ten Hexagons|Counterexample and arbitrary extensions]] · [Checking gluings and polynomials](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/verify_three_cycles.py).
- [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Three Cycles - How Many Derivatives Suffice|Checking derivative sufficiency]] · [Comparison program](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/check_rank3_derivatives.py).
- [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Direct and Inverse Problems in the Literature|Sources, known results and priority]].
