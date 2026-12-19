---
title: "Recovering Two Bends from the Vertex Toponome"
date: 2026-12-19
updated: 2026-12-20
revision: 2
translated_revision: 2
status: draft
text_prepared_by: ChatGPT
lang: en
translation_key: recovering-two-bends-from-the-vertex-toponome
order: 12
description: "How the first unequal coefficient reveals the separation of two bends and why the vertex toponome determines both their positions and relative directions."
---

Two chains have bends in the same positions. In one chain both turns are left turns. In the other a right turn follows a left turn. If one straight hexagon separates the turns, the first nine coefficients of the vertex toponome agree. Why does the tenth distinguish the chains? Can we also locate the turns from the toponome?

[[ru/Преобразования и сочленения графов/Спектры изомеров/Восстановление двух изгибов по вершинному топоному|Русская версия]] · [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions|Spectra of Isomers]] · [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions#Part III. Spectral distinguishability of chains|Part III. Spectral distinguishability of chains]]

## What the vertex toponome recovers

Consider an open chain of $N$ hexagons with unit conductances. Neighbors share exactly one edge and its endpoints. Count this edge once. The seams of an internal hexagon are vertex-disjoint, and nonadjacent hexagons have no common vertices. There are no other contacts.

> [!info] Two bends at any chain length
> **Theorem.** Suppose at least one of two such chains has exactly two bends. If their vertex toponomes $P_G(t)$ agree, their SLR codes agree up to reversal and reflection.

Write $A_N$ for the straight chain. The [[en/Graph Transformations and Gluing/Spectra of Isomers/Toponomes of Hexagonal Chains and Their Recurrences#Recognizing the toponome of a chain|degree of the toponome]] and the [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#How the number of bends appears in the coefficients|fourth coefficient]] give

$$
P_G(t)=\det(\mathbf I_n+t\mathbf L_G)=\sum_d p_dt^d,\qquad
\deg P_G=4N+1
$$

$$
n=4N+2,\qquad b=p_4(A_N)-p_4(G)
$$

Here $b$ counts bends. The second chain therefore has the same length and also has two bends. It remains to distinguish the possible positions and directions of the turns.

## Arms and gap

In the [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains#Which words specify the same graph|full code]] $Su$ the initial S is a marker. From now on we compare **internal words** $u$. Reversal reverses the order of the letters. Reflection interchanges L and R throughout. The letters L and R represent turns, and S continues straight ahead.

> [!info] Three distances and an indicator
> **Definition.** Measure distances in edges along the path of cores. The arm from the left end to the first bend has length $a$, the gap between bends has length $j$, and the arm from the second bend to the right end has length $c$. All three numbers are positive.
>
> $$
> s=N-1=a+j+c,\qquad
> u=S^{a-1}L S^{j-1}\beta S^{c-1}
> $$
>
> By reflection take the first turn to be left. The indicator $f=[\beta=L]$ equals one for turns in the same direction and zero for opposite turns. Brackets $[\,]$ denote the indicator of a condition.

We can interchange the arms. The data to be recovered are the unordered pair $\{a,c\}$ with multiplicities, the gap length $j$ and the indicator $f$.

![Two seven-hexagon chains with equal arms and opposite choices of the second turn](images/Two%20Bends%20and%20Their%20Separation.svg)

**Seven hexagons.** The numbers mark the end cores. The path of cores appears below each chain. Blue edges form the arms and ochre edges form the gap. In both cases $a=j=c=2$. There is $g=j-1=1$ straight hexagon between the bends.

> [!info] The grade at which the second turn becomes visible
> **Corollary.** For fixed bend positions with $g$ straight hexagons between them, the first coefficient distinguishing the two choices of direction has index
>
> $$
> \boxed{d=4j+2=4g+6}
> $$
>
> The chain with turns in the same direction has a value of $p_d$ smaller by one. We prove this below using the interaction formula.

| Straight hexagons between turns | 0 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|
| First distinguishing coefficient | $p_6$ | $p_{10}$ | $p_{14}$ | $p_{18}$ |

For $g=0$ this is a special case of the [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains#Bends and adjacent turns in the same direction|formula for adjacent turns]]. Each extra straight hexagon adds four vertices and shifts the first difference by four grades.

## The two-bend formula

To compare the chains, write the same coefficients in descending powers. Then

$$
\chi_G(\xi)=\xi^nP_G(-1/\xi),\qquad
[\xi^{n-d}]\chi_G=(-1)^dp_d
$$

Take $\mathbf M=\mathbf U_S$ in the [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains#Letter codes and spectral matrices|SLR letter matrices]]. For input $(a_0,b_0)$ the new hexagon starts with $(v_0,v_1)=(b_0,a_0)$. The letters L, S and R select the outputs $(v_2,v_3),(v_3,v_4),(v_4,v_5)$ respectively. Let $s_1$ denote the [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Transfer to a New Boundary#One graph, two passports, different continuations|spectral passport of one hexagon]], $\mathbf r$ the first row of $\mathbf M$, and $\mathbf J$ the interchange of the second and third coordinates.

We need two families of polynomials for straight segments. The first describes the approach to a bend from an end of the chain. The second enters the interaction between bends. Set

$$
\begin{aligned}
\mathbf u&=(0,\xi-2,0,-1,1)^{\mathsf T}\\
\mathbf h&=(1,1-\xi,-1,0,\xi)\\
\mathbf e&=(0,1,-1,0,0)^{\mathsf T}
\end{aligned}
$$

$$
\begin{aligned}
B_i&=-\mathbf h\mathbf M^{i-1}s_1,\qquad
C_i=\mathbf h\mathbf M^{i-1}\mathbf J\mathbf u\\
D&=(\xi-2)^2,\qquad R_i^f=C_i-fD,\qquad i\ge1
\end{aligned}
\tag{1}
$$

The indices denote distances. In particular, $B_1=\xi(\xi^2-5\xi+5)^2$ and $C_1=2$. The symbols $B_i,C_i,D$ in (1) are local to this expansion and do not denote passport minors.

> [!info] Contributions of the two turns and their interaction
> **Lemma.** For the distances above,
>
> $$
> \chi_G-\chi_{A_N}=-B_aB_{s-a}-B_cB_{s-c}+B_aB_cR_j^f
> \tag{2}
> $$
>
> The first two terms give the changes due to each bend separately. Only the third depends on their relative direction. The formula follows by expanding [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#Several changed seams|two substitutions in the transfer product]].

> [!note]- Proof of the two-bend formula
> **Proof.** Regroup the [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#Two combinations instead of five in a local difference|factorization of the local difference]] in formulas (5) and (6).
>
> $$
> \begin{aligned}
> \mathbf M-\mathbf U_L&=\mathbf u\mathbf h+\mathbf e\mathbf e^{\mathsf T}\\
> \mathbf M-\mathbf U_R&=\mathbf J(\mathbf M-\mathbf U_L)\mathbf J
> \end{aligned}
> $$
>
> The matrices give $\mathbf M\mathbf J=\mathbf J\mathbf M$, $\mathbf Js_1=s_1$, $\mathbf r\mathbf J=\mathbf r$, $\mathbf M\mathbf e=\mathbf e$ and $\mathbf e^{\mathsf T}\mathbf M=\mathbf e^{\mathsf T}$. Since $\mathbf J\mathbf e=-\mathbf e$, the term $\mathbf e\mathbf e^{\mathsf T}$ vanishes upon contact with either outer straight segment.
>
> We also have $B_i=-\mathbf r\mathbf M^{i-1}\mathbf u$. It suffices to substitute $i=1,2,3,4$ into the two expressions. Indeed, both sequences use only the four-dimensional symmetric subspace $\mathbf Jv=v$ and satisfy the same recurrence by the Cayley–Hamilton theorem. For the first expression this follows from the symmetry of $s_1$ and for the second from that of $\mathbf r$. Multiplying the matrices in (1) verifies the initial equalities.
>
> From $\mathbf u-\mathbf J\mathbf u=(\xi-2)\mathbf e$ and $\mathbf h\mathbf e=2-\xi$ we obtain $\mathbf h\mathbf M^{i-1}\mathbf u=C_i-D$. In the product
>
> $$
> \mathbf r\mathbf M^{c-1}\mathbf U_\beta
> \mathbf M^{j-1}\mathbf U_L\mathbf M^{a-1}s_1
> $$
>
> replace each $\mathbf U_\alpha$ by $\mathbf M-(\mathbf M-\mathbf U_\alpha)$. The term with no differences gives the straight chain. The terms with one difference give the two negative products in (2). With two differences the outer factors are $-B_c,-B_a$, with $C_j-D$ or $C_j$ between them. This proves (2). $\square$

> [!note]- Proof of the corollary on direction
> **Proof.** Subtracting the polynomial for opposite turns from that for turns in the same direction leaves $-DB_aB_c$ in (2). By the lemma below, $B_i$ has degree $4i+1$ and leading coefficient $1$. The degree of the difference is $4(a+c)+4=n-(4j+2)$. The index $4j+2$ is even, so the sign is preserved on passing to $P_G$. $\square$

## Where two words first differ

Compare two chains of the same length. For each chain record three numbers at each distance $i=1,2,\ldots$

$$
E_i=[a=i]+[c=i],\qquad H_i=[j=i],\qquad I_i=f[j=i]
$$

The first counts arms, the second marks the gap and the third marks a gap between turns in the same direction. If all three sequences agree, we have recovered the data. Otherwise take the first index $i$ at which they differ. Write $E,H,I$ for the respective differences, subtracting the second chain from the first.

> [!info] First distinguishing coefficient
> **Proposition.** Set $X=E-(i^2-2)H$. The table gives the first index $d$ and the difference $\Delta p_d=p_d(G_1)-p_d(G_2)$.
>
> | Condition | $d$ | $\Delta p_d$ |
> |---|---:|---:|
> | $I\ne0$ | $4i+2$ | $-I$ |
> | $I=0$, $X\ne0$ | $4i+4$ | $X$ |
> | $I=0$, $X=0$ | $4i+5$ | $2i^2H$ |
>
> In the last row $H\ne0$, since otherwise all three numbers would agree at the chosen $i$.

> [!example] When the first contributions cancel
> The internal words LSR and SLR have $(a,j,c)=(1,2,1)$ and $(2,1,1)$ respectively. Both have $f=0$. At $i=1$ we obtain $E=1$, $H=-1$, $I=X=0$. The coefficients agree through $p_8$. Direct calculation gives the value predicted by the table
>
> $$
> p_9(\mathrm{LSR})-p_9(\mathrm{SLR})
> =451\,230\,320-451\,230\,322=-2
> $$

## How distance enters the degree

To isolate the contribution of each distance, factor out the common growth of the polynomials along straight segments. Work with formal series in $z=1/\xi$. The notation $O(z^k)$ means that no powers below $k$ occur. Limits are coefficientwise. Each unit increase in distance gives the next correction a factor $q$ starting with $z^4$.

> [!info] Straight segments
> **Lemma.** Let $\lambda$ be the root of the characteristic polynomial of the straight step on the symmetric subspace whose leading term is $\xi^4$. Set $q=1/\lambda$. There are series common to all $i\ge1$, denoted by $\beta_*=1+O(z)$ and $\gamma_*=O(z^4)$, such that
>
> $$
> \begin{aligned}
> w_i&=\frac{B_i}{\xi^5\lambda^{i-1}\beta_*}=1-q^i\phi_i\\
> v_i^f&=q^i R_i^f=\gamma_*-q^i\psi_i^f\\
> \phi_i&=1+O(z^2)\\
> \psi_i^f&=fD+i^2-2+2i^2z+O(z^2)
> \end{aligned}
> \tag{3}
> $$
>
> In particular, $B_i$ has degree $4i+1$ and leading coefficient $1$.

> [!note]- Proof of the straight-segment lemma
> **Proof.** Restrict $\mathbf M$ to columns of the form $(A,B,B,D_0,E)^{\mathsf T}$. Expanding the determinant of order four gives the [[en/Graph Transformations and Gluing/Spectra of Isomers/Weaving SLR Chains and Constant Turns#Spectral recurrences for the constant families|straight-step polynomial]]
>
> $$
> \begin{aligned}
> d(y)&=y^4-a_0y^3+b_0y^2-a_0y+1\\
> a_0&=\xi^4-10\xi^3+32\xi^2-36\xi+12\\
> b_0&=2\xi^4-20\xi^3+68\xi^2-88\xi+38
> \end{aligned}
> $$
>
> At $z=0$ the polynomial $z^{16}d(y/z^4)$ equals $y^3(y-1)$. The root $1$ is simple, so we can determine the terms of $z^4\lambda$ successively. We find $\lambda=a_0-2-4z^2-24z^3+O(z^4)$. In particular, $q=z^4(1+10z+O(z^2))$.
>
> Set $U_i=(B_{i+1}-\lambda B_i)/\xi^5$ and $V_i=q(C_{i+1}-\lambda C_i)$. Since the operator acts as the identity on the line $\langle\mathbf e\rangle$, the sequences $B_i$ and $C_i$ satisfy recurrences with polynomials $d(y)$ and $(y-1)d(y)$ respectively. Subtracting the term with multiplier $\lambda$ removes the factor $y-\lambda$. Thus $U_i$ and $V_i$ have recurrence polynomials $R(y)$ and $(y-1)R(y)$, where
>
> $$
> \begin{aligned}
> R(y)&=d(y)/(y-\lambda)\\
> &=y^3-(a_0-\lambda)y^2+(a_0-q)q\,y-q\\
> &=y(y-1)^2+O(z^2)
> \end{aligned}
> $$
>
> Substitution of (1) gives the initial pairs of coefficients of $1,z$. No negative powers occur.
>
> | $i$ | $U_i$ | $V_i$ |
> |---:|:---:|:---:|
> | 1 | $1,-10$ | $-1,2$ |
> | 2 | $1,-10$ | $2,8$ |
> | 3 | $1,-10$ | $7,18$ |
> | 4 | not needed | $14,32$ |
>
> To reproduce the table it suffices to compute $z^4\lambda$ through degree $16$. Start from $Y=1$ and at step $k$ add to $Y$ the term $-z^k[z^k](z^{16}d(Y/z^4))$. The derivative with respect to $Y$ at the starting point is one.
>
> The recurrences for the first two coefficients have polynomials $y(y-1)^2$ and $y(y-1)^3$. A constant sequence satisfies the first, a quadratic sequence the second. Hence for all $i$ we have $U_i=1-10z+O(z^2)$ and $V_i=i^2-2+2i^2z+O(z^2)$.
>
> The increments of $B_i/(\xi^5\lambda^{i-1})$ and $q^i C_i$ are $q^iU_i$ and $q^iV_i$ respectively. Their orders increase, so the limits $\beta_*,\gamma_*$ exist. From $B_1,C_1$ we get $\beta_*=1-10z+O(z^2)$ and $\gamma_*=O(z^4)$. Factoring $q^i$ out of the sum of the remaining increments yields $\phi_i=U_i/\beta_*+O(z^4)$ and $\psi_i^f=fD+V_i+O(z^4)$. This proves (3). $\square$

> [!note]- Proof of the table and the reconstruction theorem
> **Proof.** Divide (2) by $\xi^{10}\lambda^{s-2}\beta_*^2$ to obtain
>
> $$
> \mathcal P=-w_aw_{s-a}-w_cw_{s-c}+w_aw_cv_j^f
> $$
>
> Below index $i$ the multiplicities of short arms and all gap data agree. The indices $s-a=c+j$ and $s-c=a+j$ exceed $i$. Otherwise one arm and the gap would be shorter than $i$ and would agree in the two chains. The total $s$ would then determine the other arm.
>
> For the first two products the difference after division by $q^i$ is $E+O(z^2)$ by (3). In the last product a change of arms contributes only $O(z^2)$ since $v_j^f=O(z^2)$. For $j>i$ even $q^{j-i}D=O(z^2)$. At $j=i$ the contribution from $\psi_i^f$ remains. Thus
>
> $$
> \frac{\Delta\mathcal P}{q^i}=-ID+X-2i^2Hz+O(z^2)
> $$
>
> If $I\ne0$ the first term is $-Iz^{-2}$. Otherwise it is $X$ or $-2i^2Hz$. Restore the factor $\xi^{10}\lambda^{s-2}\beta_*^2q^i$ with leading term $\xi^{n-4-4i}$ and account for $(-1)^d$ on passing to $p_d$. This gives all three rows of the table. The difference in each row is nonzero, so distinct word classes are always distinguishable. $\square$

## Recovering the code

After checking the length and bend count, enumerate $a+j+c=N-1$ with $1\le a\le c$, $j\ge1$ and $f\in\{0,1\}$. For each candidate compare (2) with the entire given polynomial difference. A match gives the unique class. If none matches, the polynomial lies outside this family. The number of candidates is quadratic in $N$.

The full toponome gives the same conclusion by the substitution $x_k=(k+1)t^k$. Whether the single sum $P_G(1)$ at known $N$ suffices for two bends remains open. With [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Three Bends from the Vertex Toponome|three bends]] we must also determine which gap lies next to each arm.

**Verification and provenance.** We derived the expansion and the rule for the first difference here from SLR transfer. We have not investigated priority. The [exact verification program](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_multiple_bends.py) checks the initial series terms, the recurrences and all coefficients against Laplacians assembled directly. For $4\le N\le12$ it checked 190 classes and 3031 pairs of the same length. The last row of the table was needed in 172 pairs. The proof applies beyond this range.
