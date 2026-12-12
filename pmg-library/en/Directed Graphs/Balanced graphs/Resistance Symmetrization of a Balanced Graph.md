---
title: Resistance Symmetrization of a Balanced Graph
date: 2026-12-12
updated: 2026-12-12
revision: 1
translated_revision: 1
status: draft
text_prepared_by: ChatGPT
translation_key: balanced-graph-resistance-symmetrization
lang: en
description: "A criterion for realizing a resistance table by an undirected network, the three-vertex case and a smallest counterexample."
order: 13
---

Can a connected balanced graph be replaced by an undirected network on the same vertices with all pair resistances preserved? Three vertices always admit such a network. On four vertices, two directed triangles sharing one arc already give an obstruction.

[[ru/Направленные графы/Балансовые графы/Резистивная симметризация балграфа|Русский]] · [[en/Directed Graphs/Balanced graphs/Balanced Graphs|Balanced Graphs]]

## What the resistances determine

Let $n\ge 2$. Take a connected loopless balanced graph with nonnegative arc weights. An arc $i\to j$ contributes to row $i$ of the Laplacian $\mathbf L$. Write $\mathbf 1$ for the column of ones and $W=\mathbf 1^\perp$ for the zero-sum subspace. Set

$$
\mathbf J=\mathbf I-\frac1n\mathbf 1\mathbf 1^{\mathsf T},\qquad \mathbf{Gr}=\mathbf L^+,\qquad \mathbf H=\frac{\mathbf{Gr}+\mathbf{Gr}^{\mathsf T}}2.
$$

By the formula in [[Resistance Geometry and Circulation]], the pair resistances $R_{ij}=r_{ij}+r_{ji}$ satisfy

$$
R_{ij}=H_{ii}+H_{jj}-2H_{ij},\qquad \mathbf H=-\frac12\mathbf J\mathbf R\mathbf J.
$$

The second equality follows from the first. Double centering eliminates the terms with $H_{ii}$ and $H_{jj}$, and balance gives $\mathbf J\mathbf H\mathbf J=\mathbf H$. The required network must have Green matrix $\mathbf H$.

## A criterion in terms of the original Laplacian

$$
\mathbf S=\frac{\mathbf L+\mathbf L^{\mathsf T}}2,\qquad \mathbf A=\frac{\mathbf L-\mathbf L^{\mathsf T}}2.
$$

> [!info] Realizability
> **Theorem.** A connected undirected network with nonnegative conductances and resistance table $\mathbf R$ exists if and only if the matrix
>
> $$
> \boxed{\mathbf K=\mathbf H^+=\mathbf L\mathbf S^+\mathbf L^{\mathsf T}
> =\mathbf S-\mathbf A\mathbf S^+\mathbf A}
> $$
>
> has nonpositive off-diagonal entries. The total conductance of each pair is uniquely determined by $c_{ij}=-K_{ij}$ for $i\ne j$. Zero means that the pair is not joined.

> [!note-] Proof
> **Proof.** The matrix $\mathbf S$ is the Laplacian of a connected undirected graph. On $W$ it is positive definite and $\mathbf L$ is invertible. On this subspace
>
> $$
> \mathbf H=\tfrac12(\mathbf L^{-1}+\mathbf L^{-\mathsf T})
> =\mathbf L^{-\mathsf T}\mathbf S\mathbf L^{-1}.
> $$
>
> Inverting gives $\mathbf L\mathbf S^{-1}\mathbf L^{\mathsf T}$. Expanding $(\mathbf S+\mathbf A)\mathbf S^{-1}(\mathbf S-\mathbf A)$ gives the last expression in the theorem. Extending the operators by zero on constant columns gives the formulas with pseudoinverses.
>
> The matrix $\mathbf K$ is symmetric, has zero row sums and is positive definite on $W$. With the required signs it is the Laplacian of a connected network. Its Green matrix is $\mathbf H$, so it gives the original $\mathbf R$. Conversely, double centering fixes $\mathbf H$ and hence the Laplacian of any realization. $\square$

## Why at least four vertices are needed

For $n=2$ balance gives $\mathbf A=0$. For $n=3$ use an orthonormal eigenbasis of $\mathbf S$ on $W$. In this basis

$$
\mathbf S|_W=\begin{pmatrix}s_1&0\\0&s_2\end{pmatrix},\qquad
\mathbf A|_W=\begin{pmatrix}0&t\\-t&0\end{pmatrix},\qquad
\mathbf K=\left(1+\frac{t^2}{s_1s_2}\right)\mathbf S.
$$

The last equality follows by multiplication on $W$ and holds on the full space because both sides annihilate $\mathbf 1$. Since $s_1,s_2>0$, the multiplier is positive and all signs are preserved.

## Two triangles sharing an arc

Add the unit cycles $a\to b\to c\to a$ and $a\to b\to d\to a$. The common arc $a\to b$ has weight $2$. In the order $a,b,c,d$ we obtain

$$
\mathbf L=\begin{pmatrix}
2&-2&0&0\\0&2&-1&-1\\-1&0&1&0\\-1&0&0&1
\end{pmatrix},\qquad
\mathbf R=\begin{pmatrix}
0&1/2&1&1\\1/2&0&1&1\\1&1&0&2\\1&1&2&0
\end{pmatrix}.
$$

The criterion gives

$$
\mathbf K=\frac16\begin{pmatrix}
16&-8&-4&-4\\-8&16&-4&-4\\-4&-4&7&1\\-4&-4&1&7
\end{pmatrix}.
$$

> [!example] Obstruction
> Since $K_{cd}=1/6$, one would need $c_{cd}=-1/6$. No realization with nonnegative conductances exists. Thus four is the smallest possible order of a counterexample.

## What is preserved and what is lost

When the criterion holds, every quantity determined by $\mathbf R$ alone is preserved, including $\sum_{i<j}R_{ij}$ and squared simplex volumes in the symmetric metric. The undirected network has zero circulation. Directional responses and full higher-grade bilinear potentials therefore require a separate check. See [[The Circulation Form]] and [[Resistance Geometry and Circulation#Three-vertex resistance|the three-vertex example]].

## Reference and verification

The expression for $R_{ij}$ in terms of the symmetric part of the Green matrix appears in [Sugiyama & Sato, *Kron Reduction and Effective Resistance of Directed Graphs*](https://arxiv.org/abs/2202.12560) (Theorem 4.9). The criterion and the minimality argument are derived above. Historical priority has not been assessed. The script [verify_symmetrization.py](https://github.com/magin67/pmg-notes/blob/v5/checks/balanced/verify_symmetrization.py) verifies the displayed example in exact arithmetic.
