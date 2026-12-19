---
title: "Toponomes of Hexagonal Chains and Their Recurrences"
date: 2026-12-19
updated: 2026-12-20
revision: 2
translated_revision: 3
status: draft
text_prepared_by: ChatGPT
lang: en
translation_key: hexagonal-chain-toponome-recurrences
order: 4
description: "How to compute the vector and vertex toponomes from an SLR code and test whether a polynomial belongs to the family of hexagonal chains."
---

A third hexagon can continue the first two in a straight line or turn to one side. Either way, the chain has $62\,480$ spanning forests. If we choose a root in each tree, the straight chain has $14\,641$ more possibilities. What information about the first two hexagons lets us predict this difference?

[[ru/Преобразования и сочленения графов/Спектры изомеров/Топономы гексагональных цепочек и их рекурсии|Русская версия]] · [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions|Spectra of Isomers]] · [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions#Part I. Toponomes and spectra of chains|Part I. Toponomes and spectra of chains]]

## Two evaluations of the same forest

Consider an open chain of $N\ge1$ hexagons with unit conductances. Adjacent hexagons share exactly one edge and its endpoints. The input and output seams of an internal hexagon are vertex-disjoint. Nonadjacent hexagons are disjoint. There are no further identifications. We count the shared edge once, so each subsequent core adds four vertices and five edges. The graph has $n=4N+2$ vertices and $5N+1$ edges.

> [!info] From the full toponome to two polynomials
> In the full toponome $T_G(\mathbf x)$ of the forest expansion of $\exp L_G$, a tree with $k\ge1$ edges contributes a factor $x_k$. An isolated vertex contributes $1$. Both [[en/Polyform Algebra and Combinatorics/Polynomial toponomes/Vector and Vertex Normalizations of Toponomes#One-variable toponomes|one-variable evaluations]] preserve the grade of a forest, its number of edges.
>
> $$
> \begin{aligned}
> F_G(t)&=T_G\big|_{x_k=t^k}=\sum_j f_jt^j\\
> P_G(t)&=T_G\big|_{x_k=(k+1)t^k}=\sum_j p_jt^j
> \end{aligned}
> $$
>
> The **vector toponome** counts each forest once. In the **vertex toponome** each tree receives one of $k+1$ possible roots. This explains the forest interpretation of $f_j$ and $p_j$.

For example, a two-edge path and a separate edge have type $x_2x_1$. Their contribution to $F_G$ is $t^3$ and to $P_G$ is $6t^3$. If a new edge joins these trees as the chain grows, the resulting tree has four edges and five possible roots. To compute $P_G$ we need to know which trees meet at the seam.

By the [[en/Polyform Algebra and Combinatorics/Polynomial toponomes/Forest Coefficients and the Laplacian Polynomial#Summing minors and the Laplacian polynomial|matrix-forest theorem]],

$$
P_G(t)=\det(\mathbf I_n+t\mathbf L_G),\qquad
\chi_G(\xi)=\xi^nP_G(-1/\xi)
$$

The second equality converts the result to the characteristic polynomial of the Laplacian. Both recurrences below use $t$ directly.

## One step and three outputs

For $N\ge2$ the [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains#The chains being encoded|full code]] has the form $w=Su$. The first S is a marker. The internal word $u$ contains one letter for each of the $N-2$ intermediate hexagons.

Write $(a,b)$ for the ordered pair on the old seam. On the new hexagon set $(v_0,v_1)=(b,a)$. Since the edge $ab$ is already present, we need only add the path

$$
a,\ v_2,\ v_3,\ v_4,\ v_5,\ b
$$

The output pair is $(v_2,v_3)$ for L, $(v_3,v_4)$ for S and $(v_4,v_5)$ for R. The chosen pair becomes the input at the next step. The arrow orders the endpoints of a seam in an undirected graph.

![The three outputs on the second hexagon. Boundary minors and the coefficient sums after adding the third hexagon](images/Boundary%20and%20Toponomes%20of%20a%20Hexagonal%20Chain.svg)

**Reading the figure.** The red arrow runs from $a$ to $b$ and the blue arrow marks the output. The solid edges form the same graph in all three panels. At $t=1$ its vertex toponome is $28\,435$. The values $B_+(1)$ and $C_+(1)$ below each diagram count the choices when we fix a root at the first or second endpoint of the blue arrow. These counts already depend on the output. Dashed lines show where the third hexagon will go.

## The vector toponome and the role of the pentagon

For each forest of the part already built, it suffices to remember whether the endpoints of the active seam are connected. Split $F_N$ into the sums $f_N^{\mathrm c}$ and $f_N^{\mathrm d}$ for connected and separated endpoints. We take a single edge as the initial graph at $N=0$. The column of these sums is then $(t,1)^{\mathsf T}$.

> [!info] One recurrence for all configurations
> **Proposition.** The number of hexagons determines the vector toponome of the open chain for every choice of outputs. For $N\ge0$ we have
>
> $$
> \begin{aligned}
> F_0&=1+t,\qquad F_1=(1+t)^6-t^6\\
> F_{N+2}&=a(t)F_{N+1}-t^4(1+t)^4 F_N\\
> a(t)&=1+5t+10t^2+10t^3+6t^4
> \end{aligned}
> $$
>
> This is the case $m=6$ of [[en/Graph Transformations and Gluing/Chains of cores/The Laplacian Exponential in Graph Weaving#The ordinary forest polynomial and a second-order recurrence|formulas (10) and (11) for weaving graphs]]. Here we may choose the output afresh at every step.

> [!note]- Proof of the vector toponome recurrence
> **Proof.** Set $h_6=(1+t)^4$. One edge of the new path is the output. If the old endpoints are separated, every subset of path edges is admissible. The new endpoints are connected exactly when the subset includes the output edge. This gives the second column of the matrix
>
> $$
> \begin{pmatrix}f_{N+1}^{\mathrm c}\\f_{N+1}^{\mathrm d}\end{pmatrix}
> =\mathbf W_6
> \begin{pmatrix}f_N^{\mathrm c}\\f_N^{\mathrm d}\end{pmatrix},
> \qquad
> \mathbf W_6=
> \begin{pmatrix}
> th_6+(1-t)t^4&th_6\\
> h_6-t^4&h_6
> \end{pmatrix}
> $$
>
> If the old endpoints are connected, taking all five new edges would close a cycle. Admissible subsets containing the output edge contribute $t(h_6-t^4)$. Without that edge the output endpoints are connected by a detour exactly when all four remaining edges are present. This contributes $t^4$. The remaining $h_6-t^4$ accounts for separated output endpoints. This gives the first column regardless of the location of the output.
>
> The matrix has trace $a(t)$ and determinant $t^4h_6$. By the Cayley–Hamilton theorem both coordinates and their sum satisfy the stated recurrence. On the first hexagon only the full cycle is forbidden, giving $F_1$. $\square$

Why is the coefficient in $a(t)$ at $t^4$ equal to six? The trace adds the transitions that preserve the state of the endpoints. Keeping them separated contributes $h_6$. Keeping them connected contributes $t(h_6-t^4)$ when the output edge is present and a further $t^4$ from the detour. The first two terms together give the vector toponome of the pentagon.

$$
\boxed{a(t)=\underbrace{(1+t)^5-t^5}_{F_{C_5}(t)}+t^4}
$$

If the vector toponome of a unit-weight graph has linear coefficient $5$, the graph has five available edges. They admit only $\binom54=5$ four-edge subsets. Thus $a(t)$ itself cannot be such a toponome. The vertex toponome of a unit-weight graph is also ruled out because its linear coefficient is twice the number of edges.

## Five polynomials at the seam

For the vertex toponome we use the [[en/Graph Transformations and Gluing/Chains of cores/The Laplacian Exponential in Graph Weaving#Rooted weights and five boundary coordinates|five boundary coordinates for rooted weights]]. This is the same [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Transfer to a New Boundary#Five coordinates and their meaning|spectral passport]] written for $\mathbf H=\mathbf I_n+t\mathbf L_G$. The subscript $+$ indicates the choice of matrix.

> [!info] State on an ordered pair
> **Definition.** Set $s_+=(P,B_+,C_+,D_+,E_+)^{\mathsf T}$, where
>
> $$
> \begin{aligned}
> P&=A_+=P_G(t)=\det\mathbf H\\
> B_+&=\det\mathbf H_{\widehat a},\qquad
> C_+=\det\mathbf H_{\widehat b}\\
> D_+&=(\operatorname{adj}\mathbf H)_{ab}\\
> E_+&=\det\mathbf H_{\widehat{a,b}}
> \end{aligned}
> $$
>
> A hat denotes deletion of rows and columns without recomputing vertex degrees. In $D_+$ we take the cofactor with its sign. The empty determinant equals $1$.

| Polynomial | Choice of roots |
|---|---|
| $P$ | Choose a root freely in each component |
| $B_+$ | In the component containing $a$ the root is $a$ |
| $C_+$ | In the component containing $b$ the root is $b$ |
| $D_+$ | Both vertices belong to the same tree rooted at $a$ |
| $E_+$ | The vertices $a,b$ are roots of two different trees |

Roots in all other components are free. The first four rows follow from [Theorems 5 and 6 of Chebotarev and Shamis](https://arxiv.org/pdf/math/0602575#page=5) with weight $t$ on every edge. For the last row see the [[en/Graph Transformations and Gluing/Chains of cores/The Laplacian Exponential in Graph Weaving#Rooted weights and five boundary coordinates|derivation of formula (12) with two prescribed roots]]. The coordinates satisfy $PE_+=B_+C_+-D_+^2$.

## Three recurrence matrices for the code

Four new vertices lie on the five-edge path. Deleting the two endpoints of the output edge leaves two of these four vertices. For L both lie on the side of $b$, for S one lies on each side, and for R both lie on the side of $a$. This observation gives a simple way to write all the matrix rows.

Set $y=1+2t$. Let $K_j$ denote the determinant of the block of $j$ consecutive new vertices with diagonal entries $y$ and adjacent entries $-t$. Expansion along the first row gives

$$
K_0=1,\qquad K_1=y,\qquad
K_j=yK_{j-1}-t^2K_{j-2}\quad(2\le j\le4)
$$

Write the correction at an old endpoint as $V_0=t$ and $V_j=tK_j-t^2K_{j-1}$ for $1\le j\le4$. If deleting output vertices leaves $i$ new vertices on the side of $a$ and $j$ on the side of $b$, use the linear expression

$$
Z_{ij}=K_iK_jP+V_iK_j B_++K_iV_j C_++V_iV_j E_+
\tag{1}
$$

> [!info] One step for the vertex toponome
> **Theorem.** After one hexagon is added the first coordinate is the same for all outputs,
>
> $$
> \boxed{P'=K_4P+V_4(B_++C_+)-2t^5D_++c(t)E_+}
> \tag{2}
> $$
>
> The coefficients are
>
> $$
> \begin{aligned}
> K_4&=(1+3t+t^2)(1+5t+5t^2)\\
> V_4&=t(1+t)(1+6t+9t^2+t^3)\\
> c(t)&=t^2(1+2t)(1+4t+2t^2)
> \end{aligned}
> $$
>
> The table specifies the remaining rows of the three matrices $\mathbf N_\alpha(t)$. Evaluate all $Z_{ij}$ on the old state.
>
> | Output $\alpha$ | $B'_+$ | $C'_+$ | $E'_+$ |
> |:---:|:---:|:---:|:---:|
> | L | $Z_{03}$ | $Z_{12}$ | $Z_{02}$ |
> | S | $Z_{12}$ | $Z_{21}$ | $Z_{11}$ |
> | R | $Z_{21}$ | $Z_{30}$ | $Z_{20}$ |
>
> For every output $D'_+=tE'_++t^4D_+$. Together these formulas give $s'_+=\mathbf N_\alpha(t)s_+$ without polynomial division.
>
> This specializes the [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Transfer to a New Boundary#Why transfer closes on five coordinates|transfer theorem]] to the [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains#Letter codes and spectral matrices|SLR ordering of contacts]]. We derive the explicit rows in terms of $K_j,V_j$ below.

> [!note]- Proof of the boundary coordinate formulas
> **Proof.** Eliminate all old vertices except $a,b$. Retain the factor $E_+$ in each of the five determinants. At the old endpoints we obtain the Schur complement
>
> $$
> \mathbf S=\frac{1}{E_+}
> \begin{pmatrix}C_+&-D_+\\-D_+&B_+\end{pmatrix},
> \qquad \det\mathbf S=P/E_+
> $$
>
> We can work over the field of rational functions since $E_+(0)=1$. The new path increases both diagonal entries of $\mathbf S$ by $t$. The connection between the old endpoints is already included in $\mathbf S$.
>
> Deleting one or both output vertices splits the new path. On the side of $a$ a block of size $i$ remains. Eliminating it gives a factor $K_i$ and changes the total increment at $a$ to $t-t^2K_{i-1}/K_i=V_i/K_i$. For $i=0$ only $t$ remains because we retain the degree of $a$ when deleting its neighbor. On the side of $b$ we likewise obtain $K_j$ and $V_j/K_j$.
>
> Expanding the determinant
>
> $$
> E_+ K_iK_j\det\left(
> \mathbf S+\operatorname{diag}(V_i/K_i,V_j/K_j)
> \right)
> $$
>
> gives (1). For example, with output L, deleting $v_2$ leaves three vertices on the side of $b$. Deleting $v_3$ leaves one on the side of $a$ and two on the side of $b$. Deleting both leaves two on the side of $b$. This gives $Z_{03},Z_{12},Z_{02}$. Moving the output one edge along the path increases the first index by one and decreases the second by one.
>
> In the permutation expansion of the cofactor $D'_+$ a simple path joins the output endpoints. The remaining vertices give a principal minor. Each edge contributes the negative of its off-diagonal entry. Indeed, closing a path of length $r$ into a permutation cycle gives sign $(-1)^r$. The direct path along the output edge contributes $tE'_+$. In the reduced matrix the detour uses all six vertices, the other four edges and the entry $-D_+/E_+$. Including the outside factor $E_+$ gives $t^4D_+$. $\square$

> [!note]- Proof of the formula for the toponome itself
> **Proof.** Eliminating the old interior vertices leaves on the pair $(a,b)$ the matrix $\mathbf S$ with diagonal $C_+/E_+,B_+/E_+$ and off-diagonal entries $-D_+/E_+$. The old vertices contribute a factor $E_+$. For $P'$ we keep the whole new path. Eliminating the four new vertices gives a factor $K_4$ and adds the following matrix to $\mathbf S$
>
> $$
> \frac{1}{K_4}
> \begin{pmatrix}V_4&-t^5\\-t^5&V_4\end{pmatrix}
> $$
>
> Indeed, in the inverse of the four-vertex block the two extreme diagonal entries are $K_3/K_4$, and the entry between endpoints is $t^3/K_4$ by expansion of the corresponding cofactor. The coupling to the block on either side is $-t$.
>
> Expand the determinant of the sum of the two matrices with the factor $E_+K_4$. The term containing $\det\mathbf S$ is $K_4P$. The mixed terms give $V_4(B_++C_+)-2t^5D_+$. The coefficient of $E_+$ is
>
> $$
> \frac{V_4^2-t^{10}}{K_4}
> =t^2K_4-2t^3K_3+t^4K_2=c(t)
> $$
>
> Here we used $K_3^2-K_4K_2=t^6$, a consequence of the recurrence for $K_j$. Substitution of $y=1+2t$ gives the three stated factorizations. The final formulas contain no division, so the identities also hold at values of $t$ for which an intermediate denominator vanishes. $\square$

## Starting and finishing the calculation

For the auxiliary edge and the first hexagon, respectively, we have

$$
\begin{aligned}
s_0&=(1+2t,1+t,1+t,t,1)^{\mathsf T}\\
s_1&=\mathbf N_S(t)s_0
\end{aligned}
$$

All edges of the first hexagon are equivalent, so any of them can serve as the output. For $N=1$ the first coordinate of $s_1$ already gives the answer.

For $N\ge2$ start with the **completed first hexagon**. Read the letters $u=\alpha_1\ldots\alpha_{N-2}$ from left to right. Then add the last hexagon and mark its output S for definiteness. With $\mathbf e_1=(1,0,0,0,0)^{\mathsf T}$ we obtain

$$
P_{Su}(t)=\mathbf e_1^{\mathsf T}\mathbf N_S(t)
\mathbf N_{\alpha_{N-2}}(t)\cdots\mathbf N_{\alpha_1}(t)s_1
\tag{3}
$$

The empty product of letter matrices is the identity. For two hexagons $u$ is empty, so only the final step acts on $s_1$. The initial S of the full code $Su$ adds no hexagon.

At $t=1$ we recover the [[en/Graph Transformations and Gluing/Spectra of Isomers/Rooted Forests and Decoding the Boundary State#Integer transfer and the terminal marking|integer decoding matrices]]. For example, the first row is $(55,34,34,-2,21)$ for all three outputs.

> [!note]- Checking the letter matrices against spectral transfer
> **Derivation.** For $t\ne0$ we have $\mathbf H_G(t)$ equal to $-t\mathbf M_G(-1/t)$, where $\mathbf M_G(\xi)=\xi\mathbf I_n-\mathbf L_G$. The five minors have orders $n,n-1,n-1,n-1,n-2$. Hence the spectral passport $s_G$ gives
>
> $$
> s_+=(-t)^{n-2}\mathbf R(t)s_G(-1/t),\qquad
> \mathbf R(t)=\operatorname{diag}(t^2,-t,-t,-t,1)
> $$
>
> Each step increases $n$ by four. For the [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains#Letter codes and spectral matrices|letter matrices]] $\mathbf U_\alpha$ the conversion takes the form
>
> $$
> \mathbf N_\alpha(t)=
> t^4\mathbf R(t)\mathbf U_\alpha(-1/t)\mathbf R(t)^{-1}
> $$
>
> Here $\mathbf U_\alpha$ already accounts for the swap of input endpoints. Cancelling powers of $t$ gives the polynomial matrices in the table, which are also defined at $t=0$. $\square$

## What changes at the third hexagon

For a single hexagon $F_1=(1+t)^6-t^6$ and $P_1=(1+t)^2(1+3t)^2(1+4t)$. Compare the first two steps of the recurrences using the coefficients of $t^j$ in the table.

| $j$ | $f_j$ for $N=1$ | $p_j$ for $N=1$ | $f_j$ for $N=2$ | $p_j$ for $N=2$ |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 | 1 |
| 1 | 6 | 12 | 11 | 22 |
| 2 | 15 | 54 | 55 | 206 |
| 3 | 20 | 112 | 165 | 1072 |
| 4 | 15 | 105 | 330 | 3395 |
| 5 | 6 | 36 | 462 | 6734 |
| 6 | 0 | 0 | 460 | 8290 |
| 7 | 0 | 0 | 320 | 6040 |
| 8 | 0 | 0 | 145 | 2325 |
| 9 | 0 | 0 | 35 | 350 |

At $t=1$ the vector recurrence gives $F_0(1)=2$, $F_1(1)=63$, $F_2(1)=1984$ and $F_3(1)=32\cdot1984-16\cdot63=62\,480$. The graph of two hexagons has a single vertex toponome and three ways to mark the output for the next step.

| Output on the second hexagon | $P(1)$ | $B_+(1)$ | $C_+(1)$ | $D_+(1)$ | $E_+(1)$ |
|:---:|---:|---:|---:|---:|---:|
| L | 28 435 | 12 331 | 12 694 | 4763 | 4707 |
| S | 28 435 | 12 694 | 12 694 | 4884 | 4828 |
| R | 28 435 | 12 694 | 12 331 | 4763 | 4707 |

The outputs L and R interchange $B_+$ and $C_+$. Formula (2) uses their sum, so both outputs give the same result at the third hexagon. Compare S and L. The difference of the five coordinates at $t=1$ is $(0,363,0,121,121)^{\mathsf T}$. Multiplying by the first row gives

$$
34\cdot363-2\cdot121+21\cdot121=14\,641
$$

> [!example] Two toponomes of the pentagon
> The vector recurrence involved $F_{C_5}(t)+t^4$. Comparing the full codes SS and SL brings in the **vertex** toponome of the same cycle, $P_{C_5}(t)=(1+5t+5t^2)^2$.
>
> $$
> \boxed{P_{SS}(t)-P_{SL}(t)=t^4P_{C_5}(t)^2}
> $$
>
> This is the [[en/Graph Transformations and Gluing/Spectra of Isomers/Two Isomers of Three Hexagons#Eliminating the end cores and the squared difference|identity for the difference of the characteristic polynomials]] in the variable $t$. The first unequal coefficients are $p_4(SS)=21\,509$ and $p_4(SL)=21\,508$. At $t=1$ the difference is $11^4$.

> [!example]- How two recurrence steps produce a square
> **Calculation.** Substitution of $s_1$ into the output table gives
>
> $$
> \big(\mathbf N_S(t)-\mathbf N_L(t)\big)s_1
> =t^3P_{C_5}(t)(0,y,0,t,1)^{\mathsf T}
> $$
>
> The difference first appears at the boundary of the second hexagon. Its first coordinate is still zero. At the third hexagon formula (2) multiplies the common factor by
>
> $$
> yV_4-2t^6+c(t)=t(1+5t+5t^2)^2
> $$
>
> This gives the stated square. The chain contains no $C_5$. Both graphs are bipartite since the two-coloring of each new hexagon can be chosen to agree on the shared edge.

Thus $P_G(t)$ of the part already built does not determine $P$ of its continuation if the seam is unknown. For fixed $N\ge2$ even the single coefficient $p_4$ takes $N-1$ different values. Indeed, [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#How the number of bends appears in the coefficients|each bend lowers it by one]] relative to the straight chain, and the bend count can range from $0$ to $N-2$.

## Recognizing the toponome of a chain

Suppose we are given a polynomial $Q(t)$ and its normalization. In a connected graph the maximum forest grade is $n-1$ and there is a spanning tree. Both evaluations therefore have $\deg Q=4N+1$, which determines the candidate number of hexagons $N$. Any polynomial of incompatible degree, including the zero polynomial, is ruled out.

> [!info] Membership criterion
> **Corollary.** Suppose $N=(\deg Q-1)/4$ is an integer and $N\ge1$.
>
> - For the vector normalization the necessary and sufficient condition is $Q=F_N$ from the second-order recurrence.
> - For the vertex normalization at $N=1$ check $Q=P_1$. For $N\ge2$ the necessary and sufficient condition is that at least one word $u\in\{S,L,R\}^{N-2}$ produce $Q$ by formula (3).

> [!note]- Proof of the criterion
> **Proof.** Every admissible chain has such a code, and the two recurrences compute its toponomes. Conversely, every word is realized by adding five edges and four new vertices at each step. The output is disjoint from the input, so nonadjacent hexagons acquire no common vertices. For the vector normalization we may take the straight chain. $\square$

Before enumeration it helps to check $Q(0)=1$. The linear coefficient must be $5N+1$ for $F_N$ and $10N+2$ for $P_G$. The leading coefficients are $\tau_N$ and $(4N+2)\tau_N$ respectively, because any vertex may serve as the root of a spanning tree. The [[en/Graph Transformations and Gluing/Chains of cores/Spanning-Tree Polynomials of Chains - Determinant and Recurrence#Recurrence in the number of cores|spanning tree recurrence]] gives $\tau_0=1$, $\tau_1=6$, $\tau_{N+2}=6\tau_{N+1}-\tau_N$.

For the vertex normalization at $N\ge2$ take $p_4$ of the straight chain and subtract $[t^4]Q$. Call the result $b(u)$, the candidate bend count. If it is not an integer between $0$ and $N-2$ there can be no match. For $k=b(u)$ there remain $2^k\binom{N-2}{k}$ words before accounting for [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains#Which words specify the same graph|reflection and reversal]]. In general the number of candidates may grow exponentially.

> [!example] Why we check the whole polynomial
> Take $Q(t)=P_{SS}(t)+t^{12}$. Its degree gives $N=3$. The constant, linear and leading coefficients pass the tests. The coefficient $p_4$ requires a straight chain. But the only such code SS has a coefficient of $t^{12}$ smaller by one. Thus $Q$ is not the vertex toponome of a hexagonal chain.

The criterion establishes existence. Uniqueness of the class from the whole polynomial has been proved in particular for [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome|two]] and [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Three Bends from the Vertex Toponome|three bends]]. The [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains#Two conjectures on full distinguishability|two distinguishability conjectures]] separate uniqueness in general from the stronger question of recovery from the sum $P_G(1)$ at known $N$.

## Independent verification

The [exact verification program](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_toponome_recurrences.py) uses integers and polynomials. Its `recognize` function tests membership for the specified normalization. The [drawing program](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/draw_slr_toponome_recurrences.py) reproduces the seam positions.

- For each output and both input states we enumerated all $32$ subsets of the new edges. For $C_5$ and every chain of up to three hexagons, direct enumeration of forests of the entire graph gave both evaluations as well.
- We checked the fifteen rows of the three matrices against minors of the one-step matrix with independent parameters for the old boundary block. We also checked the conversion from $\xi$ to $t$ and the substitution $t=1$.
- We assembled the graphs edge by edge for a single hexagon and for all internal words with $2\le N\le7$. We checked their sizes, connectivity, endpoint identifications and absence of unintended contacts. In all $365$ cases the complete vertex toponome agreed with the Laplacian calculation. Up to four hexagons we also checked the other four coordinates on the terminal pair.

These finite calculations check the formulas and examples. The proofs of the recurrences and the criterion apply to chains of arbitrary length.
