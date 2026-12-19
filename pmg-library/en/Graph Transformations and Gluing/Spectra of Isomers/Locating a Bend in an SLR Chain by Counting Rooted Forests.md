---
title: "Locating an SLR Chain Bend from the Sum of the Vertex Toponome Coefficients"
date: 2026-12-18
updated: 2026-12-20
revision: 4
translated_revision: 4
status: draft
text_prepared_by: ChatGPT
lang: en
translation_key: slr-bends-and-rooted-forests
order: 11
description: "How the sum of the vertex toponome coefficients locates a single bend at known length and distinguishes it from two or more bends."
---

Can we locate a bend given only the **sum of the coefficients of the vertex toponome** and the length of the chain? A chain of five cores has two essentially different positions for a single bend. Moving it from the second core to the third decreases the sum by $2\,092\,861$. We show why the decrease is strict at every length and how to tell that there is exactly one bend.

[[ru/Преобразования и сочленения графов/Спектры изомеров/Как распознать изгиб SLR-цепочки по числу корневых лесов|Русская версия]] · [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions|Spectra of Isomers]] · [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions#Part III. Spectral distinguishability of chains|Part III. Spectral distinguishability of chains]]

## What is given and what can be recovered

Consider an open chain of $N\ge2$ cycles $C_6$ with unit conductances. Neighbors share exactly one edge and its endpoints. Count that edge once. The input and output of each internal core are vertex-disjoint. Nonadjacent cores are disjoint and there are no other identifications. The graph has $n=4N+2$ vertices. An overlap in a drawing creates no contact.

> [!info] The word and the two arms
> **Definition.** The first letter of the full code $Su$ is a marker. The word $u$ describes the $N-2$ internal cores. Given the ordered input seam $(a,b)$, start numbering the next cycle at $(v_0,v_1)=(b,a)$. The exits $(v_2,v_3)$, $(v_3,v_4)$, $(v_4,v_5)$ correspond to L, S, R. Write $b(u)$ for the total number of L and R letters.
>
> Let $A_N$ have interior word $S^{N-2}$. In the one-bend chain $G_{m,k}$ the straight arms on either side of the turning core have $m,k\ge1$ cores. Thus $N=m+k+1$ and one representative word is $S^{m-1}LS^{k-1}$.

By the [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains|classification of SLR chains]], an unmarked graph corresponds to the class $[u]$ of a word up to reversal and a simultaneous interchange of L and R. For a single bend it therefore suffices to find the unordered pair $\{m,k\}$.

