---
title: Computing a Rooted Spanning-Tree Potential from a Digraph Polyform
date: 2026-11-21
updated: 2026-12-19
revision: 3
translated_revision: 3
status: published
text_prepared_by: ChatGPT
lang: en
translation_key: rooted-potential-from-digraph-polyform
order: 2
description: Vertex forms, the nine spanning trees on three vertices, principal minors and the criterion for a zero rooted potential.
---

How do we extract one number from the polyform once a root is chosen? Take vertex $b$ in the digraph on $a,b,c$ with two opposite arcs per pair. The arcs $b\to a$ and $a\to c$ weigh 2 and the remaining four weigh 1. Its highest grade is

$$
M_2=[5\,b\wedge c+4\,c\wedge a+7\,a\wedge b,\,(abc)]
$$

Here $(abc)=a\wedge b+b\wedge c+c\wedge a$. The [[en/Directed Graphs/Digraph Polyforms/How Arcs Form the Polyform of a Digraph#The result for six arcs|forest expansion for six arcs]] gives $M_2$. We now extract the spanning-tree potential of the chosen vertex.

## What the vertex form selects

The quadratic form of $b$ is $[b]^2=[b,b]$. Take exterior products separately in each argument. On the left, two terms vanish because they repeat $b$, leaving $4\,c\wedge a\wedge b$. On the right, $(abc)\wedge b=c\wedge a\wedge b$ for the same reason. The cyclic permutation from $c,a,b$ to $a,b,c$ has positive sign. Thus

$$
M_2[b]^2
=4[c\wedge a\wedge b,\,(abc)\wedge b]
=4[a\wedge b\wedge c]^2
$$

The coefficient of the full simplex form is $4$, the potential $\tau_b$. Multiplication by $[a]^2$ selects $5\,b\wedge c$ in the first argument, and multiplication by $[c]^2$ selects $7\,a\wedge b$. Hence $(\tau_a,\tau_b,\tau_c)=(5,4,7)$.

The vertex's own form $[b]^2$ extracts its potential. In the product with $M=e+L+M_2$, the terms $e[b]^2$ and $L[b]^2$ have grades 1 and 2. The required number appears in grade 3 of $M[b]^2$.

## Why only trees toward the chosen root remain

![Nine spanning trees, three for each root](./images/rooted-trees-en.svg)

*Fig. 1. In each row the filled vertex is the root. Arrows point toward it. Each arrow carries its weight and the number below each tree is the product of its two arc weights.*

Read the middle row from left to right. In $a\to b\leftarrow c$ both arcs lead directly to $b$ and the weight is $1\cdot1=1$. In $c\to a\to b$ the path from $c$ goes through $a$ and again weighs $1\cdot1=1$. The tree $a\to c\to b$ uses the arc $a\to c$ of weight 2. The middle row gives $1+1+2=4$, the top row $2+2+1=5$ and the bottom row $1+2+4=7$.

Every middle-row tree has tails $a$ and $c$. Only its root $b$ is absent from the left exterior product. In each of the other six trees an arc leaves $b$. Its left argument already contains $b$, so multiplication by $[b]^2$ gives zero.

## The rule for a general digraph

Let $a_1,\ldots,a_n$ be the vertex basis of a finite loopless digraph, $n\ge2$. An arc $i\to j$ has weight $f_{ij}\ge0$. Trees use positive-weight arcs. In the outgoing Laplacian $\mathbf L$, rows correspond to arc tails. Its entries are $L_{ii}=\sum_j f_{ij}$ and $L_{ij}=-f_{ij}$ for $i\ne j$. Write $L$ for the Laplacian form and $M=\exp L$ for its exponential.

> [!info] Extracting a rooted potential
> **Proposition.** For any vertex $a_r$ the component of grade $n$ is
>
> $$
> (M[a_r]^2)_n=M_{n-1}[a_r]^2
> =\tau_r[a_1\wedge\cdots\wedge a_n]^2
> $$
>
> The potential $\tau_r$ is the total weight of the spanning trees directed toward $a_r$. It also equals the principal minor
>
> $$
> \tau_r=\det\mathbf L_{\widehat r,\widehat r}
> $$
>
> The notation $\widehat r$ denotes deletion of the row and column of $a_r$.

> [!note]- Why each tree has a positive sign
> **Proof.** In the forest expansion each term of $M_{n-1}$ represents a spanning tree. If its root differs from $a_r$, an arc leaves $a_r$ and multiplication by $[a_r]^2$ repeats that vertex on the left. [[en/Directed Graphs/Digraph Polyforms/How Arcs Form the Polyform of a Digraph#Which sets of arcs survive|Which sets of arcs survive]]
>
> For a tree rooted at $a_r$, order its vertices by decreasing tree distance from the root, placing the root last. The parent $a_j$ of each nonroot $a_i$ occurs later. On the left list all tails in order and append $a_r$. On the right take $a_i-a_j$ for each tail and append $a_r$. Replacing each nonroot $a_i$ by $a_i-a_j$ gives a triangular change of basis with ones on the diagonal, so the two full exterior products agree. Returning to the order $a_1,\ldots,a_n$ gives the same sign on each side. Their product is $+1$, leaving precisely the product of the arc weights. $\square$

> [!note]- Why the coefficient is a principal minor
> **Proof.** Group arcs by tail and set $v_i=\sum_jL_{ij}a_j$. Then $L=\sum_i[a_i,v_i]$. The row forms commute and their squares vanish, giving $M=\prod_i(e+[a_i,v_i])$.
>
> Multiplying $M_{n-1}$ by $[a_r]^2$ retains only the product of the rows with $i\ne r$. On the left this appends the missing vertex $a_r$. On the right expand the exterior product of the vectors $v_i$ with $i\ne r$. By multilinearity and alternation the coefficient of the product of the vertices with those same indices is the determinant obtained by deleting row and column $r$. Moving the appended $a_r$ to position $r$ gives the same sign on both sides, so the coefficient is precisely the principal minor. $\square$

To check Fig. 1 for root $b$, delete the second row and column in vertex order $a,b,c$. The remaining rows and columns correspond to $a,c$.

$$
\mathbf L=
\begin{pmatrix}
3&-1&-2\\
-2&3&-1\\
-1&-1&2
\end{pmatrix},
\qquad
\tau_b=\begin{vmatrix}3&-2\\-1&2\end{vmatrix}
=3\cdot2-2=4
$$

What happens when we add $t$ to the weight of $a\to b$? No arc leaves $a$ in a tree rooted at $a$. The first two trees in the middle row contain $a\to b$, and the other arc in each tree has weight $1$. In the bottom row only $a\to b\to c$ contains it, and $b\to c$ has weight $1$. The potentials therefore become $(5,4+2t,7+t)$ for $1+t\ge0$.

## When a rooted potential vanishes

> [!info] Reachability criterion
> **Corollary.** For nonnegative weights, $\tau_r>0$ exactly when every vertex can reach $a_r$ along positive-weight arcs. If any vertex lacks such a path, then $\tau_r=0$.

> [!note]- Constructing a tree from paths
> **Proof.** A tree directed toward $a_r$ supplies a path from every vertex. Conversely, when all vertices can reach $a_r$, select at each nonroot the first arc of a shortest path to the root, counting arcs. Each step reduces the distance by one. No cycle is possible and every selected path reaches $a_r$. This spanning tree has positive weight. Since all the other weights are nonnegative, it follows that $\tau_r>0$. $\square$

![A directed path with rooted potentials 0, 0 and 1](./images/directed-chain-en.svg)

*Fig. 2. Both unit arcs point along the path toward $c$. Together they form its only spanning tree.*

Consider $b$ as a possible root. From $a$ one can reach $b$ in one step, but there is no path from $c$ to $b$. The top component of the path polyform is $M_2=[a\wedge b,(abc)]$. Multiplication by $[a]^2$ or $[b]^2$ gives zero on the left, while $[c]^2$ gives $[a\wedge b\wedge c]^2$. Thus $(\tau_a,\tau_b,\tau_c)=(0,0,1)$.

Does zero potential identify a pure source? The first grade $M_1=L$ distinguishes local vertex types. A pure source has an outgoing arc and a zero off-diagonal column. A pure sink has an incoming arc and a zero row. An isolated vertex has both a zero row and a zero column. Here $b$ has zero potential even though it receives an arc from $a$ and sends one to $c$. The value of $\tau_b$ alone cannot identify a source. In a graph with at least two vertices a pure source always has zero potential because no arc enters it. A pure sink has positive potential precisely when every vertex can reach it.

## Why all roots agree in a connected balanced graph

Balance means that incoming and outgoing weights agree at each vertex. If the positive-weight graph is connected after directions are forgotten, balance makes it strongly connected. Every root then has positive potential. The rooted potentials form a left null vector of the outgoing Laplacian, so $\mathbf L^{\mathsf T}\boldsymbol\tau=0$. A positive principal minor of order $n-1$ and zero row sums give $\operatorname{rank}\mathbf L=n-1$. Thus the kernel of $\mathbf L^{\mathsf T}$ is one-dimensional, and balance gives $\mathbf L^{\mathsf T}\mathbf1=0$. Hence all $\tau_r$ equal one common spanning-tree coefficient. [[en/Directed Graphs/Balanced graphs/Balanced Graphs and Spanning-Tree Potentials#A balance criterion using spanning-tree potentials|A balance criterion using spanning-tree potentials]]

In the unit cycle $a\to b\to c\to a$, exactly one tree of weight 1 leads to each root. The vertex forms $[a]^2,[b]^2,[c]^2$ select different trees with the same coefficient. This gives the unit normalization used to compare the arc and resistance forms. [[en/Directed Graphs/Digraph Polyforms/The Arc Form and the One-Way Resistance Form|The Arc Form and the One-Way Resistance Form]]

[[ru/Направленные графы/Полиформы орграфов/Как вычислить остовной потенциал вершины по полиформе орграфа|Русский]]
