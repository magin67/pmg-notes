---
title: "Laplacian, Green Matrix, and Effective Resistance Matrix: Mutual Transformations"
date: 2026-10-04
updated: 2026-12-12
revision: 9
translated_revision: 10
status: draft
text_prepared_by: ChatGPT
translation_key: laplacian-green-resistance-matrices
lang: en
description: Forward and inverse transformations between the Laplacian, Green matrix, and effective resistance matrix. Centering and reconstruction of a network from effective resistances.
order: "4"
aliases:
  - "en/Introduction/Laplacian, Green Matrix, and Effective Resistance Matrix"
---

The coupling strengths of a graph determine its effective resistances. The reverse calculation is also possible: all pairwise resistances determine the coupling strengths and reveal which edges are absent. We first recover the Green matrix $\mathrm{Gr}$ from the resistance matrix $R$, then recover the Laplacian as $L=\mathrm{Gr}^+$.

[[ru/Начало работы и основания/Введение/Лапласиан, матрица Грина и резистивная матрица - взаимные переходы|Русский]]

We consider a finite connected undirected graph without loops on $n\ge2$ vertices, with positive coupling strengths on its edges. The matrices $L$, $\mathrm{Gr}$, and $R$ are defined in [[Effective Resistance and Graph Geometry]]. Here we derive the inverse transformations and collect the formulas in a table.

## The centering matrix

Translating all points by the same vector preserves distances but changes their position vectors. To recover their inner products uniquely from distances, choose the centroid as the origin. This requires centering: subtracting the mean.

Let $\mathbf1$ denote a list of $n$ ones and $I$ the identity matrix. Lists of numbers whose sum is zero form the subspace

$$
H=\mathbf1^\perp=\left\{x\in\mathbb R^n:\sum_i x_i=0\right\}
$$

> [!info] The centering matrix
> **Definition.** The matrix
>
> $$
> J=I-\frac1n\mathbf1\mathbf1^{\mathsf T}
> $$
>
> is called the centering matrix. It subtracts the mean from each entry of a list:
>
> $$
> Jx=x-\bar x\mathbf1,\qquad \bar x=\frac1n\sum_i x_i
> $$

In the [[Laplacian - graph, electrical network and quadratic form|electrical network equation]], $J$ denoted the column vector of external currents. In this note and in the matrix transformation formulas, $J$ denotes the centering matrix; external current vectors do not occur in these formulas.

For $x\in H$, we have $Jx=x$, while $J\mathbf1=0$. Moreover,

$$
J^{\mathsf T}=J,\qquad J^2=J
$$

Thus $J$ is the orthogonal projector onto $H$ with respect to the usual inner product on $\mathbb R^n$.

If a matrix $A$ has zero row and column sums, then

$$
JA=AJ=A
$$

This follows by substituting the definition of $J$ and using $A\mathbf1=0$ and $\mathbf1^{\mathsf T}A=0$. Hence $J$ acts as the identity for such matrices.

> [!note] Centering and the complete graph
> The matrix $J$ is the Laplacian of the complete graph $K_n$ with conductance $1/n$ on every edge. Its off-diagonal entries are $-1/n$ and its diagonal entries are $(n-1)/n$.

## The Laplacian and the Green matrix