Take the [[en/Polyform Algebra and Combinatorics/Polynomial toponomes/Forest Coefficients and the Laplacian Polynomial|vertex toponome]] $P_G(t)=\det(\mathbf I_n+t\mathbf L_G)=\sum_j p_j(G)t^j$. By [Chebotarev and Shamis, Matrix-Forest Theorems, Theorem 5](https://arxiv.org/pdf/math/0602575#page=5) applied with conductances $t$, the coefficient $p_j(G)$ counts spanning forests with $j$ edges and one chosen root per component. The coefficient sum counts all such forests regardless of edge count. We can index the toponome by the full code of the chain including its marker.

$$
\begin{aligned}
P_{Su}(1)&=P_{G(Su)}(1)=\sum_j p_j(G(Su))\\
Q_G(z)&=\det(z\mathbf I_n+\mathbf L_G)=z^nP_G(1/z)\\
q_2(G)&=[z^2]Q_G(z)=p_{n-2}(G)
\end{aligned}
$$

The vertex toponome $P_G$ indexes each forest by its edges and $Q_G$ by its components. Thus $q_2$ is the same coefficient as $p_{n-2}$ for forests with two components. We compare it with the sum of all coefficients. For the straight chain the sum is $P_{A_N}(1)$.

![Five cores with no bend, a bend at core two and a bend at core three](images/One%20Bend%20in%20a%20Chain%20of%20Five%20Cores.svg)

The two seams of the turning core are red. The remaining shared edges are blue. The interior word appears above each chain.

> [!example] Five cores, 22 vertices
> | $u$ | Arms | $q_2$ | $P_{Su}(1)$ |
> | --- | --- | ---: | ---: |
> | SSS | No bend | $3\,937\,241$ | $19\,759\,932\,457$ |
> | LSS | $1,3$ | $3\,875\,166$ | $19\,642\,931\,749$ |
> | SLS | $2,2$ | $3\,855\,445$ | $19\,640\,838\,888$ |
>
> Among words with two or three bends the maximum is $19\,526\,619\,168$. It lies below both one-bend values. The numbers were computed directly from the Laplacians.

> [!info] What the coefficient sum tells us at known length
> **Theorem 1.** Suppose two chains have the same number of cores $N$ and at least one of them has at most one bend. Then $P_{Su}(1)=P_{Sv}(1)$ implies $[u]=[v]$. The number of bends in the other chain is unrestricted.

> [!note]- Proof of Theorem 1 using two lemmas
> **Proof.** By Lemma 1 below, the values for zero, one, and two or more bends lie in three disjoint ranges. At zero bends there is just one word. For one bend, Lemma 2 gives a strict decrease in $P_{Su}(1)$ as the bend moves from an end towards the center, so the pairs $\{m,k\}$ coincide. Reversal exchanges the arms and reflection changes the direction of the turn. $\square$

This proves a special case of both [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains#Two conjectures on full distinguishability|conjectures on full distinguishability]]. The vertex toponome of a connected graph has degree $n-1$, so it determines both the number of cores and the coefficient sum. The characteristic polynomial $\chi_G(\xi)$ gives the same sum $P_G(1)=\chi_G(-1)$ since $n$ is even. When only the sum is given, we assume $N$ is known.

## The cost of changing one letter

Here changing one letter keeps both surrounding words fixed. In the [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#Straightening a bend and reflecting the suffix|two-edge switch]], straightening a bend also reflects the word to its right. With just one bend, that word consists entirely of S steps, so both operations yield the same straight chain.

We use the matrices $\mathbf N_\alpha$ and formulas (4)-(10) from [[en/Graph Transformations and Gluing/Spectra of Isomers/Rooted Forests and Decoding the Boundary State|the rooted forest transfer]]. The initial state represents one hexagon and the row $\mathbf r$ accounts for the final core. For $u=\alpha_1\ldots\alpha_s$ we have

$$
\begin{gathered}
\mathbf z_0=(320,144,144,56,55)^{\mathsf T}\\
\mathbf r=(55,34,34,-2,21)\\
\mathbf M(u)=\mathbf N_{\alpha_s}\cdots\mathbf N_{\alpha_1},\qquad
\mathbf M(\varnothing)=\mathbf I_5\\
\mathbf z(u)=\mathbf M(u)\mathbf z_0,\qquad P_{Su}(1)=\mathbf r\mathbf z(u)
\end{gathered}
$$

To compare two exits of a single core, read the chain from both ends up to that core. For the word $\ell\alpha r$ take the columns $\mathbf x=\mathbf z(\ell)$, $\mathbf y=\mathbf z(r^{\leftarrow})$. Read the right fragment in reverse order. Let $\mathbf J$ exchange the second and third coordinates. Set

$$
\mathbf K=
\begin{pmatrix}
0&0&0&0&1\\
0&0&1&0&-2\\
0&1&0&0&-2\\
0&0&0&-2&2\\
1&-2&-2&2&3
\end{pmatrix}
$$

$$
\mathbf p=(1,-1,0,0,-1),\qquad
\mathbf q=(1,-3,2,0,-1)
$$

> [!info] Two fragments with arbitrary turns
> **Proposition.** For any letter $\alpha$ we have
>
> $$
> P_{S\ell\alpha r}(1)=\mathbf x^{\mathsf T}\mathbf K\mathbf N_\alpha\mathbf y
> $$
>
> Replacing S by L incurs the absolute loss
>
> $$
> \begin{aligned}
> &P_{S\ell S r}(1)-P_{S\ell L r}(1)\\
> &\quad=\tfrac12\big[(\mathbf p\mathbf x)(\mathbf q\mathbf y)
> +(\mathbf q\mathbf x)(\mathbf p\mathbf y)\big]
> \end{aligned}
> \tag{1}
> $$
>
> For R substitute $\mathbf J\mathbf x,\mathbf J\mathbf y$ on the right.

> [!note]- Proof of formula (1)
> **Proof.** The calculation has two steps.
>
> 1. Move the factors for the right arm across the pairing. Direct multiplication gives
>
>    $$
>    \begin{gathered}
>    \mathbf K^{\mathsf T}=\mathbf K,\quad
>    \mathbf z_0^{\mathsf T}\mathbf K=\mathbf r\\
>    \mathbf N_\alpha^{\mathsf T}\mathbf K=\mathbf K\mathbf N_\alpha\\
>    \mathbf J\mathbf K\mathbf J=\mathbf K
>    \end{gathered}
>    $$
>
>    Thus $\mathbf r\mathbf M(r)=\mathbf y^{\mathsf T}\mathbf K$. Since $\mathbf K\mathbf N_\alpha$ is symmetric, we may exchange the columns in the resulting scalar $\mathbf y^{\mathsf T}\mathbf K\mathbf N_\alpha\mathbf x$.
>
> 2. For the difference it suffices to check
>
>    $$
>    2\mathbf K(\mathbf N_S-\mathbf N_L)
>    =\mathbf p^{\mathsf T}\mathbf q+\mathbf q^{\mathsf T}\mathbf p
>    $$
>
>    Finally, $\mathbf N_R=\mathbf J\mathbf N_L\mathbf J$ and $\mathbf J\mathbf N_S=\mathbf N_S\mathbf J$, proving the formula for R. $\square$

> [!info] Ruling out a second bend
> **Lemma 1.** In any context, for $\alpha\in\{L,R\}$ the relative loss satisfies
>
> $$
> \begin{gathered}
> \delta_\alpha(\mathbf x,\mathbf y)=
> \frac{P_{S\ell S r}(1)-P_{S\ell\alpha r}(1)}{P_{S\ell S r}(1)}\\
> \frac1{210}<\delta_\alpha(\mathbf x,\mathbf y)<\frac1{120}
> \end{gathered}
> \tag{2}
> $$
>
> The straight chain has the largest coefficient sum of the vertex toponome at its length. Every chain with a single bend has a larger sum than any chain of the same length with at least two bends.

> [!note]- Proof of Lemma 1
> **Proof.** Independent positive rescalings of the columns preserve the ratio in (2).
>
> 1. Normalize each by its first coordinate. By the [[en/Graph Transformations and Gluing/Spectra of Isomers/Rooted Forests and Decoding the Boundary State#An invariant region and three sectors|invariant region lemma]] both columns lie in the box
>
>    $$
>    \begin{gathered}
>    I_1=[0.43,0.45],\quad I_2=[0.166,0.175]\\
>    \mathcal B=\{1\}\times I_1^2\times I_2\times[0.16,0.18]
>    \end{gathered}
>    $$
>
>    The box is invariant under $\mathbf J$. For either column we have
>
>    $$
>    \begin{gathered}
>    0.37\le\mathbf p\mathbf x\le0.41\\
>    0.33\le\mathbf q\mathbf x\le0.45
>    \end{gathered}
>    $$
>
> 2. The only negative entry of $\mathbf K\mathbf N_S$ is $-2$ at position $(4,4)$. Substituting interval endpoints according to the signs of the terms gives
>
>    $$
>    23<\mathbf x^{\mathsf T}\mathbf K\mathbf N_S\mathbf y<25
>    $$
>
> 3. By (1) the relative loss lies between $0.37\cdot0.33/25$ and $0.41\cdot0.45/23$, which proves (2). Introducing all $b=b(u)\ge1$ bends one at a time into the straight chain gives
>
>    $$
>    \left(\frac{119}{120}\right)^b
>    <\frac{P_{Su}(1)}{P_{A_N}(1)}<
>    \left(\frac{209}{210}\right)^b
>    $$
>
>    Since $(209/210)^2<119/120$, the upper bound for two bends already lies below the lower bound for one. $\square$

## Locating the single bend

A straight arm has equal second and third coordinates. Thus $\mathbf p$ and $\mathbf q$ give the same number on that arm. For an arm of $j$ cores write

$$
\begin{gathered}
U_j=\mathbf p\mathbf N_S^{j-1}\mathbf z_0\\
U_1=121,\quad U_2=10913,\quad U_3=966948
\end{gathered}
$$

> [!info] The coefficient sum decreases as the bend approaches the middle
> **Lemma 2.** For $m+k=N-1$ we have
>
> $$
> P_{A_N}(1)-P_{G_{m,k}}(1)=U_mU_k
> \tag{3}
> $$
>
> If $k\ge m+2$, then $U_{m+1}U_{k-1}>U_mU_k$.

> [!note]- Proof of Lemma 2
> **Proof.** Substituting straight arms into (1) gives (3). By the bound for $\mathbf p$ in the proof of Lemma 1, all $U_j$ for $j\ge1$ are positive. We prove strict log-concavity of this sequence.
>
> 1. Drop the third coordinate, a copy of the second. On the four remaining coordinates the straight step and the required vectors are
>
>    $$
>    \mathbf T=\begin{pmatrix}
>    55&68&-2&21\\
>    24&31&0&10\\
>    9&12&1&4\\
>    9&12&0&4
>    \end{pmatrix}
>    $$
>
>    $$
>    \begin{gathered}
>    \mathbf w=(3,2,1,1)^{\mathsf T}\\
>    \mathbf h=(1,-1,0,-1)
>    \end{gathered}
>    $$
>
> 2. Since $\mathbf T\mathbf w=(320,144,56,55)^{\mathsf T}$, we have $U_j=\mathbf h\mathbf T^j\mathbf w$, extending the sequence by $U_0=0$. We can write the difference as the negative of a determinant.
>
>    $$
>    \begin{aligned}
>    d_j&=U_j^2-U_{j-1}U_{j+1}\\
>    &=-\det\left(
>    \begin{pmatrix}\mathbf h\\ \mathbf h\mathbf T\end{pmatrix}
>    \mathbf T^{j-1}
>    \begin{pmatrix}\mathbf w&\mathbf T\mathbf w\end{pmatrix}
>    \right)
>    \end{aligned}
>    $$
>
> 3. Let $\mathbf W$ be the matrix of second-order minors of $\mathbf T$, with both rows and columns indexed by $12,13,14,23,24,34$ in that order. By Cauchy-Binet, $d_j$ is a fixed linear combination of entries of $\mathbf W^{j-1}$. Direct multiplication gives
>
>    $$
>    \begin{gathered}
>    \mathbf A=\mathbf W^2-47\mathbf W+\mathbf I_6\\
>    \mathbf B=\mathbf W^2-167\mathbf W+\mathbf I_6\\
>    (\mathbf W-\mathbf I_6)\mathbf A\mathbf B=\mathbf 0
>    \end{gathered}
>    $$
>
> 4. Multiplication by $\mathbf W$ shifts the index. Applying the three factors successively gives
>
>    $$
>    \begin{aligned}
>    y_j&=d_{j+1}-d_j\\
>    z_j&=y_{j+2}-47y_{j+1}+y_j\\
>    z_{j+2}&=167z_{j+1}-z_j
>    \end{aligned}
>    $$
>
>    Compute the initial values from $\mathbf h\mathbf T^j\mathbf w$.
>
>    $$
>    \begin{aligned}
>    d_1&=14\,641\\
>    y_1&=2\,078\,220\\
>    y_2&=330\,769\,020\\
>    z_1&=38\,927\,506\,500\\
>    z_2&=6\,500\,660\,478\,300
>    \end{aligned}
>    $$
>
> 5. Since $z_2>z_1>0$, the last recurrence makes $z_j$ positive and strictly increasing. Now $y_{j+2}=47y_{j+1}-y_j+z_j$ and $y_2>y_1>0$ give the same conclusion for $y_j$. Hence $d_j\ge d_1>0$ and the ratios $U_{j+1}/U_j$ strictly decrease. For $m<k-1$ we obtain
>
>    $$
>    \frac{U_{m+1}U_{k-1}}{U_mU_k}
>    =\frac{U_{m+1}/U_m}{U_k/U_{k-1}}>1
>    $$
>
>    Moving one core from the longer arm to the shorter one under this condition therefore increases the loss. $\square$

> [!example] Reading a number from the table
> For $N=5$ and $P_{Su}(1)=19\,640\,838\,888$ we get $P_{A_N}(1)-P_{Su}(1)=119\,093\,569=10913^2$. The arms are equal, so the bend is at the third core. A bend at the second core would give a loss of $121\cdot966948=117\,000\,708$. Lemma 1 excludes any additional bends.

In general, first compare the count with $P_{A_N}(1)$, then look for the difference among the products $U_mU_{N-1-m}$ for $1\le m\le\lfloor(N-1)/2\rfloor$. If the count belongs to a chain of the given length and neither test finds a match, there are at least two bends.

## Locating a bend from the coefficient for two components

The arm factorization has another form. It shows how the bend position affects forests with two components. Let $a_j$ count spanning trees of a straight arm including its terminal seam. By the [[en/Graph Transformations and Gluing/Chains of cores/Spanning-Tree Polynomials of Chains - Determinant and Recurrence|recurrence for chains of cycles]],

$$
a_0=1,\qquad a_1=6,\qquad a_{j+1}=6a_j-a_{j-1}
$$

> [!info] Locating a bend using two-component forests
> **Theorem 2.** Let $B_j=4ja_j+a_{j-1}$ for $j\ge1$. Then
>
> $$
> q_2(A_N)-q_2(G_{m,k})=B_mB_k
> \tag{4}
> $$
>
> Among one-bend chains at a given $N$, the coefficient $q_2$ strictly decreases as the bend approaches the center and uniquely determines $\{m,k\}$.

> [!note]- Proof of Theorem 2
> **Proof.** Assign both seam edges and the terms $z$ at their endpoints to the turning core. In $z\mathbf I_n+\mathbf L_G$ take the Schur complement over the $4j$ internal vertices of each arm of length $j$. Denote the determinant of the eliminated block by $D_j(z)$. At $z=0$ this block is positive definite because each interior component meets the fixed boundary by a path. Thus the expansion near zero is valid.
>
> 1. **The central cycle.** Reflection of a straight arm interchanges the seam endpoints. Hence the contribution has the form
>
>    $$
>    \mathbf H(h,g)=
>    \begin{pmatrix}h+g&h-g\\h-g&h+g\end{pmatrix}
>    $$
>
>    Add $\mathbf H(h,g)$ to the pair $(0,1)$ in $z\mathbf I_6+\mathbf L_{C_6}$ and then $\mathbf H(u,v)$ to the pair $(3,4)$ or $(2,3)$. Denote the results by $\mathbf M_S,\mathbf M_L$. Here $u,v$ are scalars. Set $\Phi_z(h,g)=(z+4)h+zg+4hg$. We claim that
>
>    $$
>    \begin{aligned}
>    &\det\mathbf M_S-\det\mathbf M_L\\
>    &\qquad=\Phi_z(h,g)\Phi_z(u,v)
>    \end{aligned}
>    \tag{5}
>    $$
>
>    Let $t=z+2$ and $D=(t-1+2h)(t+1+2g)$. Eliminating the first pair before making the second addition leaves, in order $2,3,4,5$,
>
>    $$
>    \begin{gathered}
>    \begin{pmatrix}
>    x&-1&0&-y\\
>    -1&t&-1&0\\
>    0&-1&t&-1\\
>    -y&0&-1&x
>    \end{pmatrix}\\
>    x=t-\frac{t+h+g}{D},\qquad y=\frac{1-h+g}{D}
>    \end{gathered}
>    $$
>
>    Apply the second addition to the middle pair or the first pair. Expanding the two changed rows gives coefficients $(t+2)W,(t-2)W,4W$ of $u,v,uv$ in the difference, where $W=x^2-tx-y^2+1$. The constant terms cancel. Each parameter enters through a rank-one update, so no higher powers of either occur. Restoring the factor $D$ gives
>
>    $$
>    DW=D-t(t+h+g)+1=\Phi_z(h,g)
>    $$
>
>    This proves (5) as a polynomial identity. Reflection gives the other bend direction.
>
> 2. **Contribution of one arm.** At seam values $(1,1)$ the minimum of the quadratic form on the arm is $4h(z)$. At $z=0$ the extension is constant, giving $h(0)=0$. When we differentiate, stationarity cancels the term from the derivative of the minimizer. The sum of squares on the $4j$ internal vertices remains, so $4h'(0)=4j$. The second response parameter $g(0)=c_j$ is the effective conductance of the arm without the seam edge.
>
>    Eliminate the interior vertices in the Laplacian cofactor rooted at one seam endpoint. With and without the seam edge, respectively, we get
>
>    $$
>    \begin{aligned}
>    D_j(0)(1+c_j)&=a_j\\
>    D_j(0)c_j&=a_{j-1}
>    \end{aligned}
>    $$
>
>    In the second case the end core leaves two pendant paths whose edges are forced in every spanning tree. For $j=1$ just one path remains. Both factors in (5) vanish at $z=0$. Restoring the corresponding factor $D_j(z)$ gives the linear coefficient
>
>    $$
>    D_j(0)\big[4j(1+c_j)+c_j\big]=4ja_j+a_{j-1}
>    $$
>
>    Multiplying the linear coefficients for $j=m,k$ gives (4).
>
> 3. **Strict decrease.** Set $r=3+\sqrt8$, $q=r^{-2}$. Solving the recurrence for $a_j$ yields
>
>    $$
>    \begin{aligned}
>    &(r-r^{-1})B_j/r^j\\
>    &\quad=4jr+1-(1+4j/r)q^j
>    \end{aligned}
>    $$
>
>    The centered second difference of the subtracted sequence at $j\ge2$ is
>
>    $$
>    \begin{gathered}
>    q^{j-1}(1-q)c>0\\
>    c=(1+4(j-1)/r)(1-q)-8q/r
>    \end{gathered}
>    $$
>
>    It suffices that $r>5$ and $q<1/25$. Hence the positive sequence $B_j/r^j$ is strictly concave and, by the arithmetic-geometric mean inequality, strictly log-concave. Multiplication by $r^j$ preserves the latter property. As in Lemma 2, $B_{m+1}B_{k-1}>B_mB_k$ for $k\ge m+2$. By (4) the coefficient decreases. $\square$

Given $N$, the [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#How the number of bends appears in the coefficients|coefficient difference]] $p_4(A_N)-p_4(G)=b(u)$ gives the bend count directly. The same test follows from the [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains#Bends and adjacent turns in the same direction|fourth moment]] in (7).

$$
\operatorname{tr}(\mathbf L_G^4)=648N-228+4b(u)
$$

Thus at known $N$ the two coefficients play different roles. The coefficient $p_4$ gives the bend count $b(u)$. If there is a single bend, $p_{n-2}=q_2$ locates it up to reversal. By Theorem 1 the sum $P_G(1)$ alone suffices for both tasks in this case.

## Two continuants for a straight arm

In the [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#Straightening a bend and reflecting the suffix|two-edge switch factorization (26)]], let $R_m(z)$ be the factor on the side of a straight arm of length $m$. For a single bend, reflecting the straight suffix preserves all its letters. A single polynomial thus gives the arm’s contributions to the two-component count and the total rooted forest count.

> [!info] Two values of the same factor
> **Corollary.** For $m\ge1$ we have
>
> $$
> R_m(0)=B_m,\qquad R_m(1)=U_m
> $$

> [!note]- Proof using equal arms
> **Proof.** Take two straight arms of the same length. Reflection interchanges them, so the difference between the straight and bent chains is $z^2R_m(z)^2$. The coefficient of $z^2$ is $B_m^2$ by (4), and the value at $z=1$ is $U_m^2$ by (3). The coefficients of $R_m$ are strictly positive and $B_m,U_m>0$, so both square roots are uniquely determined. $\square$

We can compute $R_m(1)$ from one straight arm. Adding and subtracting the values on its two sides gives two scalar recurrences. This explains the numbers $121$ and $10913$ in the five-core example. The derivation via [[en/Graph Transformations and Gluing/Chains of cores/Spanning-Tree Polynomials of Chains - Determinant and Recurrence#The continuant and matchings of a path|continuants]] and the second proof of log-concavity are based on PMG work with Dot.

On each side of an arm of $m\ge1$ cores, number the $2m$ new vertices starting at the seam. Rungs join the sides at even positions. The interior block of $\mathbf I+\mathbf L$ splits into symmetric and antisymmetric parts. Both tridiagonal matrices have off-diagonal entries $-1$ next to the main diagonal.

| Part | Diagonal before the last pair | Last pair | Determinant | First row and column deleted |
| --- | --- | --- | --- | --- |
| Symmetric | $(3,3)$ repeated $m-1$ times | $(3,2)$ | $D_m^+$ | $E_m^+$ |
| Antisymmetric | $(3,5)$ repeated $m-1$ times | $(3,4)$ | $D_m^-$ | $E_m^-$ |

The values across a rung agree in the symmetric part and have opposite signs in the antisymmetric part. Each rung therefore adds $0$ or $2$ to the respective diagonal. The terminal vertices have one fewer neighbor along their side.

> [!info] An arm’s contribution to the difference of coefficient sums
> **Proposition.** Suppress the subscript $m$ on the four determinants in the table and write $A_m^{\ast}$ for twice the contribution of the arm. The star distinguishes the number from the straight chain $A_m$. Then
>
> $$
> \begin{aligned}
> A_m^{\ast}&=2U_m\\
> &=(8D^+-7E^+)D^-\\
> &\quad+ (2E^+-3D^+)E^-
> \end{aligned}
> \tag{6}
> $$
>
> In particular, $P_{A_N}(1)-P_{G_{m,k}}(1)=A_m^{\ast}A_k^{\ast}/4$. Each of $D_m^+,E_m^+$ satisfies the first recurrence below, and each of $D_m^-,E_m^-$ satisfies the second.
>
> $$
> \begin{aligned}
> x_{m+2}&=7x_{m+1}-x_m\\
> y_{m+2}&=13y_{m+1}-y_m
> \end{aligned}
> \tag{7}
> $$

> [!note]- Derivation of (6) and (7)
> **Proof.** Keep the seam edge in the central core as in the proof of Theorem 2.
>
> 1. In the orthonormal directions $(1,\pm1)/\sqrt2$, the first diagonal entry of the inverse interior block is $E^\pm/D^\pm$ by the cofactor formula. Including the incident longitudinal edge gives the seam contribution $1-E^\pm/D^\pm$ in each direction. Thus in the notation of (5), at $z=1$,
>
>    $$
>    \begin{gathered}
>    D_m(1)=D^+D^-\\
>    2h=1-E^+/D^+\\
>    2g=1-E^-/D^-
>    \end{gathered}
>    $$
>
>    Substitution in $2D_m(1)\Phi_1(h,g)$ gives the right-hand side of (6). For a nonzero boundary value the minimum energy is positive. The sum of squares on the interior vertices can vanish only if their values are all zero, in which case the incident longitudinal edge contributes positive energy. Hence $h,g>0$. By (5) the loss for two equal arms is the square of $D_m(1)\Phi_1(h,g)$. By (3) the same square equals $U_m^2$. Both factors are positive, so $A_m^{\ast}=2U_m$.
>
> 2. Expand the tridiagonal determinant along the first row. Prepending a diagonal entry $d$ acts on the pair consisting of the determinant and the minor obtained by deleting the first row and column via
>
>    $$
>    \mathbf C(d)=\begin{pmatrix}d&-1\\1&0\end{pmatrix}
>    $$
>
>    Prepend the pair $(3,d)$ with $d=3$ or $5$. The matrix $\mathbf C(3)\mathbf C(d)$ has determinant $1$ and trace $3d-2$. Cayley-Hamilton gives (7). The initial pairs at $m=1$ are $(5,2)$ and $(11,4)$. Continuing backwards gives $(1,1)$ for both signs at $m=0$. These are formal initial values of the recurrences. $\square$

> [!example] The first two arms
> At $m=1$ we get $A_1^{\ast}=(40-14)11+(4-15)4=242$. At $m=2$ the pairs are $(34,13)$ and $(142,51)$, giving $A_2^{\ast}=21826$. Dividing by two returns $U_1=121$ and $U_2=10913$.

Products of solutions of the first and second recurrences in (7) satisfy a common linear recurrence with four characteristic roots $\alpha^{\pm1}\beta^{\pm1}$ with independent signs, where $\alpha=(7+3\sqrt5)/2$ and $\beta=(13+\sqrt{165})/2$. Multiplying the four linear factors gives the characteristic polynomial of $\mathbf T$ in Lemma 2.

$$
\lambda^4-91\lambda^3+216\lambda^2-91\lambda+1
$$

This explains why $U_m$ satisfies the same [[en/Graph Transformations and Gluing/Spectra of Isomers/Weaving SLR Chains and Constant Turns#Numerical specialization and minimality|recurrence (15) as the counts for straight chains]]. The two sequences have different initial values. We now use the same two recurrences for another proof that the ratios in Lemma 2 strictly decrease.

> [!note]- A second proof of strict log-concavity
> **Proof.** Divide the arm contribution by a geometric progression and estimate the second difference.
>
> 1. For either recurrence in (7) with larger root $\gamma$ and initial values $(1,d)$, the solution is
>
>    $$
>    x_m=\frac{(d-\gamma^{-1})\gamma^m+(\gamma-d)\gamma^{-m}}
>    {\gamma-\gamma^{-1}}
>    $$
>
>    Put $s=\alpha^{-2}$ and $t=\beta^{-2}$. In (6) use $\gamma=\alpha$ with $d=5,2$ and $\gamma=\beta$ with $d=11,4$. This gives
>
>    $$
>    \begin{aligned}
>    V_m&=\frac{A_m^{\ast}}{(\alpha\beta)^m}\\
>       &=C_{00}+C_{01}t^m+C_{10}s^m+C_{11}(st)^m
>    \end{aligned}
>    $$
>
>    Collecting the four coefficients gives
>
>    $$
>    \begin{gathered}
>    a=\frac{8\sqrt{33}}{33},\quad b=\frac{\sqrt5}{2},\quad c=\frac{7\sqrt{165}}{330}\\
>    \begin{pmatrix} C_{00}&C_{01}\\ C_{10}&C_{11}\end{pmatrix}
>    =\begin{pmatrix} a+b+c&-a+b-c\\ -a-b+c&a-b-c\end{pmatrix}
>    \end{gathered}
>    $$
>
> 2. Comparing squares gives $3/2>a>b>1>c>0$. Hence $C_{01}<0$, $C_{10}<-1$ and $C_{11}<1/2$. Since $0<t<s<1/25$, for $m\ge1$ we have
>
>    $$
>    \begin{aligned}
>    &V_{m+1}-2V_m+V_{m-1}\\
>    &\quad=C_{01}(1-t)^2t^{m-1}+C_{10}(1-s)^2s^{m-1}\\
>    &\qquad+C_{11}(1-st)^2(st)^{m-1}\\
>    &\quad<\bigl(-(24/25)^2+1/2\bigr)s^{m-1}<0
>    \end{aligned}
>    $$
>
>    We have $V_0=0$ and $V_m>0$ for $m\ge1$. The arithmetic mean of the neighbors is at least their geometric mean, so $V_m^2>V_{m-1}V_{m+1}$. Multiplication by $(\alpha\beta)^m/2$ preserves this inequality for $U_m$. Thus the ratios $U_{m+1}/U_m$ strictly decrease and the product in (3) grows as the arm lengths approach each other. $\square$

## How many bends the coefficient sum distinguishes

> [!info] Ordering by bend count
> **Theorem 3.** For chains of the same length,
>
> $$
> b(u)<b(v),\ b(u)\le9
> \implies P_{Su}(1)>P_{Sv}(1)
> $$
>
> Thus $N$ and $P_G(1)$ uniquely determine $\min\{b(u),10\}$. The result $10$ means “at least ten.”

> [!note]- Proof of Theorem 3
> **Proof.** Introduce the bends from left to right into the straight chain. Before each replacement the right arm is still straight. Use this to sharpen (2).
>
> 1. Let $V$ consist of the 16 vertices of the box $\mathcal B$ in the proof of Lemma 1. For $i,j\in\{S,L,R\}$ form the lists
>
>    $$
>    \begin{gathered}
>    V_{ij}=\{\mathbf N_i\mathbf N_j\mathbf t:\mathbf t\in V\}\\
>    X=\{\mathbf z_0\}\cup\{\mathbf N_i\mathbf z_0\}
>    \cup\bigcup_{i,j} V_{ij}\\
>    Y=\{\mathbf z_0,\mathbf N_S\mathbf z_0\}\cup V_{SS}
>    \end{gathered}
>    $$
>
>    The first list has 148 columns, the second 18. Zero and one step are covered explicitly. For a longer word, normalize the state before its last two steps. It lies in $\mathcal B$ and is therefore a convex combination of vertices. Applying the two steps gives a convex combination of columns of $X$ up to a positive factor. For straight words $Y$ suffices. For nonempty straight words $Y_+=Y\setminus\{\mathbf z_0\}$ suffices.
>
> 2. For each row and each $\alpha\in\{L,R\}$ examine the indicated pairs. The last two columns give strict lower and upper bounds on $10^5\delta_\alpha$.
>
>    | $\mathbf x$ | $\mathbf y$ | Lower | Upper |
>    | --- | --- | ---: | ---: |
>    | $X$ | $\{\mathbf z_0\}$ | 580 | 660 |
>    | $X$ | $Y_+$ | 590 | 660 |
>    | $Y$ | $Y$ | 580 | 605 |
>
>    To reproduce the check, multiply each vertex of $V$ by a thousand. Its coordinates are $1000$, $430$ or $450$, $430$ or $450$, $166$ or $175$, $160$ or $180$. For each pair compute the integers
>
>    $$
>    \begin{aligned}
>    D&=\mathbf x^{\mathsf T}\mathbf K\mathbf N_S\mathbf y\\
>    C&=\mathbf x^{\mathsf T}\mathbf K(\mathbf N_S-\mathbf N_\alpha)\mathbf y
>    \end{aligned}
>    $$
>
>    For bounds $a,c$ check $D>0$ and $aD<10^5C<cD$. This is the finite test implemented in the `bend_count_certificate` function of the [verification program](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_bends.py). After clearing the denominator, each inequality is bilinear in the two columns. It therefore holds for the indicated convex combinations and positive rescalings at any word length.
>
> 3. At the first replacement both arms are straight, so the loss is less than $0.00605$. For later replacements $0.00660$ suffices. The lower bound is $0.00590$ except possibly at the final position, where $0.00580$ suffices. That exception occurs at most once. Multiplying the retained fractions for $b=b(u)\ge1$ yields
>
>    $$
>    \begin{gathered}
>    \ell_b<P_{Su}(1)/P_{A_N}(1)<h_b\\
>    \ell_b=0.99395\cdot0.99340^{b-1}\\
>    h_b=0.99420\cdot0.99410^{b-1}
>    \end{gathered}
>    $$
>
>    The ratio $\ell_b/h_{b+1}$ decreases with $b$. At $b=9$ it still exceeds one because
>
>    $$
>    99395\cdot99340^8\cdot10^5>99420\cdot99410^9
>    $$
>
>    Thus $\ell_b>h_{b+1}$ for $1\le b\le9$. All subsequent upper bounds are even smaller. Lemma 1 handles $b=0$. $\square$

> [!example] Where the ordering can first fail
> For $N=13$, interior words of length 11 give the following exact values.
>
> | $u$ | $b(u)$ | $P_{Su}(1)$ |
> | --- | ---: | ---: |
> | $L^{11}$ | 11 | $69\,655\,135\,952\,371\,258\,320\,283\,616$ |
> | $SL^{10}$ | 10 | $70\,109\,167\,076\,258\,002\,463\,814\,957$ |
> | $(LR)^5L$ | 11 | $70\,116\,516\,006\,169\,047\,542\,310\,776$ |
>
> The value for ten bends falls between two values for eleven. Hence nine cannot be replaced by ten in Theorem 3. The three numbers are distinct. The question of equal values remains open.

## Derivation and verification

The factorization (4) and the idea of comparing the straight-arm contributions at $P_G(1)$ arose in PMG work with Dot. Here (4) is derived by Schur complementation, and (1)-(3) follow from the five-coordinate transfer. Bounds for arbitrary surrounding words allow comparison of chains with different bend counts. No claim of scientific priority is made.

The [exact verification](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_bends.py) reproduces the polynomial identity (5), the transfer matrices, the inequalities at the vertices and the calculation with minors. Separately, it constructs graphs for all interior words at $2\le N\le7$, for straight chains and all one-bend words at $8\le N\le14$, and for the three words in the last table. This covers 500 words before identifying symmetries. The enumeration provides an independent check of the examples.

The [two-continuant check](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_straightening.py) compares (6) and (7) with the straight-step matrix, checks the straight-arm factor at zero and one, evaluates the four coefficients $C_{ij}$ in exact radicals, and compares the losses with direct determinants $\det(\mathbf I_n+\mathbf L_G)$. For $3\le N\le14$ this covers $42$ single-bend positions up to reversal.

For two or more bends it remains to determine when one value recovers their positions and relative directions. Even the exact bend count alone does not provide that information.
