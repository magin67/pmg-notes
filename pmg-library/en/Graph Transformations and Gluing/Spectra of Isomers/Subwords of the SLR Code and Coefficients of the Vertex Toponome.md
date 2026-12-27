---
title: "Subwords of the SLR Code and Coefficients of the Vertex Toponome"
date: 2026-12-20
updated: 2026-12-27
revision: 2
translated_revision: 2
status: draft
text_prepared_by: ChatGPT
lang: en
translation_key: slr-subwords-and-vertex-toponome-coefficients
order: 14
description: "How distances between seams determine the first two coefficients contributed by each subword, and when the toponome or its value at 5 recovers the code."
---

What distinguishes two consecutive turns in the same direction from two in opposite directions? The contribution of LL to the vertex toponome is visible as early as $p_6$. That of LR first appears in $p_8$, where it is easily confused with the contribution of LLL. The distance between seams explains the order in which subwords appear.

[[ru/Преобразования и сочленения графов/Спектры изомеров/Подслова SLR-кода и коэффициенты вершинного топонома|Русская версия]] · [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions|Spectra of Isomers]] · [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions#Part III. Spectral distinguishability of chains|Part III. Spectral distinguishability of chains]]

## Why take the logarithm of the toponome?

In the algebra of forms the metric polyform with grade parameter is $M(t)=\exp(tL_G)$. For the Laplacian $L_G$ we have $\log M(t)=tL_G$. Both series terminate because the grade is bounded. Passing to [[en/Invariants, Decompositions, and Spectra/Spectra and diagonalization in polyform algebra/Diagonal Representation of Polyforms and Duality#From grade polyforms to numerical coefficients|numerical coefficients]] changes what the logarithm does. The linear evaluation $\operatorname{ev}_0$ gives the [[en/Graph Transformations and Gluing/Spectra of Isomers/Toponomes of Hexagonal Chains and Their Recurrences#Two evaluations of the same forest|univariate vertex toponome]]

$$
P_G(t)=\operatorname{ev}_0(M(t))
=\det(\mathbf I_n+t\mathbf L_G)=\sum_j p_jt^j
$$

Here $\mathbf L_G$ is the Laplacian matrix. For unit edges, $p_j$ counts spanning forests with $j$ edges and one chosen root per component.

> [!example] A single edge
> For a unit edge, $L_G^2=0$ in the algebra of forms and $\operatorname{ev}_0(L_G)=2$. Evaluation does not preserve multiplication. This gives two different answers.
>
> $$
> \begin{aligned}
> \operatorname{ev}_0(\log M(t))&=2t\\
> \log P_G(t)&=\log(1+2t)=2t-2t^2+\tfrac83t^3+\cdots
> \end{aligned}
> $$

In the second expression the logarithm turns the product over the matrix eigenvalues $\lambda_i$ into a sum. In the formal power series ring $\mathbb Q[\![t]\!]$ this gives

$$
\log P_G(t)=\sum_i\log(1+t\lambda_i)
=\sum_{j\ge1}\underbrace{\frac{(-1)^{j+1}}j
\operatorname{tr}(\mathbf L_G^j)}_{\ell_j}t^j
$$

The trace lets us count closed walks. Each walk reaches a leftmost and a rightmost hexagon. This is the link between coefficients and **contiguous subwords**.

> [!info] Passing between coefficients
> **Lemma.** The first $j$ coefficients $p_1,\ldots,p_j$ and $\ell_1,\ldots,\ell_j$ determine each other. For two graphs the first nonzero difference has the same index and value in both series.
>
> $$
> j p_j=\sum_{i=1}^{j}i\ell_i p_{j-i},\qquad p_0=1
> $$

> [!note]- Proof
> **Proof.** Compare coefficients of $t^{j-1}$ in $P'_G=P_G(\log P_G)'$. At the first difference all terms with $i<j$ cancel, leaving the same factor $j$ on both sides for $i=j$. $\square$

## Contribution of one occurrence

Consider an open chain of $N\ge2$ hexagons with unit edges. Neighbors share exactly one edge and its endpoints. Count that edge once. The entry and exit seams of an interior hexagon have disjoint vertex sets. Nonadjacent hexagons are disjoint and there are no other identifications.

Remove the initial marker S from the [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains#Which words specify the same graph|SLR code]] $Su$. The remaining word $u$ has length $m=N-2$. The letter S denotes a straight step, L and R the two turn directions. Compare words up to reversal of order and reflection $L\leftrightarrow R$. We write $P_u$ for $P_{Su}$ in the [[en/Graph Transformations and Gluing/Spectra of Isomers/Toponomes of Hexagonal Chains and Their Recurrences#Starting and finishing the calculation|code recurrence]]. Thus $P_\varnothing$ corresponds to two hexagons. Write $P_*$ for a single hexagon.

> [!info] Four fragments
> **Definition.** Let $n_u(v)$ count occurrences of a nonempty word $v$ as a contiguous block in $u$, including overlaps. For example, $n_{LLLL}(LLL)=2$. Delete the first letter, the last letter or both from $v$ to obtain $v_-$, $v_+$ and $v_0$, respectively. For a single letter set $v_-=v_+=\varnothing$ and $v_0=*$. One occurrence contributes
>
> $$
> \Phi_v=\log\frac{P_v P_{v_0}}{P_{v_-}P_{v_+}}
> $$

The chain for $P_v$ has two terminal hexagons in addition to those denoted by letters. Removing a terminal hexagon turns its interior neighbor into a terminal hexagon, which removes a letter from the code. Removing both ends of the chain for $P_L$ leaves just one hexagon.

> [!info] Subword expansion
> **Theorem.** For any interior word $u$ put $B_m=\log P_\varnothing+m\log(P_\varnothing/P_*)$. Then
>
> $$
> \boxed{\log P_u=B_m+\sum_{v\ne\varnothing}n_u(v)\Phi_v}
> \tag{1}
> $$
>
> Only subwords of $u$ need be included. Reversal and reflection preserve $\Phi_v$. When grouping by symmetry class, count each occurrence once.

> [!note]- Proof by telescoping over suffixes
> **Proof.** Every toponome has constant term 1. For nonempty $w$ write $A(w)=\log P_w-\log P_{w_+}$ and put $A(\varnothing)=\log(P_\varnothing/P_*)$. Then $\Phi_v=A(v)-A(v_-)$.
>
> Appending a letter to a prefix creates precisely the nonempty suffixes of the resulting word $w$. Their contributions sum to $A(w)-A(\varnothing)$. Summing over all nonempty prefixes gives $\log P_u-\log P_\varnothing-mA(\varnothing)$. The symmetries preserve or interchange the two denominator factors and preserve the numerator. $\square$

> [!example] Two adjacent turns
> The single letters in LL and LR contribute the same $2\Phi_L$. Cancellation leaves
>
> $$
> \log P_{LL}-\log P_{LR}=\Phi_{LL}-\Phi_{LR}
> $$

## Distance between seams

Keep only the $|v|$ hexagons labeled by the letters of $v$. Retain both seams where the removed terminal hexagons were attached. Let $d=d(v)$ be the distance between the endpoint sets of these seams. For endpoints $x,y$ on opposite seams let $\mathcal P_{xy}$ be the set of paths from $x$ to $y$ **of length $d$**. If the vertices are farther apart, this set is empty. Put $g_{xy}=\#\mathcal P_{xy}$.

> [!info] When a subword first affects the coefficients
> **Theorem.** Let $s(v)$ count the letters S and $c(v)$ count changes of direction after all S letters have been deleted. Then
>
> $$
> d(v)=|v|+s(v)+c(v),\qquad j=2d(v)+2
> $$
>
> $$
> \boxed{\Phi_v=-\Big(\sum_{x,y}g_{xy}^2\Big)t^j+O(t^{j+1})}
> \tag{2}
> $$
>
> For the next coefficient let $w(p)$ be the sum of the degrees of the vertices of a path $p$, including both endpoints. Take the degrees in the remaining graph.
>
> $$
> [t^{j+1}]\Phi_v=
> \sum_{x,y}\ \sum_{p,q\in\mathcal P_{xy}}
> \big(4+w(p)+w(q)\big)
> \tag{3}
> $$

> [!note]- Proof of the distance formula
> **Proof.** Each internal seam separates the hexagons already crossed from those ahead. An excursion returning to a seam can be shortened to zero steps or to that seam edge. Thus a shortest path crosses the hexagons in order. The two sides from entry to exit have lengths $2,2$ for S, $1,3$ for L and $3,1$ for R. Switching sides at a seam costs one step.
>
> Taking the short side at every bend requires $|v|+s(v)$ steps along the sides and $c(v)$ switches. Between opposite turns one can switch at any intervening seam. Choosing a long side costs two extra steps and saves at most two switches. Several such choices cannot improve on the original path either, since each changed letter affects at most two adjacencies in the word with S removed. $\square$

> [!note]- Proof of (2) and (3) by closed walks
> **Proof.** Write $\mathbf L_0$ for the Laplacian matrix of the remaining graph. Insert the missing vertices as isolated vertices, which preserves the toponome. The matrices $\mathbf A,\mathbf B$ each add a five-edge path between the endpoints of the corresponding seam. The seam edge is already present.
>
> In $\Phi_v$ the logarithms for the additions $\mathbf A+\mathbf B,\mathbf A,\mathbf B,0$ have signs $+,-,-,+$. Expand the traces of powers as sums of products of entries along closed walks. A diagonal entry represents a stay at a vertex. Subtraction leaves only terms using both additions.
>
> Going from one addition to the other and back takes at least $d$ edges of the original fragment each way. Each addition needs one more factor. At the minimum length $j$ these factors are stays of weight 1 at $x,y$. Between them choose two shortest paths independently with the same endpoints. Their weight is $(-1)^{2d}=1$. The unique position of $\mathbf A$ distinguishes all $j$ cyclic shifts. Choosing the starting point supplies a factor $j$ that cancels the divisor in the logarithm. The sign for even $j$ is negative.
>
> At length $j+1$ there are exactly two cases. If each addition occurs once, one of the paths gains a step. The graph is bipartite because each new odd path joins the endpoints of an edge. With the same endpoints the extra step can only be a stay. The total weight of its possible locations is $w(p)+w(q)$.
>
> If one addition occurs twice, both crossings between seams must still be shortest. The two factors of that addition are consecutive in cyclic order. On the endpoints of its seam the block of $\mathbf A^2$ is $2\mathbf I_2$. One can stay twice or step to a new vertex and back. The block of $\mathbf B^2$ contributes another 2. The single occurrence of the other addition fixes a reference point for cyclic shifts in either case. The divisor $j+1$ cancels again and the sign is now positive. $\square$

![Two paths of length five between the same seam endpoints in LRL](images/Two%20Shortest%20Paths%20in%20LRL.svg)

**Why a square appears.** In LRL both paths go from $x$ to $y$. There are four ordered pairs for the outward and return trips, including two that retrace the same path. The left path has $w=14$ and the right path $w=16$. Hence $\Phi_{LRL}=-4t^{12}+136t^{13}+O(t^{14})$. A single S also has two paths, but with different endpoints, so the sum of squares is $1^2+1^2=2$.

## What the first coefficients reveal

Return to LL and LR. The seam distance is 2 for LL and 3 for LR. Hence $p_6(LL)-p_6(LR)=-1$.

For $\ell_j$, and hence for $p_j$, only subwords with $d(v)\le\lfloor j/2\rfloor-1$ are needed in (1). The table includes every class with $d\le4$ and two examples with $d=5$. Each entry represents its reversals and reflections. A row may list distinct classes.

| Subword | $d$ | $j$ | $[t^j]\Phi_v$ | $[t^{j+1}]\Phi_v$ |
|---|---:|---:|---:|---:|
| L | 1 | 4 | $-1$ | 12 |
| S | 2 | 6 | $-2$ | 32 |
| LL | 2 | 6 | $-1$ | 18 |
| LS | 3 | 8 | $-1$ | 22 |
| LR, LLL | 3 | 8 | $-1$ | 24 |
| SS | 4 | 10 | $-2$ | 52 |
| LLS, LSL | 4 | 10 | $-1$ | 28 |
| LLR, LLLL | 4 | 10 | $-1$ | 30 |
| LSR, LRL | 5 | 12 | $-4$ | 136 |

> [!info] Which counts can be recovered separately?
> **Corollary.** Given $m$, the coefficients $p_1,\ldots,p_9$ determine the bend count, the count $H_2$ of LL and RR pairs, the count $X$ of adjacencies between S and a turn in either order, and the sum $B+H_3$. Here $B$ counts LR and RL pairs, and $H_3$ counts LLL and RRR triples.

> [!note]- Proof and recovery formulas
> **Proof.** Subtract $B_m$ from $\log P_u$. The coefficient of $t^4$ is minus the number of bends. This also gives the count of S. Subtract the single-letter contributions through the required degree. Degree six leaves $-H_2$. Now subtract $H_2\Phi_{LL}$ as well. By the table the remainders in degrees 8 and 9 give
>
> $$
> \begin{aligned}
> r_8&=-X-B-H_3\\
> r_9&=22X+24(B+H_3)\\
> X&=-(r_9+24r_8)/2,\qquad B+H_3=-r_8-X
> \end{aligned}
> $$
>
> With known bend positions, subtract $H_2$ from the number of adjacent bend pairs to get $B$ and then $H_3$. $\square$

> [!example] A sum can conceal different counts
> SLLRRS and LLLSSL each have four bends and $H_2=X=2$. The first has $(B,H_3)=(1,0)$, the second $(0,1)$. All coefficients through $p_9$ agree. The first difference occurs at $p_{10}$, with values $436\,988\,241\,326$ and $436\,988\,241\,337$, respectively.

## A bend at every step and at most two changes of direction

The [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Three Bends from the Vertex Toponome#What the third bend adds|three-bend problem]] limits the number of turns. Here there may be arbitrarily many. For an interior word without S, a **run** is a maximal block of identical letters. The word LLLLRLL has seven bends, three runs of lengths $4,1,2$ and two changes of direction.

> [!info] Recovery among all open chains
> **Theorem.** Suppose at least one of two interior words contains no S and has at most two changes of direction. Equality of the vertex toponomes implies equality of the words up to reversal and reflection. With $N$ known, equality of the values $P_G(5)$ alone suffices.
>
> The polynomial determines $N$ since a connected chain has $\deg P_G=n-1=4N+1$. The number $P_G(5)=\det(\mathbf I_n+5\mathbf L_G)$ weights the coefficients differently from their sum $P_G(1)$.

> [!note]- Proof for the polynomial. First difference
> **Proof.** By $p_4$ the second word also has no S. For $m\ge1$ the number of runs is $m-H_2$, hence the same for both chains. For $m=0$ or a single run there is only one class.
>
> Two runs are specified by their lengths in nondecreasing order. Write three runs as $L^lR^gL^r$, with $1\le l\le r$ and $g\ge1$. Compare distinct length lists $U,V$ of equal sum $m$ with the same run count $b$. Write $n_i(U)$ for the number of runs of length $i$ and put
>
> $$
> \Delta_i=n_i(U)-n_i(V),\qquad
> k=\min\{i:\Delta_i\ne0\}
> $$
>
> For equal multisets take $k=\infty$. If the middle lengths differ, put the triple with the smaller middle length $h$ first. For equal middle lengths or two runs set $h=\infty$. Let $\gamma_1=4$ and $\gamma_h=1$ for finite $h\ge2$. The following table gives the index $j$ and first difference $A=p_j(U)-p_j(V)$.
>
> | Condition | $j$ | $A$ |
> |---|---:|---:|
> | $k\le h$ | $2k+6$ | $-\Delta_k$ |
> | $k>h,\ \Delta_{h+1}\ne1$ | $2h+8$ | $1-\Delta_{h+1}$ |
> | $k>h,\ \Delta_{h+1}=1$ | $2h+10$ | $8+n_{h+2}(V)-\gamma_h$ |
>
> The number of constant subwords of length $i$ is
>
> $$
> \begin{aligned}
> H_i(U)&=\sum_{z\in U}\max(0,z-i+1)\\
> &=m-b(i-1)+\sum_{a<i-1}(i-1-a)n_a(U)
> \end{aligned}
> $$
>
> For finite $k$ the first difference occurs at $H_{k+2}$ and equals $\Delta_k$. A subword with one change takes pieces of lengths $a,b'$ from adjacent runs. At each boundary check whether they fit in either order, counting only once if $a=b'$. A subword with two changes contains the entire middle run and two nonempty end pieces.
>
> **First row.** If $h=\infty$, then $k$ is finite since otherwise the lists would agree. For $d\le k+2$ the end pieces of subwords with changes have length at most $k$. Replacing each end length $z$ by $\min(z,k)$ gives the same unordered pair. This also holds for different middle lengths if $k\le h$, since both middle lengths truncate to $k$. In this case two changes require $d\ge h+4$. Thus only $H_{k+2}$ contributes a difference, with a minus sign by (2).
>
> **Second row.** For $k>h$ there is no difference through $d=h+2$. At $d=h+3$ only $H_{h+3}$ and the count of the class $L^{h+1}R$ can differ. The first difference is $\Delta_{h+1}$. The second is $-1$. The number of runs reaching length $h+1$ agrees, but in $V$ one of them is the middle run, touching two boundaries instead of one. Both subwords have leading coefficient $-1$.
>
> **Third row.** For $\Delta_{h+1}=1$ we obtain, up to the order of the ends,
>
> $$
> U=(h+1,h,B+C-h-1),\quad V=(h,B,C),\quad B,C\ge h+2
> $$
>
> Indeed, remove one length $h$ from each list. The remaining pairs cannot share a length, since equality of sums would force equal pairs. Thus all remaining lengths exceed $h$, and only the first pair has one length $h+1$.
>
> The two contributions at $d=h+3$ cancel in their first two degrees. In the next degree they contribute 7 by identity (4), proved below. At $d=h+4$ the following counts change.
>
> | Class | Count difference | Leading coefficient |
> |---|---:|---:|
> | $L^{h+4}$ | $2-n_{h+2}(V)$ | $-1$ |
> | $L^{h+2}R$ | $-2$ | $-1$ |
> | $L^{h+1}R^2$ | $-1$ | $-1$ |
> | $LR^hL$ | $1$ | $-\gamma_h$ |
>
> The first difference follows from the formula for $H_i$. At threshold $h+2$ only one end qualifies in $U$, while the middle and one end qualify in $V$. For thresholds $h+1,2$ and $h\ge2$ all runs meet the lower threshold. For $h=1$ the pair $2,2$ fits only in $V$ and only once. All other one-change thresholds are at most $h$ on both sides. Two changes are possible only in $U$, with one letter at each end. For $h=1$ the diagram gives two paths. For $h\ge2$ the shortest path is unique.
>
> The sum is $7-(2-n_{h+2}(V))+2+1-\gamma_h$. All three rows give a nonzero difference. $\square$

> [!example] Two changes and a cancellation
> LLLLRLL and LLLRRRL agree through $p_{11}$. The first word has one extra LLLL, the second one extra occurrence of the class LLR. These two contributions first differ in degree 12. Including the other subwords gives $p_{12}$ equal to $44\,071\,888\,271\,296$ and $44\,071\,888\,271\,290$, respectively.

> [!info] Correction after cancellation
> **Lemma.** For $h\ge1$,
>
> $$
> \Phi_{L^{h+3}}-\Phi_{L^{h+1}R}
> =7t^{2h+10}+O(t^{2h+11})
> \tag{4}
> $$

> [!note]- Proof by the recurrence for second minors
> **Proof.** Use the [[en/Graph Transformations and Gluing/Spectra of Isomers/Toponomes of Hexagonal Chains and Their Recurrences#Three recurrence matrices for the code|transfer matrices]] $\mathbf N_\alpha(t)$, the initial column $z=s_1$ and the final row $r=\mathbf e_1^{\mathsf T}\mathbf N_S(t)$. Write $\mathbf T=\mathbf N_L(t)$ and put
>
> $$
> E(v)=P_{v_-}P_{v_+},\qquad D(v)=P_vP_{v_0}-E(v)
> $$
>
> For the word $\alpha L^a\beta$, the quantity $D$ is the determinant of the matrix
>
> $$
> \begin{pmatrix}r\mathbf N_\beta\\r\end{pmatrix}
> \mathbf T^a\begin{pmatrix}\mathbf N_\alpha z&z\end{pmatrix}
> $$
>
> By Cauchy–Binet it is linear in the entries of $(\bigwedge^2\mathbf T)^a$. Expanding the second minors gives a polynomial matrix $\mathbf C=t^{-2}\bigwedge^2\mathbf T$ of size 10. The matrix $\mathbf C(0)$ has rank 1 and $\mathbf C(0)^2=\mathbf C(0)$. The function [`shift_certificate`](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_subwords.py) reproduces the exact finite calculations in this proof.
>
> Let $X=L^{h+3}$ and $Y=L^{h+1}R$. Adding a hexagon increases the edge count by 5. Two degrees rise from 2 to 3 and four new vertices have degree 2. Thus $\operatorname{tr}\mathbf L$ and $\operatorname{tr}(\mathbf L^2)$ increase by 10 and 36. The logarithm of $E(X)/E(Y)$ starts with $20t-36t^2$. The ratio itself is $H+O(t^3)$ with $H=1+20t+164t^2$.
>
> For $h=1,\ldots,10$ matrix multiplication gives
>
> $$
> \frac{D(X)-H D(Y)}{t^{2h+8}}\equiv7t^2\pmod{t^3}
> $$
>
> There are no negative powers by (2). Division leaves powers $\mathbf C^{h+1}$ and $\mathbf C^h$ with factors independent of $h$. By Cayley–Hamilton the left side satisfies the order-ten recurrence with characteristic polynomial of $\mathbf C$. The right side, constant in $h$, obeys the same recurrence modulo $t^3$ since 1 is an eigenvalue of $\mathbf C(0)$. The ten initial congruences prove all the others. Divide by $E(X)$ and use $\Phi_v=\log(1+D(v)/E(v))$. Squares of the corrections lie above the degree in question. $\square$

### Why one value at 5 suffices

If the first coefficient difference $A$ is not divisible by 5, the difference of the values is congruent to $A5^j$ modulo $5^{j+1}$ and is nonzero. First we need to show that the second chain also has no S and has the same number of changes. Congruences give only residues. To exclude large counts with the same residues we bound how much a letter substitution changes the value itself.

> [!note]- Proof for one value. Excluding the other words
> **Proof.** Take $m$ as known. Let $a$ count S. By (1) and the L row of the table,
>
> $$
> P_u/P_{L^m}\equiv 1+a t^4(1-12t)\pmod{t^6}
> $$
>
> For $a=0$ and $c$ changes, there are $c$ fewer equal pairs than in $L^m$. The LL row gives
>
> $$
> P_u/P_{L^m}\equiv 1+c t^6(1-18t)\pmod{t^8}
> $$
>
> Clear the denominator and substitute 5. Both the denominator and the parenthesized factors are coprime to 5. Thus equal values require equal $a$ modulo 25 and, if both words lack S, also equal $c$ modulo 25.
>
> Use the same matrices at $t=5$. Put $\mathbf M=\mathbf N_S(5)$ and $\mathbf T=\mathbf N_L(5)$. Let $\mathbf J$ swap the second and third coordinates. Define
>
> $$
> \mathbf K=\begin{pmatrix}
> 0&0&0&0&1\\
> 0&0&1&0&-6\\
> 0&1&0&0&-6\\
> 0&0&0&-2&10\\
> 1&-6&-6&10&11
> \end{pmatrix}
> $$
>
> $$
> D=(0,1,-1,0,0),\qquad h=(1,-6,5,0,-5)
> $$
>
> With $z=s_1$ and $r=\mathbf e_1^{\mathsf T}\mathbf M$ at this specialization, multiplication gives, for each letter $\alpha$,
>
> $$
> \begin{aligned}
> z^{\mathsf T}\mathbf K&=r,\qquad \mathbf J z=z\\
> \mathbf N_\alpha^{\mathsf T}\mathbf K&=\mathbf K\mathbf N_\alpha\\
> \mathbf J\mathbf T\mathbf J&=\mathbf N_R,\qquad \mathbf J\mathbf M=\mathbf M\mathbf J\\
> \mathbf K(\mathbf I_5-\mathbf J)&=-D^{\mathsf T}D\\
> \mathbf K(\mathbf M-\mathbf J\mathbf T)&=25\mathbf J h^{\mathsf T}h
> \end{aligned}
> $$
>
> Read the prefix from left to right and the suffix from right to left **without exchanging letters**, each starting at $z$. Normalize the resulting columns by their first coordinates. Denote the suffix and prefix columns by $x,y$, respectively. Moving the suffix matrices through $\mathbf K$ gives $x^{\mathsf T}\mathbf Ky$ with no insertion and $x^{\mathsf T}\mathbf K\mathbf My$ with S inserted between the pieces. Multiply both by the same product of first coordinates. Reflecting the suffix replaces $x$ by $\mathbf Jx$.
>
> A normalized column has first coordinate 1 and its other four coordinates lie in the box
>
> $$
> 10^{-3}\big([185,255]^2\times[120,180]\times[22,34]\big)
> $$
>
> It suffices to check the initial column and the images of the 16 corners under each letter. The first coordinate is positive and clearing the denominator makes the bounds linear. Checking corners in each variable likewise gives
>
> $$
> \begin{aligned}
> hx&\ge9/40,\qquad 0<x^{\mathsf T}\mathbf K\mathbf My<828\\
> 0.034&<x^{\mathsf T}\mathbf Ky<0.069
> \end{aligned}
> $$
>
> After a final L in reading order, $0.014<-Dx<0.020$. Here test $\mathbf Tz$ and the images of the corners under $\mathbf T\mathbf N_\alpha$, normalizing each result. For R the sign reverses. The function [`size_certificate`](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_subwords.py) performs all these rational checks.
>
> **Removing straight steps.** Replace S by L and reflect the suffix. Subtracting the pairings gives a decrease of $25(h\mathbf Jx)(hy)$ in the common scale. Swapping coordinates preserves the box. The relative decrease is at least $\eta=25(9/40)^2/828$. Repeat for every S.
>
> **Creating changes.** In a word without S, cut between two identical letters and reflect the suffix. Only one adjacency changes type. The increment in the common scale is $(Dx)(Dy)>0$. Thus the relative increase lies between
>
> $$
> l_0=0.014^2/0.069,\qquad u_0=0.020^2/0.034
> $$
>
> Starting from $L^m$ we can create any set of changes this way up to reflection. Let $Z=\log(P_u(5)/P_{L^m}(5))$, now using the real logarithm. Without S the minimum of $Z$ is zero and $c\le2$ implies $Z\le2u_0$. For $a\ge25$ we get $Z\ge25\eta>2u_0$. For $a=0$ and $c\ge25$ we have $Z\ge25l_0/(1+u_0)>2u_0$. We used $-\log(1-\eta)\ge\eta$ and $x/(1+x)\le\log(1+x)\le x$ for $x\ge0$. Thus the two congruences modulo 25 give exact equality of both counts. $\square$

> [!note]- Completing the proof. A carry in base five
> **Proof.** It remains to compare distinct lists with equal run counts. In the first two rows of the rule $0<|A|\le4$. In the third row $h\ge2$ gives $7\le A\le9$, and $h=1$ gives $4\le A\le6$. Only $A=5$ requires a further calculation. Exactly one of $B,C$ then equals 3.
>
> For $a\ge4$ put $U=(2,1,a+1)$, $V=(1,3,a)$ and $W=(1,a,3)$. Denote the toponome of list $U$ evaluated at 5 by $Z_U$, and likewise for the other lists.
>
> | Residue modulo $5^{16}$ | $a=4$ | $a\ge5$ |
> |---|---:|---:|
> | $Z_U-Z_V$ | $10\cdot5^{14}$ | $9\cdot5^{14}$ |
> | $Z_U-Z_W$ | $11\cdot5^{14}$ | $10\cdot5^{14}$ |
>
> Only the length of one constant block varies in each word. The L and R matrices are similar. Hence all three sequences satisfy the same order-five recurrence. The characteristic polynomial of $\mathbf T$ at 1 is divisible by 25. Thus the constant right sides for $a\ge5$ satisfy the same recurrence modulo $5^{16}$. It suffices to check $a=4$ and the five values from 5 through 9. The function [`last_case`](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_subwords.py) performs the matrix multiplications and divisibility test. The residues are nonzero, proving the theorem. $\square$

> [!example] When the first difference is five
> For LLRLLLLL and LRRRLLLL the first difference occurs at $p_{12}$. The values are $206\,901\,456\,349\,866$ and $206\,901\,456\,349\,861$. The difference of the toponomes evaluated at 5 is divisible even by $5^{15}$ but no longer by $5^{16}$.

## One longer run with any number of changes

With many runs we can ask a more specific question. All runs except one are known to have the same length. How far from the end is the longer run?

> [!info] Position of the longer run
> **Theorem.** Suppose an interior word without S has $b\ge3$ runs. All have length $a\ge1$ except one of length $a+h$ with $h\ge1$. **Within this family** the vertex toponome determines $b,a,h$ and the position of the longer run up to reversal and reflection.
>
> For fixed $b,a,h$ compare positions $1\le i<j\le\lceil b/2\rceil$ counted from the nearer end. The corresponding polynomials $P_i,P_j$ satisfy
>
> $$
> \begin{aligned}
> P_i-P_j&=C_i t^\nu+O(t^{\nu+1}),\qquad \nu=2(a+1)i+6\\
> C_i&=\begin{cases}
> 1,&a\ge2\\
> F_{i+1}^2,&a=1
> \end{cases}
> \end{aligned}
> \tag{5}
> $$
>
> Here $F_1=F_2=1$ and $F_{k+2}=F_{k+1}+F_k$ are the Fibonacci numbers. With run lengths given and $a\ge2$, a single value $P_G(q)$ at any integer $q>1$ determines the position.

> [!note]- Proof and origin of the Fibonacci numbers
> **Proof.** The degree gives the length $m$, then $b=m-H_2$. Given two candidates for the common length, write $a$ for the smaller. By the formula for $H_i$ the first difference occurs at $H_{a+2}$ and equals $b-1$. For $d\le a+2$ both pieces of a one-change subword have length at most $a$, so every boundary qualifies. Two changes require $d\ge a+4$. Hence $p_{2a+6}$ distinguishes the candidates. Then $h=m-ab$.
>
> Orient both words with the longer run nearer the left end or in the middle. Constant subword counts agree. A subword with $r\ge1$ changes crosses $r+1$ consecutive runs and contains all $r-1$ internal runs in full. For $r<i$ the longer run can occupy each position in such an interval exactly once in both words. The remaining intervals have equal counts. Reflection takes care of the initial turn direction.
>
> At $r=i$ the longer run cannot be last in the interval in the first word, but it can in the second. All its other positions are available in both. The first word instead has one extra interval of ordinary runs. Thus the second word gives an additional occurrence only if the last piece has length at least $a+1$. The minimum distance is attained at lengths
>
> $$
> (1,\underbrace{a,\ldots,a}_{i-1},a+1),\qquad d=(a+1)i+2
> $$
>
> For $r>i$ the distance is at least $(r-1)a+2+r>(a+1)i+2$. By (2) it remains to count shortest paths for the one additional occurrence.
>
> Each choice of a long side instead of a short one costs two steps. Equality requires eliminating both neighboring switches. Hence we can change the choice only at a singleton internal run. Two adjacent positions cannot both change, as their shared switch would remain. Conversely any such nonadjacent subset gives a shortest path. Its endpoints stay fixed.
>
> For $a\ge2$ there is one path. For $a=1$ the number of subsets with no adjacent positions among $i-1$ places is $F_{i+1}$. The counts for zero and one place are 1 and 2, then split according to inclusion of the last place. Formula (2) gives the square, and the extra occurrence in the second word explains the positive sign in (5). When $C_i=1$, substituting an integer $q>1$ gives a difference congruent to $q^\nu$ modulo $q^{\nu+1}$. $\square$

> [!example] Five runs
> The second run of LRRLRL and the third run of LRLLRL are doubled. For $a=h=1$ and $i=2$ we get $\nu=14$ and $C_2=4$. Indeed the values of $p_{14}$ are $71\,150\,421\,544\,012$ and $71\,150\,421\,544\,008$. At $i=4$ we already have $C_4=25$, so a single congruence does not settle the question at 5.

## What remains open

Equality of the occurrence counts of each subword of length at most $k$ is called $k$-abelian equivalence. See the definition in the abstract of [Karhumäki, Puzynina, Rao, Whiteland](https://arxiv.org/abs/1605.03319). In (1), even agreement of the symmetry class totals at these lengths suffices for words of equal $m$ to agree in all $p_j$ through $2k+3$. Indeed, $d(v)\ge |v|$.

> [!example] Arbitrarily long initial agreement
> For any $k\ge1$, the words $L^kR^{k+2}$ and $L^{k+1}R^{k+1}$ have equal **total** counts by symmetry class through length $k+1$. Constant subword counts agree by the formula for $H_i$. Both pieces of a one-change subword have length at most $k$ and fit in both words. The first difference occurs at $H_{k+2}$, so the values of $p_{2k+6}$ differ by one.

The [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains#Two conjectures on full distinguishability|general reconstruction problem]] asks whether two inequivalent words of equal length can satisfy

$$
\sum_{v\ne\varnothing}(n_u(v)-n_{u'}(v))\Phi_v=0
$$

The counts are constrained. For example, $n_u(v)-\sum_{\alpha\in\{S,L,R\}}n_u(v\alpha)$ is 1 if $v$ ends the word and 0 otherwise. Thus merely comparing the number of equations with the number of counts does not settle the problem. General injectivity of $P_G(t)$ and sufficiency of $P_G(5)$ alone at known $N$ remain open.

When the words differ by reflection of one symmetric interval, [[en/Graph Transformations and Gluing/Spectra of Isomers/How Many Vertex Toponome Coefficients Determine the SLR Code#Reflecting a symmetric interval|cancellation of contributions]] can be tracked through the first difference. For distinct classes it occurs no later than $p_{4N-10}$. The same shortest path count explains [[en/Graph Transformations and Gluing/Spectra of Isomers/How Many Vertex Toponome Coefficients Determine the SLR Code#How the number 12 depends on the core size|the role of cycle size]] in the two-bend example.
## Provenance and verification

Expansion (1) follows by telescoping differences over intervals of the word. Formulas (2) and (3) are derived here from traces of Laplacian powers. The recovery proofs use this expansion and the vertex toponome recurrence from the first part of the series. Scientific priority has not been investigated separately.

The [exact verification program](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_subwords.py) reproduces the finite matrix calculations used in the proofs. Separately it tests (1) through degree 14 on 2,562 classes of nonempty words up to length 8, both path formulas on 7,564 classes up to length 9 and the full polynomials of four example pairs against direct calculations from edges.

Up to word length 28, first differences and values at 5 were checked for 819 pairs of two-run words and 97,097 pairs of three-run words. In 42 pairs the first difference is divisible by 5. Another 2,880 pairs were checked for (5) with $3\le b\le18$, $1\le a\le4$, $1\le h\le3$. These enumerations test the examples and the ranges of the formulas. The conclusions for arbitrary lengths rest on the proofs.