For a connected graph, the kernel of $L$ consists of lists with equal entries, and the restriction of $L$ to $H$ is positive definite. The Green matrix $\mathrm{Gr}=L^+$ inverts $L$ on $H$ and acts as zero on lists with equal entries. The definition of the pseudoinverse and the meaning of these properties are discussed in [[Effective Resistance and Graph Geometry#The Green matrix|the section on the Green matrix]].

Both matrices are symmetric and have zero row and column sums. Their product acts as the identity on $H$ and sends lists with equal entries to zero. Therefore,

$$
L\mathrm{Gr}=\mathrm{Gr}L=J
\tag{1}
$$

Taking the pseudoinverse again recovers the original matrix:

$$
L=\mathrm{Gr}^+
$$

Indeed, on $H$ this operation inverts $(L|_H)^{-1}$, while on lists with equal entries it retains the zero action. Formula (1) expresses the fact that $L$ and $\mathrm{Gr}$ are inverses on $H$.

## From the Green matrix to resistances

Let $p_i=a_i-h$ be the vectors from the centroid $h$ to the vertices. Then

$$
p_i\cdot p_j=\mathrm{Gr}_{ij},\qquad \sum_i p_i=0
$$

Recall the [[Effective Resistance and Graph Geometry#The distance operator|distance operator]]: it computes a squared difference length from inner products. For graph vertices,

$$
R_{ij}=\|p_j-p_i\|^2=\mathrm{Gr}_{ii}+\mathrm{Gr}_{jj}-2\mathrm{Gr}_{ij}
\tag{2}
$$

> [!info] The resistance matrix and the distance operator
> **Definition.** The symmetric matrix $R=(R_{ij})$ of all pairwise effective resistances is called the resistance matrix. Its diagonal entries are zero.
>
> For a symmetric matrix $A$, its formula is
>
> $$
> \mathcal D(A)_{ij}=A_{ii}+A_{jj}-2A_{ij}
> $$
>
> In this notation, formula (2) reads $R=\mathcal D(\mathrm{Gr})$.

The distance operator converts inner products into squared distances. This operation differs from matrix inversion.

## Reconstructing the Green matrix

A common translation of the points preserves their differences and pairwise distances. The Gram matrix of their position vectors depends on the choice of origin. The condition $\sum_i p_i=0$ fixes the origin at the centroid and allows the Gram matrix to be reconstructed uniquely from the distances.

> [!info] Double centering
> **Lemma.** The Green matrix can be reconstructed from the resistance matrix:
>
> $$
> \mathrm{Gr}=-\frac12JRJ
> \tag{3}
> $$

> [!note]- Proof
> **Proof.** Let $g=(\mathrm{Gr}_{11},\ldots,\mathrm{Gr}_{nn})^{\mathsf T}$ be the column vector of diagonal entries of $\mathrm{Gr}$. Formula (2) can be written as
>
> $$
> R=g\mathbf1^{\mathsf T}+\mathbf1g^{\mathsf T}-2\mathrm{Gr}
> $$
>
> Multiply both sides by $J$ on the left and on the right. The first two terms vanish because $J\mathbf1=0$ and $\mathbf1^{\mathsf T}J=0$. For the last term, $J\mathrm{Gr}J=\mathrm{Gr}$, so
>
> $$
> JRJ=-2\mathrm{Gr}
> $$
>
> This is equivalent to (3). $\square$

For the entrywise formula, introduce the row means and the mean over the entire matrix:

$$
\bar R_i=\frac1n\sum_j R_{ij},\qquad
\bar R=\frac1{n^2}\sum_{i,j}R_{ij}
$$

Using the symmetry of $R$, formula (3) becomes

$$
\mathrm{Gr}_{ij}=\frac12(\bar R_i+\bar R_j-R_{ij}-\bar R)
\tag{4}
$$

Multiplication by $J$ on the left subtracts the column means, while multiplication on the right subtracts the row means. The overall mean is added back once.

## Transformation table and network reconstruction

| Transformation | Formula | Meaning |
|---|---|---|
| $L\to \mathrm{Gr}$ | $\mathrm{Gr}=L^+$ | Inversion on $H$, zero action on lists with equal entries |
| $\mathrm{Gr}\to L$ | $L=\mathrm{Gr}^+$ | The inverse transformation on the same subspace |
| $\mathrm{Gr}\to R$ | $R=\mathcal D(\mathrm{Gr})$ | From inner products to squared distances |
| $R\to \mathrm{Gr}$ | $\mathrm{Gr}=-\frac12JRJ$ | Reconstruction of the centered Gram matrix |

Composing the two inverse transformations gives

$$
L=\left(-\frac12JRJ\right)^+
$$

Once $L$ has been reconstructed, the conductances are determined by its off-diagonal entries:

$$
c_{ij}=-L_{ij}\qquad(i\ne j)
$$

Zero conductances correspond to absent edges. Thus the complete set of pairwise resistances determines the original graph for a fixed vertex labeling.

> [!note] Conditions for the inverse transformation
> Double centering applies to any matrix of squared Euclidean distances: it yields the Gram matrix of the centered configuration. However, the pseudoinverse of that Gram matrix need not be the Laplacian of a graph with positive conductances.
>
> In particular, the off-diagonal entries of a Laplacian must be nonpositive. An arbitrary Euclidean configuration does not ensure this condition. In this note, $R$ is known to arise from a connected resistive network, so the inverse transformation recovers its original Laplacian.

## Example: a three-vertex path

Consider the path $a-b-c$ with conductances $c_{ab}=1$ and $c_{bc}=2$. Its resistances were computed in the [[Effective Resistance and Graph Geometry#Example: a three-vertex path|three-vertex path example]]: $R_{ab}=1$, $R_{bc}=1/2$, $R_{ac}=3/2$.

> [!example] The network matrices
>
> $$
> L=\begin{pmatrix}
> 1&-1&0\\
> -1&3&-2\\
> 0&-2&2
> \end{pmatrix},\qquad
> J=\frac13\begin{pmatrix}
> 2&-1&-1\\
> -1&2&-1\\
> -1&-1&2
> \end{pmatrix}
> $$
>
> $$
> \mathrm{Gr}=\begin{pmatrix}
> \frac12&-\frac16&-\frac13\\
> -\frac16&\frac16&0\\
> -\frac13&0&\frac13
> \end{pmatrix},\qquad
> R=\begin{pmatrix}
> 0&1&\frac32\\
> 1&0&\frac12\\
> \frac32&\frac12&0
> \end{pmatrix}
> $$
>
> Direct multiplication verifies $L\mathrm{Gr}=\mathrm{Gr}L=J$ and $\mathrm{Gr}\mathbf1=0$. Thus the displayed matrix $\mathrm{Gr}$ is indeed $L^+$.

> [!example] Reconstruction from resistances
> For this matrix $R$, the means are
>
> $$
> \bar R_a=\frac56,\qquad \bar R_b=\frac12,\qquad
> \bar R_c=\frac23,\qquad \bar R=\frac23
> $$
>
> For example, formula (4) gives
>
> $$
> \mathrm{Gr}_{aa}=\frac12\left(\frac56+\frac56-\frac23\right)=\frac12
> $$
>
> $$
> \mathrm{Gr}_{ab}=\frac12\left(\frac56+\frac12-1-\frac23\right)=-\frac16
> $$
>
> The full double-centering calculation gives
>
> $$
> JRJ=\begin{pmatrix}
> -1&\frac13&\frac23\\
> \frac13&-\frac13&0\\
> \frac23&0&-\frac23
> \end{pmatrix}=-2\mathrm{Gr}
> $$
>
> Now recover the first column of $L$, denoted by $y=(y_a,y_b,y_c)$. The identities $\mathrm{Gr}L=J$ and $\mathbf1^{\mathsf T}L=0$ give
>
> $$
> \mathrm{Gr}y=\begin{pmatrix}2/3\\-1/3\\-1/3\end{pmatrix},\qquad y_a+y_b+y_c=0
> $$
>
> The third row gives $-y_a+y_c=-1$ and the second gives $-y_a+y_b=-2$. Thus $y_c=y_a-1$ and $y_b=y_a-2$; the zero-sum condition gives $3y_a-3=0$. Hence $y=(1,-1,0)$, so $c_{ab}=1$ and $c_{ac}=0$. The other columns and $c_{bc}=2$ follow in the same way. This recovers both the coupling strengths and the absence of an edge between vertices $a$ and $c$.

The [[en/PythonExamples/Example - Weighted Chain#Matrix transformations|Python example]] computes the three matrices and recovers the conductances from the resistance matrix.

## Further reading

In [[Inner Product of Graph Vectors]], the Green matrix is used to compute inner products of affine vectors. The next note, [[From Lengths to Areas and Volumes]], develops this construction: Gram determinants express squared areas and higher-dimensional volumes.

Sources on Laplacians and resistance geometry are listed in [[Further Reading for the PMG Introductory Series#Graphs, electric networks, and resistance geometry|the first section of the reading recommendations]].

