---
title: "Recovering Three Bends from the Vertex Toponome"
date: 2026-12-19
updated: 2026-12-20
revision: 2
translated_revision: 2
status: draft
text_prepared_by: ChatGPT
lang: en
translation_key: recovering-three-bends-from-the-vertex-toponome
order: 13
description: "How to match the two gaps to the arms of a three-bend chain, recover its code and count the distinct vertex toponomes."
---

Can the vertex toponome tell us which of the two gaps between bends lies next to the shorter arm? The internal words RSLRS and RLSRS have the same three turn directions and the same set of segment lengths. The first difference appears only at $p_{13}$.

[[ru/Преобразования и сочленения графов/Спектры изомеров/Восстановление трёх изгибов по вершинному топоному|Русская версия]] · [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions|Spectra of Isomers]] · [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions#Part III. Spectral distinguishability of chains|Part III. Spectral distinguishability of chains]]

## What the third bend adds

Consider an open chain of $N$ hexagons with unit conductances. Neighbors share exactly one edge and its endpoints. Count this edge once. The seams of an internal hexagon are vertex-disjoint, and nonadjacent hexagons have no common vertices. There are no other contacts.

> [!info] Three bends at any chain length
> **Theorem.** Suppose at least one of two such chains has exactly three bends. If their vertex toponomes $P_G(t)$ agree, their SLR codes agree up to reversal and reflection.

The number of vertices is $n=4N+2$. The [[en/Graph Transformations and Gluing/Spectra of Isomers/Toponomes of Hexagonal Chains and Their Recurrences#Recognizing the toponome of a chain|degree of the vertex toponome]] $P_G(t)=\det(\mathbf I_n+t\mathbf L_G)=\sum_d p_dt^d$ gives the length $N=(\deg P_G-1)/4$. For the [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#How the number of bends appears in the coefficients|straight chain]] $A_N$ the coefficient $p_4$ is larger by exactly the number of bends. Thus the second chain has the same length and also has three bends.

![The same arm and gap lengths paired in two different ways on the path of cores](images/Three%20Bends%20and%20the%20Order%20of%20the%20Gaps.svg)

**Two chains of seven hexagons.** Blue marks the arms and ochre marks the two gaps. On the path of cores below each drawing, black circles indicate the bends. In the left panel the route from the first core to the middle bend takes one edge and then two more. In the right panel the route from the same end takes two edges. The middle bend lies on the fourth core in the first chain and on the third in the second.

> [!info] The two sides of the middle bend
> **Definition.** Omit the initial marker S from the [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains#Which words specify the same graph|full code]] $Su$. By reflection take the middle turn to be left. Measure all distances in edges along the path of cores.
>
> $$
> \begin{aligned}
> u&=S^{a-1}\alpha S^{j-1}L S^{k-1}\gamma S^{c-1}\\
> s&=N-1=a+j+k+c\\
> \ell&=[\alpha=L],\qquad m=[\gamma=L]
> \end{aligned}
> $$
>
> The arms have lengths $a,c$ and the gaps between turns have lengths $j,k$. All lengths are positive. A label of $1$ means that the outer turn agrees in direction with the middle turn. Brackets $[\,]$ denote an indicator.

Each side has its own triple consisting of an arm length, a gap length and a label. Reversal interchanges the sides. We therefore need to recover the unordered pair of triples with multiplicities.

| Internal word | $(a,j,\ell)$ | $(c,k,m)$ | $p_{13}$ |
|---|:---:|:---:|---:|
| RSLRS | $(1,2,0)$ | $(2,1,0)$ | 2 424 116 513 932 |
| RLSRS | $(1,1,0)$ | $(2,2,0)$ | 2 424 116 513 930 |

With [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome#Arms and gap|two bends]] there is only one gap. Here the two ways of pairing gaps with arms can give different graphs. In this example the distances $a+j$ and $c+k$ from the ends to the middle bend distinguish the pairings.

## The three-bend formula

Write $\chi_G(\xi)=\xi^nP_G(-1/\xi)$. Use the [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome#The two-bend formula|straight step and the segment polynomials]]. The matrix $\mathbf M=\mathbf U_S$ shares its final readout row $\mathbf r$ with both turn matrices. The permutation $\mathbf J$ interchanges the second and third coordinates. The column $s_1$ represents one hexagon. For convenience we recall the definitions.

$$
\begin{aligned}
\mathbf u&=(0,\xi-2,0,-1,1)^{\mathsf T}\\
\mathbf h&=(1,1-\xi,-1,0,\xi)\\
B_i&=-\mathbf h\mathbf M^{i-1}s_1=-\mathbf r\mathbf M^{i-1}\mathbf u\\
C_i&=\mathbf h\mathbf M^{i-1}\mathbf J\mathbf u,\qquad D=(\xi-2)^2\\
R_i^f&=C_i-fD,\qquad i\ge1
\end{aligned}
$$

For a side with arm $p$, gap $r$ and label $f$ set

$$
Z(p,r,f)=B_{p+r}-B_pR_r^f
$$

> [!info] Interaction of the two sides
> **Lemma.** Both triples enter the difference from the straight chain as follows.
>
> $$
> \begin{aligned}
> \chi_G-\chi_{A_N}={}&-B_aB_{s-a}-B_cB_{s-c}-{}\\
> &-Z(a,j,\ell)Z(c,k,m)+{}\\
> &+B_aB_cR_{j+k}^{[\ell\ne m]}
> \end{aligned}
> \tag{1}
> $$
>
> In the expansion of the [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Differences of SLR Chains#Several changed seams|product with three substitutions]], the middle turn contributes an extra term. This changes the condition in the last term from $[\ell=m]$ to $[\ell\ne m]$.

> [!note]- Proof of the three-bend formula
> **Proof.** Set $\mathbf e=(0,1,-1,0,0)^{\mathsf T}$. By the [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome#The two-bend formula|expansion of the local difference]],
>
> $$
> \begin{aligned}
> \mathbf M-\mathbf U_\alpha
> &=\mathbf u_\alpha\mathbf h_\alpha+\mathbf e\mathbf e^{\mathsf T}\\
> (\mathbf u_L,\mathbf h_L)&=(\mathbf u,\mathbf h)\\
> (\mathbf u_R,\mathbf h_R)&=(\mathbf J\mathbf u,\mathbf h\mathbf J)
> \end{aligned}
> $$
>
> Replace the three turns by $\mathbf M-(\mathbf M-\mathbf U_\alpha)$ with the appropriate letters in the product
>
> $$
> \mathbf r\mathbf M^{c-1}\mathbf U_\gamma
> \mathbf M^{k-1}\mathbf U_L\mathbf M^{j-1}
> \mathbf U_\alpha\mathbf M^{a-1}s_1
> $$
>
> The term with no differences gives $\chi_{A_N}$. The terms with one difference sum to the first two contributions in (1) and $-B_{a+j}B_{c+k}$. The terms with two differences give
>
> $$
> B_aB_{c+k}R_j^\ell+B_cB_{a+j}R_k^m+B_aB_cR_{j+k}^{[\ell=m]}
> $$
>
> In the term with three differences the symmetry of the ends eliminates $\mathbf e\mathbf e^{\mathsf T}$ only in the two outer positions. Since $\mathbf M\mathbf e=\mathbf e$, $\mathbf e^{\mathsf T}\mathbf M=\mathbf e^{\mathsf T}$ and $\mathbf J\mathbf e=-\mathbf e$, the middle position gives
>
> $$
> \begin{aligned}
> &\mathbf h_\gamma\mathbf M^{k-1}\mathbf e\mathbf e^{\mathsf T}
> \mathbf M^{j-1}\mathbf u_\alpha\\
> &\qquad=-(2\ell-1)(2m-1)D
> \end{aligned}
> $$
>
> Here $\mathbf h\mathbf e=2-\xi$ and $\mathbf e^{\mathsf T}\mathbf u=\xi-2$. The contribution of all three substitutions is
>
> $$
> -B_aB_c\big(R_j^\ell R_k^m-(2\ell-1)(2m-1)D\big)
> $$
>
> The sum $-[\ell=m]+(2\ell-1)(2m-1)$ equals $-[\ell\ne m]$. Grouping the remaining terms by side gives (1). $\square$

## What to compare in two chains

Check lengths $i=1,2,\ldots$ in increasing order. For each chain sum over the two triples $(p,r,f)$ in the pair $\{(a,j,\ell),(c,k,m)\}$.

| Count or weight | Sum | What it records |
|---|---|---|
| $E_i$ | $\sum[p=i]$ | Arms of length $i$ |
| $H_i$ | $\sum[r=i]$ | Gaps of length $i$ |
| $I_i$ | $\sum f[r=i]$ | Those gaps with label $1$ |
| $T_i$ | $\sum[p+r=i]$ | Ends at distance $i$ from the middle bend |
| $J_i$ | $\sum f[p+r=i]$ | Those sides with label $1$ |
| $V_i$ | $\sum r^2[p+r=i]$ | Sum of squared gap lengths on those sides |

The first three rows give lengths and directions. The remaining rows record their distribution between the sides. Take the smallest $i$ at which any number differs. Write $E,H,I,T,J,V$ for the differences, subtracting the second chain from the first.

> [!info] Detecting an interchange of gaps
> **Lemma.** Such an index $i$ exists for distinct classes. All triples with $p+r<i$ agree with multiplicities. At the first difference $|V|<i^2$. If $I=J\ne0$, the shortest arm $p$ and the shortest gap $r$ are unique in each chain and $p+r=i$. This gap has label $1$.

> [!note]- Proof of the interchange lemma
> **Proof.** Knowing every $E_i,H_i,I_i$ gives the two arms and the two labeled gaps separately. At most two ways to form the triples remain. If the arms differ and the gaps have different lengths, only one pairing realizes the smallest possible sum of the shorter arm and shorter gap. The count $T_i$ detects this. If the gaps have equal lengths and different labels, $J_i$ detects the choice for the shorter arm. When the arms are equal or the pairs $(r,f)$ are identical, there is no choice.
>
> Now suppose we know only the lengths below $i$ and the labels of those gaps. Replace all lengths at least $i$ by the same symbol $\infty$ and discard their labels. The resulting two lists agree in both chains. Any triple with sum at most $i$ uses two finite lengths. If triples of sum less than $i$ differed, the preceding argument with the smallest sum would already have detected this.
>
> At sum $i$ there are three possibilities.
>
> 1. The triples with this sum agree. Then $T=J=V=0$.
> 2. Only one chain pairs the unique shortest arm with the unique shortest gap. Then $T=\pm1$, $J=fT$, $V=r^2T$.
> 3. Two equal gaps shorter than $i$ have exchanged their different labels. Then $T=V=0$, $J=\pm1$, $I=0$.
>
> This implies $|V|<i^2$. For $I=J\ne0$ only the second case with $f=1$ is possible. $\square$

## First distinguishing coefficient

> [!info] Comparison rule
> **Proposition.** If $I=J$, introduce a correction $W$. For $J=0$ set $W=0$. For $J\ne0$ take the shortest lengths $p,r$ from the lemma and set
>
> $$
> W=J\big(2p^2+4p-[r=1]\big)
> $$
>
> Then
>
> $$
> \begin{aligned}
> X&=E-T+V-(i^2-2)H+W\\
> Y&=2\big(V-i^2H+W-Jp\big)
> \end{aligned}
> $$
>
> When $J=0$ the term $Jp$ is also zero. The table gives the first nonzero difference $\Delta p_d=p_d(G_1)-p_d(G_2)$.
>
> | Condition | $d$ | $\Delta p_d$ |
> |---|---:|---:|
> | $I\ne J$ | $4i+2$ | $J-I$ |
> | $I=J$, $X\ne0$ | $4i+4$ | $X$ |
> | $I=J$, $X=0$ | $4i+5$ | $-Y$ |

> [!example] Why the example needs the thirteenth coefficient
> For RSLRS and RLSRS all six numbers agree at $i=1$. At $i=2$ only the second chain has a side with both arm and gap of length one. Thus $T=V=-1$ and $E=H=I=J=0$. We get $X=0$, $Y=-2$. The first difference is $2$ at $d=13$, as in the table for seven hexagons.

## Why three tests suffice

In the [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome#How distance enters the degree|two-bend expansion]], moving one edge along the path of cores introduced a factor of order four in $z=1/\xi$. Here contributions from a gap and a whole side of the same length can cancel. To distinguish them we need two more powers in the expansion for an arm.

> [!note]- Refining the series for a straight segment
> **Derivation.** Retain $\lambda,q,\beta_*,\gamma_*$ and the series in formula (3) of the [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome#How distance enters the degree|straight-segment lemma]]. For every $r\ge1$,
>
> $$
> \begin{aligned}
> w_r&=B_r/(\xi^5\lambda^{r-1}\beta_*)=1-q^r\phi_r\\
> v_r^f&=q^rR_r^f=\gamma_*-q^r\psi_r^f\\
> \psi_r^f&=fD+r^2-2+2r^2z+O(z^2)
> \end{aligned}
> $$
>
> Here $D=(\xi-2)^2$, $\gamma_*=O(z^4)$ and $q=z^4(1+10z+O(z^2))$. For $U_r=(B_{r+1}-\lambda B_r)/\xi^5$ the recurrence polynomial has the expansion
>
> $$
> R(y)=y(y-1)^2-(4z^2+24z^3)y^2+O(z^4)
> $$
>
> This follows from $\lambda=a_0-2-4z^2-24z^3+O(z^4)$ in the same lemma. The same initial substitution gives
>
> | $r$ | $[z^0]U_r$ | $[z]U_r$ | $[z^2]U_r$ | $[z^3]U_r$ |
> |---:|---:|---:|---:|---:|
> | 1 | 1 | $-10$ | 41 | $-76$ |
> | 2 | 1 | $-10$ | 51 | $-118$ |
> | 3 | 1 | $-10$ | 65 | $-176$ |
>
> By the recurrence, the second differences of the last two columns are $4$ and $24-40=-16$ for triples starting at $r\ge2$. The first triple gives the same values directly from the table. Hence the coefficients of $z^2,z^3$ are $2r^2+4r+35$ and $-8r^2-18r-50$. Since $\beta_*=1-10z+35z^2-50z^3+O(z^4)$ follows from $B_1$, division gives
>
> $$
> \begin{aligned}
> \phi_r&=U_r/\beta_*+O(z^4)\\
> &=1+(2r^2+4r)z^2+(12r^2+22r)z^3+O(z^4)
> \end{aligned}
> $$
>
> The remaining increments start with $q=O(z^4)$ after we factor out $q^r$. $\square$

> [!note]- Proof of the comparison rule
> **Proof.** Divide (1) by $\xi^{10}\lambda^{s-2}\beta_*^2$. Write the result $\mathcal P$ as the sum of three parts.
>
> $$
> \begin{aligned}
> P_1^*&=-w_aw_{s-a}-w_cw_{s-c}-w_{a+j}w_{c+k}\\
> P_2^*&=w_aw_{c+k}v_j^\ell+w_cw_{a+j}v_k^m\\
> P_3^*&=w_aw_c\big(v_{j+k}^{[\ell\ne m]}-v_j^\ell v_k^m\big)
> \end{aligned}
> $$
>
> In each part take the difference between the two chains and divide by $q^i$. We only need powers from $z^{-2}$ through $z^1$. Since $\psi_r^f$ has a pole of order at most two, a single term $q^r\psi_r^f$ for $r>i$ contributes $O(z^2)$ after division.
>
> **First part.** If $s-a=c+j+k\le i$, all three summands are shorter than $i$. They agree with multiplicities, and the total $s$ determines the remaining arm. The same holds for $s-c$. Thus neither index produces a difference at the required order. The arms contribute $E$ and the sums contribute $T$. Products of corrections carry the factor $q^s$ with $s>i$. We get $E+T+O(z^2)$.
>
> **Second part.** Replace $w_{c+k}$ by $1$ in the first term and $w_{a+j}$ by $1$ in the second. For a sum at least $i$ the discarded correction also carries $v_r^f=O(z^2)$. For a smaller sum the entire corresponding triple agrees by the lemma. The difference of the remaining factors then has order at least $4i-2$, and the common correction has order at least four. In either case the error after division by $q^i$ is $O(z^2)$.
>
> For each side this leaves the product
>
> $$
> w_pv_r^f=\gamma_*-q^p\phi_p\gamma_*-q^r\psi_r^f+q^{p+r}\phi_p\psi_r^f
> $$
>
> Terms involving $\gamma_*$ cancel or have too high an order. Gaps of length $r=i$ contribute
>
> $$
> -ID-(i^2-2)H-2i^2Hz+O(z^2)
> $$
>
> Sides with $p+r=i$ after replacing $\phi_p$ by $1$ contribute
>
> $$
> JD+V-2T+2Vz+O(z^2)
> $$
>
> The correction $(\phi_p-1)fD$ has no negative powers. For $I=J=0$ it cancels by the lemma. For $I=J\ne0$ the unique short pair with label $1$ contributes. By the refined series and $D=z^{-2}-4z^{-1}+4$ this contribution is
>
> $$
> J\big(2p^2+4p+(4p^2+6p)z\big)+O(z^2)
> $$
>
> **Third part.** The order of the bracket suppresses the difference of the outer factors $w_aw_c$. If both gaps are shorter than $i$, their sum and the indicator of unequal labels agree. Otherwise $j+k\ge i+1$. Hence $v_{j+k}^{[\ell\ne m]}$ produces no difference at the required order. In the product $v_j^\ell v_k^m$ the terms involving $\gamma_*$ also have no effect.
>
> This leaves $-q^{j+k}\psi_j^\ell\psi_k^m$. For $j+k\ge i+2$ even two poles give only $O(z^4)$ after division. For $j+k=i+1$ a difference is possible only for lengths $1,i$ with both labels equal to $1$. When $I=J=0$ the number of such products agrees. For $i=1$ their presence is determined by $I_1=2$. When $I=J\ne0$ the common short gap $r$ has label one. The contribution is then
>
> $$
> -J[r=1]qD^2=-J[r=1](1+2z)+O(z^2)
> $$
>
> In this correction we can replace the outer factors $w_aw_c$ by one since they differ from it by $O(z^4)$.
>
> Thus for $I\ne J$ the leading term is $(J-I)z^{-2}$. For $I=J$ addition gives $\Delta\mathcal P/q^i=X+Yz+O(z^2)$. The factor $\xi^{10}\lambda^{s-2}\beta_*^2q^i$ starts with $\xi^{n-4-4i}$. The possible indices of the difference are $4i+2,4i+4,4i+5$, and the last sign changes on passing from $\chi_G$ to $P_G$. We justify the nonzero difference in the last case separately. $\square$

> [!note]- Why zero X forces nonzero Y
> **Proof.** Suppose $I=J=0$ and $Y=0$. Then $V=i^2H$. Since $|V|<i^2$, we get $H=V=0$. By the interchange lemma $T=0$, and then $X=E\ne0$ by the choice of $i$.
>
> If $I=J\ne0$, interchange the chains if necessary so that $I=J=T=1$. Then $i=p+r$, $V=r^2$. The common short gap of length $r$ has label $1$. The second gap of the first chain has length $i$ and label $1$. In the second chain it either has length $i$ and label $0$ or is longer than $i$.
>
> In the first case $H=0$ and $E=0$ by the common total length and common arm $p$. We obtain
>
> $$
> X=-1+r^2+2p^2+4p-[r=1]>0
> $$
>
> In the second case $H=1$ and $E\ge-1$ since the chains share one arm. Then
>
> $$
> X-Y/2=E+1+p>0
> $$
>
> Thus $X$ and $Y$ cannot vanish simultaneously. Two distinct classes always have a distinguishing coefficient. This completes the proof of the theorem. $\square$

## Counting the distinct toponomes

To recover the code, enumerate the positive decompositions $N-1=a+j+k+c$ and the four pairs of labels. We may discard one of the two orders of the sides. Comparing (1) with the entire given polynomial gives a unique class if the input belongs to this family.

> [!info] Number of vertex toponomes with three bends
> **Corollary.** For $N\ge5$ the number of distinct polynomials is
>
> $$
> \boxed{2\binom{N-2}{3}+[N\equiv1\pmod 2]\frac{N-3}{2}}
> $$

> [!note]- Proof of the count
> **Proof.** After fixing the middle turn as L, there are $\binom{N-2}{3}$ choices of positions and four choices of the outer turns. Reversal fixes exactly the words with $a=c$, $j=k$ and $\ell=m$. For even $N$ there are none. For odd $N$ the equation $a+j=(N-1)/2$ has $(N-3)/2$ positive solutions, each with two choices of label. The remaining words form pairs. By the theorem the number of classes equals the number of polynomials. $\square$

> [!example] Five hexagons
> There are three classes. For the internal words LLL, LLR and RLR the coefficient $p_6$ is $9\,049\,502$, $9\,049\,503$ and $9\,049\,504$ respectively. Here it suffices to count adjacent turns in the same direction.

**Scope.** Recovery from the full toponome of the forest expansion follows by the substitution $x_k=(k+1)t^k$. For arbitrary lengths the general [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains#Two conjectures on full distinguishability|reconstruction question]] remains open for the entire $P_G(t)$ from four bends onward and for $P_G(1)$ at given $N$ from two bends onward.

**Verification and provenance.** We derived (1) and the comparison rule here from the two-bend expansion by accounting for the middle position. We have not investigated priority. The [exact verification program](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_multiple_bends.py) builds the graphs edge by edge and independently computes the polynomials from their Laplacians. For $5\le N\le12$ it confirmed the polynomials, predicted indices and coefficient differences across 670 classes and 53 272 pairs of the same length. The three rows of the rule applied 27 081, 21 563 and 4628 times respectively. These computations check the proof for arbitrary lengths.
