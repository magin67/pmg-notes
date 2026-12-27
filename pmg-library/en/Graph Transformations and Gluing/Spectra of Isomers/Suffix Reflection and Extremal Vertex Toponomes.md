---
title: "Suffix Reflection and Extremal Vertex Toponomes"
date: 2026-12-27
updated: 2026-12-27
revision: 2
translated_revision: 2
status: draft
text_prepared_by: ChatGPT
lang: en
translation_key: suffix-reflection-and-extremal-vertex-toponomes
order: 15
description: "How suffix reflection changes the coefficients of the vertex toponome and which chains attain the extrema for fixed bend positions or a fixed number of hexagons."
---

The internal words LSLL and LSRR have bends in the same positions. Two letters change, yet only one pair of successive turns switches from equal to opposite directions. The vertex toponomes agree through grade nine. From grade ten on, every nonzero difference has the same sign. This gives a way to find the chains minimizing and maximizing the coefficients.

[[ru/Преобразования и сочленения графов/Спектры изомеров/Отражение хвоста и экстремальные вершинные топономы|Русская версия]] · [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions|Spectra of Isomers]] · [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions#Part III. Spectral distinguishability of chains|Part III. Spectral distinguishability of chains]]

## How to change one pair of successive turns

Consider open abstract chains of $N\ge4$ hexagons with unit edges. Neighbors share exactly one edge and its endpoints. Count that edge once. The entry and exit seams of each internal hexagon have disjoint vertex sets. Nonadjacent hexagons are disjoint and there are no other identifications. The vertex count is $n=4N+2$.

Omit the initial marker S from the [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains#Which words specify the same graph|SLR code]] $Sw$. In the internal word $w$, S denotes a straight step and L and R denote turns. Two turns are successive if no other turn intervenes. Straight hexagons may lie between them.

> [!info] Suffix reflection
> **Definition.** Let $u$ end in a turn and $v$ start with a turn, with $g\ge0$ straight hexagons between them. Reflecting the suffix means making the substitution
>
> $$
> w=uS^gv\quad\longmapsto\quad w'=uS^g\bar v
> $$
>
> To form $\bar v$, interchange L and R while preserving the order of the letters and every S. For each pair of successive turns within the suffix, whether the directions agree stays the same. This agreement changes only between the last turn of $u$ and the first turn of $v$.

![Two chains of six hexagons share the part LS, with LL changing to RR beyond the marked seam](images/Suffix%20Reflection%20in%20LSLL.svg)

**One straight hexagon between bends.** The three turn directions in LSLL form the sequence LLL. In LSRR they form LRR. The last two turns still agree. Changing a single letter would give LSRL and change both adjacencies. The terminal hexagons carry no letters.

In [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#Straightening a bend and reflecting the suffix|straightening a bend and reflecting the suffix]], a straight step replaced a bend. Here we keep every bend position.

## Which coefficients change

For the graph with internal word $w$, write the [[en/Graph Transformations and Gluing/Spectra of Isomers/Toponomes of Hexagonal Chains and Their Recurrences#Two evaluations of the same forest|univariate vertex toponome]] and the same coefficients in reverse order of powers.

$$
\begin{aligned}
P_w(t)&=\det(\mathbf I_n+t\mathbf L_w)=\sum_{j=0}^{n-1}p_j(w)t^j\\
Q_w(z)&=\det(z\mathbf I_n+\mathbf L_w)=z^nP_w(1/z)
\end{aligned}
$$

The coefficient $p_j$ counts spanning forests with $j$ edges and one chosen root in each component. In $Q_w$ the exponent $n-j$ counts components.

> [!info] From equal to opposite directions
> **Theorem.** Suppose the selected turns in $w$ have the same direction. Put $\Delta p_j=p_j(w')-p_j(w)$ and $d=4g+6$. Then
>
> $$
> \begin{aligned}
> \Delta p_j&=0 &&(0\le j<d)\\
> \Delta p_d&=1\\
> \Delta p_j&>0 &&(d<j\le n-2)\\
> \Delta p_{n-1}&=0
> \end{aligned}
> \tag{1}
> $$
>
> If the selected turns in $w$ have opposite directions, all nonzero differences reverse sign. For fixed $u,v$ the difference $Q_{w'}-Q_w$ is independent of $g$.

The proof builds on the [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome#What stays fixed as the gap grows|two-bend formula]]. In each fragment compare the two choices of a root at the endpoints of the exit seam. A straight step preserves the difference of the corresponding minors in the variable $z$. Reflection changes its sign. The two lemmas below give the product of these differences and establish the signs of all its coefficients.

> [!example] The six hexagons in the diagram
> With $u=L$, $v=LL$ and $g=1$ we have $n=26$ and $d=10$. Direct calculation from the edges gives
>
> | Word | $p_6$ | $p_{10}$ | $p_{24}$ |
> |---|---:|---:|---:|
> | LSLL | 31 428 623 | 12 079 731 824 | 34 824 231 |
> | LSRR | 31 428 623 | 12 079 731 825 | 34 855 331 |
>
> All coefficients through $p_9$ agree. Changing just the first turn after S in LSLL gives LSRL, for which already $p_6=31\,428\,624$.
>
> Remove the straight hexagon. Now the first difference occurs at $p_6$ and the sum of differences stays the same.
>
> $$
> \begin{aligned}
> P_{LSRR}(1)-P_{LSLL}(1)&=12\,674\,871\\
> P_{LRR}(1)-P_{LLL}(1)&=12\,674\,871
> \end{aligned}
> $$

## Why the gap length drops out

Recall the endpoint order. With output $(a,b)$ on the old fragment, the new hexagon has entry $(v_0,v_1)=(b,a)$. Number its vertices in cyclic order. The outputs for L, S, R are $(v_2,v_3)$, $(v_3,v_4)$, $(v_4,v_5)$ respectively.

Given a word $x$, assemble the first hexagon and those labeled by $x$, leaving off the final hexagon. This fragment has $|x|+1$ hexagons. Let $(a,b)$ be its ordered output and $\mathbf A=z\mathbf I+\mathbf L$ its matrix. Take the difference of two coordinates of the [[en/Graph Transformations and Gluing/Spectra of Isomers/Toponomes of Hexagonal Chains and Their Recurrences#Five polynomials at the seam|seam passport]] in the variable $z$.

$$
D_x(z)=\det\mathbf A_{\widehat a}-\det\mathbf A_{\widehat b}
$$

Delete the indicated row and column without recomputing degrees. The vertex $a$ is the root of its component in the first term and $b$ in the second. The exponent of $z$ counts components with a free choice of root. Here $D_x$ denotes the difference of two principal minors.

> [!info] Two fragments and one seam
> **Lemma 1.** Write $v^\leftarrow$ for $v$ read in reverse order without exchanging letters. Then
>
> $$
> \boxed{Q_{w'}(z)-Q_w(z)=D_u(z)D_{v^\leftarrow}(z)}
> \tag{2}
> $$
>
> Appending a straight hexagon to any fragment gives $D_{xS}=D_x$.

For two bends Dot used the symmetric and antisymmetric parts of the boundary state. Formula (2) needs just one difference of minors at the ordered output of each fragment.

> [!note]- Proof of Lemma 1
> **Proof.** First take $z>0$. Cut the chain just before $v$. The left fragment has word $uS^g$. Read the right one from the right end. Reverse the traversal orientation on each hexagon there. If the old output was $(v_j,v_{j+1})$, start at $(v_{j+1},v_j)$ with indices decreasing modulo 6. Positions $j,j+1$ now contain $v_1,v_0$. The letter is preserved and the old entry order is reversed. This yields $v^\leftarrow$ with the same order of endpoints at the cut as on the left by the [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains#Endpoint order and the three letters|entry rule swapping the endpoints]].
>
> Eliminate the internal vertices of each part by a Schur complement. This gives two blocks $\mathbf X,\mathbf Y$ of order two and determinants $d_X,d_Y$ of the eliminated blocks. The left minors are $d_X X_{22}$ and $d_X X_{11}$, with the same rule on the right.
>
> Both fragments include the shared edge and one term $z$ at each endpoint. To count them once, subtract
>
> $$
> \mathbf E=\begin{pmatrix}z+1&-1\\-1&z+1\end{pmatrix}
> $$
>
> Before reflection the determinant is $d_Xd_Y\det(\mathbf X+\mathbf Y-\mathbf E)$. Reflection swaps the diagonal entries of $\mathbf Y$. Symmetry preserves the off-diagonal entries. Subtracting the determinants of order two gives
>
> $$
> \begin{aligned}
> Q_{w'}-Q_w&=d_Xd_Y(X_{22}-X_{11})(Y_{22}-Y_{11})\\
> &=D_{uS^g}D_{v^\leftarrow}
> \end{aligned}
> $$
>
> It remains to remove the straight steps. Suppose the old output after elimination has diagonal entries $\alpha,\beta$ in the order $(a,b)$ and off-diagonal entry $-\delta$. The attached cycle has diagonal entries
>
> $$
> \beta+1,\ \alpha+1,\ z+2,\ z+2,\ z+2,\ z+2
> $$
>
> The entry edge has value $-\delta$ and the other five edges have value $-1$. Denote the matrix by $\mathbf W$ and put $M_i=\det\mathbf W_{\widehat{v_i}}$. Deleting an output vertex leaves a path. For $y=z+2$, $A=\alpha+1$, $B=\beta+1$ put
>
> $$
> K_0=1,\qquad K_1=y,\qquad K_{i+1}=yK_i-K_{i-1}
> $$
>
> Expanding at the entry edge gives, for exit S,
>
> $$
> \begin{aligned}
> M_3&=(K_2 B-K_1)(K_1 A-1)-\delta^2K_2K_1\\
> M_4&=(K_2 A-K_1)(K_1 B-1)-\delta^2K_2K_1
> \end{aligned}
> $$
>
> Thus $M_3-M_4=(K_1^2-K_2)(B-A)=\beta-\alpha$. Multiplying by the old interior determinant gives $D_{xS}=D_x$. The polynomial identity proved for $z>0$ holds for every $z$. $\square$


## What determines the sign

> [!info] The sign at the end of a fragment
> **Lemma 2.** Let $m=|x|\ge1$. If the last letter of $x$ is L, the coefficients of $-D_x(z)$ are strictly positive in degrees 1 through $4m+2$, the leading coefficient is 1 and all other coefficients vanish. If the last letter is R, the same holds for $D_x(z)$.

> [!note]- Proof of Lemma 2
> **Proof.** Reflecting the whole fragment swaps the output endpoints, so $D_{\bar x}=-D_x$. Consider a final L. Before attaching it we have $m$ hexagons, with both output endpoints $a,b$ of degree 2. Their respective neighbors other than each other are distinct vertices $i,k$.
>
> Take the principal block $\mathbf H=z\mathbf I+\mathbf H_0$ of the previous matrix on the remaining $4m$ vertices. Write $d_0=\det\mathbf H$. For $z>0$ put
>
> $$
> p=(\mathbf H^{-1})_{ii},\qquad
> q=(\mathbf H^{-1})_{kk},\qquad
> r=(\mathbf H^{-1})_{ik}
> $$
>
> For the Schur complement on $a,b$, in the notation of Lemma 1,
>
> $$
> \alpha=z+2-p,\qquad\beta=z+2-q,\qquad\delta=1+r
> $$
>
> The new output is $v_2,v_3$. As for a straight step, we obtain
>
> $$
> M_2=(K_3B-K_2)A-\delta^2K_3,\qquad D_x=d_0(M_2-M_3)
> $$
>
> Introduce three quantities
>
> $$
> U=1-p-r,\quad V=1-q-r,\quad F=(1-p)(1-q)-r^2
> $$
>
> Substituting $M_3$ from the first lemma and collecting terms gives
>
> $$
> \begin{aligned}
> -D_x/d_0
> &=(z+2)(\alpha\beta-\delta^2-z\beta-z)-(z+1)(\beta-\alpha)\\
> &=(z+2)(F+zr)+(z+1)(z+3)U+V
> \end{aligned}
> \tag{3}
> $$
>
> We need the signs of the **coefficients** after multiplying by $d_0$. The row sums give $\mathbf H\mathbf1=z\mathbf1+e_i+e_k$, where $e_i,e_k$ are coordinate unit vectors. Multiplying by the inverse gives
>
> $$
> \begin{aligned}
> d_0U&=z(\operatorname{adj}(\mathbf H)\mathbf1)_i\\
> d_0V&=z(\operatorname{adj}(\mathbf H)\mathbf1)_k
> \end{aligned}
> $$
>
> Each entry of the adjugate has nonnegative coefficients. Indeed, for arbitrary indices $s,h$ take the coefficient of $\varepsilon$ in
>
> $$
> \det(\mathbf H+\varepsilon e_h e_s^{\mathsf T})
> $$
>
> This gives entry $(s,h)$ of the adjugate. Expand the determinant in the diagonal terms $z$. Each coefficient is a sum of such entries for principal blocks of $\mathbf H_0$ retaining both indices.
>
> Every nonempty block is positive definite. Its quadratic form is a sum of squared edge differences with zero values at the deleted vertices. Connectivity ensures that each remaining component meets the deleted set along an edge. For a nonnegative right-hand side, a negative minimum of the solution would propagate to every neighbor and ultimately to the zero boundary, which is impossible. Hence the inverse is entrywise nonnegative. Multiplication by the positive determinant preserves the signs.
>
> All diagonal entries of the inverse are strictly positive. A block retaining a given diagonal entry exists for every size from 1 to $4m$. Thus $d_0U,d_0V$ have strictly positive coefficients in degrees 1 through $4m$ and leading coefficient 1. The polynomial $d_0r$ has nonnegative coefficients and degree at most $4m-1$.
>
> Finally, the matrix determinant lemma for a rank-two update gives
>
> $$
> d_0F=\det(\mathbf H-e_i e_i^{\mathsf T}-e_k e_k^{\mathsf T})
> $$
>
> On the right we have $z\mathbf I$ plus the Laplacian after deleting $a,b$ and recomputing degrees. By the rooted forest formula its determinant has nonnegative coefficients and zero constant term. In (3) the term $(z+1)(z+3)d_0U$ alone contributes strictly positively to every degree from 1 through $4m+2$. The other terms have lower degree and cannot decrease any coefficient. $\square$

> [!note]- Completion of the proof of the theorem
> **Proof.** The last letters of $u$ and $v^\leftarrow$ are the two selected turns. When they point the same way, the factors in (2) have the same sign. By Lemma 2, the product has strictly positive coefficients in all degrees from 2 to
>
> $$
> 4(|u|+|v|)+4=n-(4g+6)
> $$
>
> The leading coefficient is 1 and all coefficients outside this range vanish. Substituting $1/t$ for $z$ and multiplying by $t^n$ gives (1). Reflecting again restores the original chain and reverses the sign of the difference. $\square$

Thus in the variable of the vertex toponome the gap contributes a single factor.

$$
P_{uS^g\bar v}(t)-P_{uS^gv}(t)
=t^{4g}\big(P_{u\bar v}(t)-P_{uv}(t)\big)
$$

## When the bend positions are fixed

> [!info] Extremal directions
> **Corollary 1.** Fix all bend positions. For every $t>0$, the minimum of $P_w(t)$ occurs when all turns point the same way and the maximum when they alternate, skipping S. In each case the directions are determined up to a global reflection. With zero or one bend the extremes coincide.
>
> For a single $p_j$ with $0\le j\le n-2$, the requirement of equal directions for the minimum or different directions for the maximum applies precisely to consecutive turns separated by a number $g$ of straight steps satisfying
>
> $$
> 4g+6\le j
> $$
>
> The other gaps impose no restrictions. The coefficient $p_{n-1}$ is independent of the directions.

> [!note]- Proof of Corollary 1
> **Proof.** Choose the direction of the first turn. For each subsequent turn we need only decide whether to keep the preceding direction or change it. This realizes any set of choices. Reflecting a suffix toggles exactly one choice.
>
> By (1), removing any change of direction strictly decreases $P_w(t)$ for $t>0$. The reverse operation strictly increases it. For $p_j$ in the stated range the step is strict exactly when $4g+6\le j$. Thus every prescribed choice is necessary, and once these choices are made the remaining ones can be varied without affecting the coefficient. $\square$

For example, in grade six only the last pair of turns matters in LSLL and LSRR. Both chains minimize $p_6$ at these bend positions. In grade ten both pairs count, and of the two chains only LSLL still attains the minimum.

## Recovering directions from the gaps

Suppose the bend positions are known. Let $f_i$ indicate whether two successive turns agree. It is 1 for equal directions and 0 for opposite directions. There are $g_i$ straight hexagons between these turns.

> [!info] First difference at prescribed bend positions
> **Corollary.** Compare two words at these positions with labels $f_i$ and $f'_i$. If the label lists differ, put
>
> $$
> g=\min_{f_i\ne f'_i}g_i,\qquad c=\sum_{g_i=g}(f_i-f'_i)
> $$
>
> The coefficients agree below grade $4g+6$. At that grade $p_{4g+6}(w')-p_{4g+6}(w)=c$. For pairwise distinct $g_i$, the first $4N-10$ coefficients suffice to recover all directions up to global reflection for any number of bends.

> [!note]- Proof and reconstruction procedure
> **Proof.** Change the differing labels one at a time by suffix reflection. By (1) each step has first term $(f_i-f'_i)t^{4g_i+6}$. Sum the differences. For distinct lengths a single contribution remains at the lowest degree. Since $g\le N-4$, the index is at most $4N-10$.
>
> Order the gaps by increasing $g_i$. At each step retain the known labels and temporarily set the remaining ones to zero. Compare the calculated coefficient $p_{4g_i+6}$ with the given one. Equality means the current label is zero. If the given coefficient is one smaller, the label is one. The longer gaps cannot yet affect this coefficient. Choosing the first turn now determines all the others. $\square$

For LSLL and LSRR first check the last pair of turns using $p_6$, then the first pair using $p_{10}$. Equal lengths allow cancellation. When $c=0$, [[en/Graph Transformations and Gluing/Spectra of Isomers/How Many Vertex Toponome Coefficients Determine the SLR Code#Reflecting a symmetric interval|subword contributions]] and the [[en/Graph Transformations and Gluing/Spectra of Isomers/How Many Vertex Toponome Coefficients Determine the SLR Code#Four bends at prescribed positions|four-bend comparison]] can resolve some cases.

## When only the number of hexagons is fixed

> [!info] Extremal chains
> **Corollary 2.** Among all open SLR chains with given $N\ge4$, for every $t>0$,
>
> $$
> \boxed{P_{L^{N-2}}(t)\le P_w(t)\le P_{S^{N-2}}(t)}
> $$
>
> Each bound is attained only by the corresponding word up to [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains#Which words specify the same graph|code symmetries]]. Each $p_j$ for $6\le j\le n-2$ has the same unique minimum and maximum.
>
> For $p_4,p_5$ all words without internal S and only those words attain the minimum. The straight chain remains the unique maximizer. The coefficients $p_0,p_1,p_2,p_3,p_{n-1}$ agree for all chains of this length.

> [!note]- Proof of Corollary 2
> **Proof.** By the [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#Straightening a bend and reflecting the suffix|straightening theorem, formula (25)]], replacing a turn by a straight step while reflecting the suffix strictly increases all $p_j$ from 4 through $n-2$ and preserves the others. Iterating leads to the straight chain and proves the claims about the maximum and the common coefficients.
>
> Conversely, replacing any internal S by a turn and reflecting the suffix strictly decreases those same coefficients. This leaves only words without S as candidates for the minimum. Now $g=0$ for every consecutive pair. By Corollary 1 all directions are equivalent for $p_4,p_5$, while from $p_6$ through $p_{n-2}$ every turn must point the same way to minimize the coefficient. This also gives the minimum for every $t>0$. $\square$

> [!example] Two different maxima for six hexagons
> | Word | $p_4$ | $p_5$ | $p_6$ | $P_w(1)$ |
> |---|---:|---:|---:|---:|
> | LLLL | 430 791 | 4 172 446 | 31 427 455 | 1 705 952 988 831 |
> | LRLR | 430 791 | 4 172 446 | 31 427 458 | 1 709 242 570 740 |
> | SSSS | 430 795 | 4 172 646 | 31 432 122 | 1 750 195 109 835 |
>
> With four bends, LRLR gives the largest sum. When the number of bends is free, SSSS gives the largest sum. The difference in $p_6$ between LRLR and LLLL is three. Each of the three changes of direction adds one.

**Scope.** A chain turning the same way throughout may overlap itself or create extra contacts when laid out on a hexagonal lattice. The abstract graph identifies only the prescribed seams. Finding the extrema under a lattice constraint forbidding extra contacts requires separate analysis.

## Origin and verification

Dot’s original observation for two bends concerned a difference of spectral polynomials. Formula (2) extends it to arbitrary fragments. The sign lemma and comparison at fixed bend positions are derived here. The argument for all chains also uses the straightening theorem. Scientific priority has not been investigated.

The [verification script](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_reflection.py) checks the seam formulas symbolically. For 12 reflections with three and four bends it independently constructs the graphs and computes determinants and minors from their edges. Recurrence checks cover 6560 differences of terminal minors and 39 376 suffix reflections for $N\le10$. The bounds and equality cases for every coefficient were checked for all 9837 internal words with $4\le N\le10$. The proofs above hold for arbitrary length.
