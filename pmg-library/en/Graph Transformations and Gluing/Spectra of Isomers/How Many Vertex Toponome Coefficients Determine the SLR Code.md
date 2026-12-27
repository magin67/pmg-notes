---
title: "How Many Vertex Toponome Coefficients Determine the SLR Code?"
date: 2026-12-27
updated: 2026-12-27
revision: 1
translated_revision: 1
status: draft
text_prepared_by: ChatGPT
lang: en
translation_key: initial-vertex-toponome-coefficients-and-slr-reconstruction
order: 16
description: "The conjecture on the first 4N-10 coefficients, why degree 12 occurs, proved cases and exact checks through 20 hexagons."
---

Changing the direction of the last bend can push the first difference between two vertex toponomes almost to the end of the polynomial. For example, the six-hexagon chains LSSL and LSSR first differ at grade fourteen. Adding one straight hexagon between the bends moves the difference to grade eighteen. How many coefficients must we read to be certain of recovering the chain?

[[ru/Преобразования и сочленения графов/Спектры изомеров/Сколько коэффициентов вершинного топонома нужно для восстановления SLR-кода|Русская версия]] · [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions|Spectra of Isomers]] · [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions#Part III. Spectral distinguishability of chains|Part III. Spectral distinguishability of chains]]

## The initial segment

Consider open abstract chains of $N\ge4$ hexagons. Consecutive hexagons share exactly one edge and its endpoints. We count this edge once. All conductances are one. The input and output seams of an interior hexagon are vertex-disjoint. Nonconsecutive hexagons are disjoint. There are no extra contacts.

In the [[en/Graph Transformations and Gluing/Spectra of Isomers/SLR Codes of Hexagonal Chains#Which words specify the same graph|SLR code]], omit the initial marker S. The internal word $w$ has length $m=N-2$. S denotes a straight step, L and R denote turns. Write $\bar w$ for interchanging L and R and $w^*$ for reading in reverse order. Equivalence $u\sim v$ allows both operations and their composition.

Write the univariate vertex toponome in two orders of powers. The exponent counts forest edges in $P_w$ and components in $Q_w$. The coefficient $p_j$ counts spanning forests with $j$ edges and one chosen root in each component.

$$
\begin{aligned}
P_w(t)&=\det(\mathbf I_n+t\mathbf L_w)\\
&=\sum_{j=0}^{n-1}p_j(w)t^j\\
Q_w(z)&=z^nP_w(1/z)\\
&=\det(z\mathbf I_n+\mathbf L_w)\\
n&=4N+2\\
D&=4N-10=4m-2
\end{aligned}
$$

> [!note] Initial segment conjecture
> **Conjecture.** If two chains of the same length agree in $p_1,\ldots,p_D$, then $u\sim v$. Equivalently, for distinct classes of the same length we conjecture
>
> $$
> \boxed{u\not\sim v\quad\Longrightarrow\quad \deg(Q_u-Q_v)\ge12}
> $$
>
> Here $\deg 0=-\infty$. The conjecture concerns an initial segment. A smallest set of coefficients with unrestricted indices could be different.

Indeed, $p_0=1$ and $p_1=2(5N+1)$ determines $N$. If the first difference occurs at $j$, the degree of the difference of the two $Q$ polynomials is $n-j$. At $j=D$ this leaves $n-D=12$. If the first $D$ coefficients agree, the degree is at most 11. Moreover, the constant terms of both $Q$ polynomials vanish and the linear coefficients both equal $n\tau$ by [[en/Graph Transformations and Gluing/Chains of cores/Why Chain Configuration Preserves Matroid Parameters|invariance of the spanning tree count]]. The remaining difference has the form $z^2 H(z)$ with $\deg H\le9$, including $H=0$.

The conjecture strengthens [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains#Two conjectures on full distinguishability|reconstruction from all coefficients]]. Recovery from the sum $P_w(1)$ for a given $N$ remains a separate question. The following table summarizes the scope of the results.

| Information about the chains | What $p_1,\ldots,p_D$ determine |
|---|---|
| At least one has at most three bends | The code among all chains |
| Bend positions are given | All directions for four bends or for pairwise distinct gaps between successive bends |
| One chain is obtained by reflecting a symmetric interval of the other | Separation of every such pair from different classes |
| Both words have the form $uS^k$ with $k\ge4\lvert u\rvert$ and the same $k$ | The code within this family |
| Length alone, $4\le N\le20$ | Exact enumeration distinguishes all classes |

## A pair attaining the bound

> [!info] A lower bound at every length
> **Proposition.** For any $N\ge4$ put $g=N-4$. The inequivalent words $LS^gL$ and $LS^gR$ have equal first $D-1$ coefficients and differ by one at grade $D$. Write $\Delta Q=Q_{LS^gR}-Q_{LS^gL}$ and $\Delta P=P_{LS^gR}-P_{LS^gL}$.
>
> $$
> \begin{aligned}
> \Delta Q&=z^2(z+2)^2(z^2+5z+5)^4\\
> \Delta P&=t^D(1+2t)^2(1+5t+5t^2)^4
> \end{aligned}
> $$

> [!note]- Proof of the lower bound
> **Proof.** Both symmetries preserve whether the turns agree. In the [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome#What stays fixed as the gap grows|two-bend formula]], both arms have length 1. Substitution of $B_1(\xi)=\xi(\xi^2-5\xi+5)^2$ and $\xi=-z$ gives the first line. Reversing powers gives the second. The degree of the first product is 12 and $4g+6=D$. $\square$

Each additional straight hexagon increases both the vertex count and the first differing index by four. The difference in the variable $z$ stays fixed. This formula is the two-bend observation by Dot, generalized by the [[en/Graph Transformations and Gluing/Spectra of Isomers/Suffix Reflection and Extremal Vertex Toponomes#Why the gap length drops out|suffix reflection identity]].

## How the number 12 depends on the core size

Replace each hexagon by a cycle $C_M$ with $M=2r+2\ge6$. Keep the seam conditions. For input $(v_0,v_1)$ take output $(v_i,v_{i+1})$. Use $i=r+1$ for S and $r+1-a$ and $r+1+a$ for L and R respectively, with $1\le a\le r-1$. The next cycle takes the output endpoints in reverse order. The side lengths in edges between input and output are $r,r$ for S and $r-a,r+a$ for a turn, interchanged for the opposite turn.

![Two equal turns for hexagons and two choices for octagons](images/Shortest%20Path%20and%20Degree%20of%20the%20Difference.svg)

**The two interior cycles at $g=0$.** The end cycles have been removed, leaving their seams. The green path of length $d$ takes the short side of each turn. Reversing the second turn requires one more step across the shared seam.

> [!info] Cycle size and output shift
> **Proposition.** For this pair of words over cycles $C_M$ and any $g\ge0$, the first nonzero coefficient of $P_{LS^gR}-P_{LS^gL}$ is 1 at grade $j=2rg+4(r-a)+2$. Hence
>
> $$
> \boxed{\deg\Delta Q=2M+4(a-1)}
> $$

> [!note]- Proof by shortest paths
> **Proof.** Remove the two end cycles while retaining their seams. Restoring each cycle adds a path of $M-1$ edges between the endpoints of its seam. Write $\mathbf A,\mathbf B$ for the Laplacians of these paths. Include missing vertices as isolated vertices. From $\log P$ subtract the contributions of both graphs with one addition and add back the graph with neither. The three corrections agree for the two words by reflection. Only closed walks using both additions remain.
>
> By the [[en/Graph Transformations and Gluing/Spectra of Isomers/Subwords of the SLR Code and Coefficients of the Vertex Toponome#Distance between seams|proof of the subword formula]], seams at distance $d$ require at least $2d+2$ steps. Each seam supplies one diagonal factor of its addition. Between these factors a walk must travel from one seam to the other and back. A unique shortest path gives coefficient $-1$. Indeed, cyclic shifts cancel the divisor $2d+2$ in the logarithm. Both stays have weight 1 and the $2d$ edge steps have positive total weight. The minus sign comes from the even power in the logarithm. This argument is independent of the length of the added path.
>
> Equal turns have a unique shortest path with $d=rg+2(r-a)$. Opposite turns require at least one change of side or a detour of $2a\ge2$ extra steps. One change is attainable, so the distance is $d+1$. Subtracting logarithms gives first coefficient $+1$ at grade $2d+2$. The toponomes have the same first difference since their constant terms are one. Subtract this grade from $n=2r(g+4)+2$. $\square$

A hexagon allows only $a=1$, giving $2M=12$. For an octagon, shifting by one or two edges gives 16 or 20. This calculation explains the degree for the chosen pair. A general theorem for hexagons would still need to rule out lower degrees for every other pair of distinct classes.

## At most three bends

> [!info] Recovery without prescribed bend positions
> **Corollary.** If at least one chain has at most three bends, equality of $p_1,\ldots,p_D$ implies $u\sim v$ for every $N\ge4$.

> [!note]- Proof using the tables of first differences
> **Proof.** By the [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains#Bends and adjacent turns in the same direction|fourth-grade formula]], $p_4(S^m)-p_4(w)$ equals the number of bends. Thus both chains have the same bend count. Write $s=N-1$, so $D=4s-6$. Measure distances in edges of the path of cores. There is a single straight chain.
>
> **One bend.** The arms $a,c$ sum to $s$. By the [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome#How distance enters the degree|straight segment lemma]], the bend contributes $-B_a B_c$ relative to the straight chain in $\chi(\xi)=\xi^n P(-1/\xi)$. Removing a common factor of degree $n-4$ leaves two series of the form $1-q^a(1+O(\xi^{-2}))$ with indices $a,c$, where $q\sim\xi^{-4}$. For distinct unordered pairs, the smaller of the two short lengths $i$ occurs once and $i<s/2$. The first difference has index $4i+4\le 2s+2\le D$ for $s\ge4$. At $s=3$ there is only one class with a single bend.
>
> **Two bends.** In the [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome#Where two words first differ|two-bend table]], the first distance $i$ at which the data differ gives index $4i+2$, $4i+4$ or $4i+5$. Each of the three lengths is at most $s-2$. For $i\le s-3$ we have $4i+5\le4s-7$. At $i=s-2$ shorter lengths already agree separately for the arms and the gap. Their total counts are fixed, so only the agreement of the turns can differ. This gives index $4i+2=D$.
>
> **Three bends.** Each side gives a triple consisting of an arm, a gap and a flag for equal turns. All four lengths are at most $s-3$. If the data in the [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Three Bends from the Vertex Toponome#What to compare in two chains|permutation lemma]] agree through $s-3$, both arms and both labelled gaps are known. Triples with length sum less than $s-2$ also agree. For $s\ge5$ at most one triple remains since $2(s-2)>s$. The remaining data determine it. At $s=4$ all lengths equal one and the count of equal successive turns suffices. Distinct classes must therefore differ at some $i\le s-3$. By the [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Three Bends from the Vertex Toponome#First distinguishing coefficient|three-bend table]], the index is at most $4i+5\le4s-7$. $\square$

## Reflecting a symmetric interval

With the positions given, we can change turn directions one at a time. Label each gap between successive turns by $f=1$ if the directions agree and $f=0$ otherwise. The [[en/Graph Transformations and Gluing/Spectra of Isomers/Suffix Reflection and Extremal Vertex Toponomes#Recovering directions from the gaps|shortest gaps with changed labels]] often reveal the first difference. If one label rises and another falls at that distance, the contributions may cancel.

> [!info] One turn or a whole interval
> **Theorem.** Let $w=uYv$ and $w'=u\bar Yv$. Suppose $Y$ begins and ends with a turn, and $Y^*=Y$ or $Y^*=\bar Y$. If $w\not\sim w'$, the first difference occurs no later than $p_D$. In particular, one can change a single selected turn in arbitrary surroundings.

Read the surroundings outwards on either side of $Y$. As long as the letters match under the relevant reflection, the subword contributions cancel. The first mismatch identifies the shortest paths to compare.

> [!note]- Proof by subword contributions
> **Proof.** By the [[en/Graph Transformations and Gluing/Spectra of Isomers/Subwords of the SLR Code and Coefficients of the Vertex Toponome#Contribution of one occurrence|subword expansion]], the difference of logarithms sums the differences of $\Phi_x$ over all nonempty intervals. Its first index and coefficient agree with those of the difference of toponomes. Reversal and global reflection preserve each contribution.
>
> Write $d(x)=|x|+\#S(x)+c(x)$, where $c(x)$ counts changes of direction after deleting S. If $x$ contains a turn, all shortest paths between its outer seams have the same endpoints. They take the short side of the first and last turns. Choosing the long side at an end adds two steps and saves at most one crossing there, even if other turns also change sides. The outer straight runs require no crossings.
>
> Let $G(x)$ count shortest paths, and let $w(p)$ sum the vertex degrees along path $p$, including both endpoints, in the strip of $x$ alone. By [[en/Graph Transformations and Gluing/Spectra of Isomers/Subwords of the SLR Code and Coefficients of the Vertex Toponome#Distance between seams|formulas (2) and (3)]], for $i=2d(x)+2$ we have
>
> $$
> \begin{aligned}
> [t^i]\Phi_x&=-G(x)^2\\
> [t^{i+1}]\Phi_x&=4G(x)^2+2G(x)\sum_p w(p)
> \end{aligned}
> $$
>
> There are no earlier terms. Extending the interval by one letter increases $d$ by at least one.
>
> **Cancellation.** Reflect both words if necessary so that $Y$ begins with L. Write $Jx=\bar x$ and choose $\sigma\in\{0,1\}$ so that $Y^*=J^\sigma Y$. Read the following words from the outer ends towards the interval
>
> $$
> A=u,\qquad B=J^{1+\sigma}v^*
> $$
>
> If $A=B$, reversal followed by $J^{1+\sigma}$ maps $w$ to $w'$. Otherwise let $C$ be the longest common suffix of $A,B$, put $r=|C|$ and let $\alpha,\beta$ be the letters immediately before it. Denote a missing letter by $\varnothing$.
>
> Intervals inside or outside $Y$ contribute nothing. An interval crossing only the left boundary contributes $\Phi_{aY_h}-\Phi_{a\bar Y_h}$, where $a$ is a nonempty suffix of $A$ and $Y_h$ is the prefix of $Y$ of length $h$. On the right the sign reverses with a suffix of $B$, since the last $h$ letters of $Y$ read backwards give $J^\sigma Y_h$. Contributions cancel for suffixes of length at most $r$.
>
> For intervals crossing both boundaries and extending at most $r$ letters on each side, interchange the two extension lengths. Reversal and $J^{1+\sigma}$ take $aYJ^{1+\sigma}b^*$ to $b\bar YJ^{1+\sigma}a^*$ for suffixes $a,b$ of $C$. These contributions cancel as well. Every remaining interval extends at least $r+1$ letters on one side.
>
> **No turn in $C$.** This includes the empty suffix. Without outside turns the words are mirrors. Otherwise find the least number $g$ of straight steps to an outside turn. Intervals with no outside turn are invariant under reflection. For $LS^gL,LS^gR$ the first difference is $-1$ at grade $4g+6$, and for $RS^gL,RS^gR$ it is $+1$. The sign reverses on the right. If both sides attain the minimum, the letters in $A,B$ are opposite by maximality of $C$. Their contributions add and $4g+6\le D$.
>
> **A turn in $C$.** Let $f_0,l$ be the first and last turns of $C$. Put
>
> $$
> \begin{aligned}
> j&=2d(C)+6\\
> a&=G(C),\qquad b=G(\bar f_0 C)
> \end{aligned}
> $$
>
> For each available letter $h$ among $\alpha,\beta$, compare $hCL$ and $hCR$. The word ending in $l$ has distance one less. It contributes first. The common sign depends on $l$ and reverses on the right.
>
> | Letter | Grade | Absolute contribution |
> |---|---:|---:|
> | $f_0$ | $j$ | $a^2$ |
> | S | $j+2$ | $a^2$ |
> | $\bar f_0$ | $j+2$ | $b^2$ |
> | $\varnothing$ | - | 0 |
>
> Appending S or a turn agreeing with the nearest turn extends each shortest path uniquely. No crossing is needed on the added part. This gives the path counts in the table. Extending an interval at either end delays its earliest contribution by at least two grades.
>
> Cancellation remains possible only for S and $\bar f_0$ when $a=b$. If $C$ starts with $s$ straight steps, each path in $C$ extends left across $\bar f_0$ with a crossing at any of the $s+1$ seams before $f_0$. Thus $b\ge(s+1)a$. Equality $a=b$ forces $s=0$ and accounts for all paths.
>
> Paths in $SCl$ and $\bar f_0 Cl$ start at a vertex of degree 2. The second vertex has degree 2 on the route through S but is an internal seam endpoint of degree 3 on the route through $\bar f_0$. From the third vertex on, the paths and degrees agree. Each corresponding pair of paths thus differs by one in its degree sum. The second coefficient formula gives an absolute difference of $2a^2$ at grade $j+3$. Longer intervals enter no earlier than $j+4$. Finally $d(C)\le2r-1$ and $m\ge2r+2$, so $j+3\le4r+7\le D$. $\square$

> [!example] A difference at an odd grade
> RLLRS and RLRRS differ at the middle turn. In the proof's notation $A=RL$, $B=SL$, $C=L$. Contributions at grade ten cancel, but $p_{11}(\mathrm{RLLRS})-p_{11}(\mathrm{RLRRS})=2$.

This comparison uses the symmetry of the interval. For example, reflecting RLSR in LRLSRR gives LLRSLR. The outer L and R would be symmetric around a single turn, but the end of RLSR read backwards fails to match its beginning even up to reflection. The first ten coefficients agree and the difference at grade 11 is $-2$.

## Four bends at prescribed positions

> [!info] Repeated distances
> **Theorem.** For four prescribed bend positions the first $D$ coefficients determine the directions up to code symmetries. The distances between bends may repeat.

There are three gaps. A single changed label is covered by [[en/Graph Transformations and Gluing/Spectra of Isomers/Suffix Reflection and Extremal Vertex Toponomes#Which coefficients change|suffix reflection]]. For two changed labels, reflect the interval between those gaps. It contains one turn or two turns separated by straight steps. Both cases fall under the symmetric interval theorem. When all three labels change, the sum of changes on the shortest gaps can vanish only if two gaps are equally short, their labels move in opposite directions and the third gap is longer.

> [!example] A second cancellation
> In LLRSR and LRRSL the distances between the four bends are $1,1,2$. Both arms have length 1. The changes at grade 6 cancel in the first comparison, and even $p_{10}$ and $p_{11}$ agree at the next stage. The first difference is $p_{12}(\mathrm{LLRSR})-p_{12}(\mathrm{LRRSL})=6$.

> [!note]- Proof for three changed labels
> **Proof.** The preceding discussion leaves the distances $(d,d,e)$ and $(d,e,d)$ up to reversal, with $e>d$. Count distances in edges of the path of cores. Including arms $a,c$ gives $s=a+c+2d+e=N-1$. Write the gap sign as $2f-1$. In the first chain the two short gaps have signs $+1,-1$ in order (exchange the chains if needed), and the long gap has sign $\omega$. The second chain has all signs reversed. Write $\Delta$ for the difference in this order.
>
> **Two parts of the state.** Work with $\chi(\xi)=\xi^n P(-1/\xi)$. In the [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome#The two-bend formula|two-bend formula]] the straight step $\mathbf M$ preserves the symmetric part of the state and acts as the identity on $\mathbf e=(0,1,-1,0,0)^{\mathsf T}$. Put $y=\xi-2$. Write $\mathbf u_0,\mathbf h_0$ for the symmetric parts of the column $\mathbf u$ and row $\mathbf h$ in that formula. The symmetry interchanges the second and third coordinates. Take $\epsilon=1$ for L and $\epsilon=-1$ for R. In the local difference expansion a turn subtracts two terms from $\mathbf M$
>
> $$
> (\mathbf u_0+\epsilon y\mathbf e/2)
> (\mathbf h_0-\epsilon y\mathbf e^{\mathsf T}/2)
> +\mathbf e\mathbf e^{\mathsf T}
> $$
>
> Since $\mathbf e^{\mathsf T}\mathbf e=2$, using the symmetric part and the coefficient of $\mathbf e$ as coordinates gives the turn matrix
>
> $$
> \begin{aligned}
> \mathbf U_\epsilon&=
> \begin{pmatrix}
> \mathbf M_{\rm sym}-\mathbf u_0\mathbf h_0&\epsilon y\mathbf u_0\\
> -\epsilon y\mathbf h_0/2&\kappa
> \end{pmatrix}\\
> \kappa&=y^2/2-1
> \end{aligned}
> $$
>
> The initial column $s_1$ and terminal row $\mathbf r$ are symmetric. The same formulas give
>
> $$
> \begin{aligned}
> B_i&=-\mathbf h_0\mathbf M^{i-1}s_1=-\mathbf r\mathbf M^{i-1}\mathbf u_0\\
> K_i&=\mathbf h_0\mathbf M^{i-1}\mathbf u_0=C_i-y^2/2
> \end{aligned}
> $$
>
> Take $\lambda,q=1/\lambda,\beta_*,\gamma_*$ from the [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Two Bends from the Vertex Toponome#How distance enters the degree|straight segment lemma]]. Write $x=1/\xi$ and put
>
> $$
> \begin{aligned}
> w_i&=B_i/(\xi^5\lambda^{i-1}\beta_*)\\
> h_i&=q^i K_i\\
> X(p,r)&=w_{p+r}-w_p h_r\\
> X(p,r,l)&=w_{p+r+l}-w_p h_{r+l}-{}\\
> &\quad-X(p,r)h_l
> \end{aligned}
> $$
>
> The formulas for $X$ insert one or two blocks $\mathbf M_{\rm sym}-\mathbf u_0\mathbf h_0$ from an end towards a turn. For example, one insertion before normalization gives $B_{p+r}-B_p K_r$.
>
> **Subtraction.** Entering the one-dimensional part at turn $i$ and returning at turn $j$ contributes the product of the intervening gap signs. When all signs change, only pairs $(1,2),(2,3),(3,4),(1,4)$ survive subtraction. Two separate visits would contribute the unchanged product of the first and third signs. For $(1,4)$ the two middle turns contribute $\kappa^2$ and the product of signs is $-\omega$.
>
> Put $Z=\Delta\chi/(-y^2\xi^{10}\lambda^{s-2}\beta_*^2)$ and $U=q^{2d}\kappa^2 w_a w_c$. Subtracting opposite signs cancels the factor $1/2$ at entry. The straight step acts as the identity in this part, so the power of $q$ equals the distance covered there. This gives
>
> $$
> \begin{aligned}
> Z_{dde}={}&q^dw_aX(c,e,d)-{}\\
> &-q^dX(a,d)X(c,e)+{}\\
> &+\omega q^e\{X(a,d,d)w_c-U\}\\[3pt]
> Z_{ded}={}&q^dw_aX(c,d,e)-{}\\
> &-q^dX(a,d,e)w_c+{}\\
> &+\omega q^e\{X(a,d)X(c,d)-U\}
> \end{aligned}
> $$
>
> **Leading terms.** The [[en/Graph Transformations and Gluing/Spectra of Isomers/Recovering Three Bends from the Vertex Toponome#First distinguishing coefficient|three-bend expansion]] and the straight segment lemma give
>
> $$
> \begin{aligned}
> q&=x^4(1+O(x)),\quad w_i=1-q^i\phi_i\\
> \phi_i&=1+(2i^2+4i)x^2+O(x^3)\\
> h_i&=\gamma_*-q^i(y^2/2+i^2-2+O(x))\\
> \gamma_*&=O(x^4)
> \end{aligned}
> $$
>
> Put $\delta=[d=1]$. In each formula collect the terms with prefactor $q^d$. Divide this part by $q^d$. The terms involving $h_d$ cancel, leaving respectively
>
> $$
> \begin{aligned}
> &w_a w_{c+e+d}-w_{a+d}w_{c+e}+{}\\
> &\quad+w_c(w_{a+d}h_e-w_a h_{e+d})\\[3pt]
> &w_a w_{c+d+e}-w_c w_{a+d+e}-{}\\
> &\quad-h_e(w_a w_{c+d}-w_c w_{a+d})
> \end{aligned}
> $$
>
> In the first expression $q^d(h_e-h_{e+d})=q^e(-\delta x^2/2+O(x^3))$. The second vanishes for $a=c$. In both cases $U=O(x^4)$ and $h_d=-\delta x^2/2+O(x^3)$. For the order $(d,e,d)$ set $R=\min(a,c)$ and $\sigma=\operatorname{sgn}(c-a)$. Substitution gives
>
> $$
> \begin{aligned}
> Z_{dde}={}&-q^{d+a}(\phi_a+O(x^4))+{}\\
> &+q^e\{\omega+(\omega-1)\delta x^2/2+{}\\
> &\qquad+O(x^3)\}\\[3pt]
> Z_{ded}={}&-\sigma q^{d+R}(\phi_R+O(x^4))+{}\\
> &+\omega q^e(1+\delta x^2+O(x^3))
> \end{aligned}
> $$
>
> For $(d,d,e)$ put $R=a$, $\sigma=1$. The normalizing factor has leading term $-\xi^{n-2}$. For $\sigma=0$ the first difference is $-\omega$ at grade $4e+2$. Otherwise, if $d+R\ne e$, the smaller exponent $i=\min(d+R,e)$ gives the first difference at grade $4i+2$. When the exponents agree the difference at grade $4e+2$ equals $\sigma-\omega$.
>
> This leaves $d+R=e$ and $\sigma=\omega$. Inside the factor multiplying $q^e$ the constants cancel and there are no linear terms. Put $H=2R^2+4R$. The quadratic term gives
>
> $$
> \Delta p_{4e+4}=
> \begin{cases}
> H,&(d,d,e)\\
> \sigma(H-\delta),&(d,e,d)
> \end{cases}
> $$
>
> Both values are nonzero. Since $s\ge e+4$, we have $4e+4\le4s-6=D$. $\square$

## A long straight end

> [!info] Arbitrarily many bends
> **Theorem.** Suppose the chains can be oriented so that their internal words have the form $uS^k$ and $vS^k$, where $|u|=|v|=h\ge1$ and $k\ge4h$. Then agreement of the first $D$ coefficients implies equivalent codes.

For example, for words of length 20 it suffices to know that the last 16 steps are straight. There is no assumption on the first four letters. The straight segment repeats the same transfer matrix. One eigenvalue contributes a term of such high degree that the others cannot cancel it.

> [!note]- Proof using the straight step matrix
> **Proof.** At the ordered output $(x,y)$ of a fragment write the state $s=(A,B,C,D_0,E)^{\mathsf T}$ for $z\mathbf I+\mathbf L$. Here $A$ is its determinant, $B,C$ are the principal minors deleting $x,y$ respectively, $D_0$ is the $(x,y)$ entry of the adjugate, and $E$ is the principal minor deleting both vertices. Keep the original vertex degrees.
>
> **Change of variable.** Use the [[en/Graph Transformations and Gluing/Spectra of Isomers/Toponomes of Hexagonal Chains and Their Recurrences#Three recurrence matrices for the code|recurrence matrices]] $\mathbf N_\alpha(t)$ and $\mathbf H=\operatorname{diag}(1,z,z,z,z^2)$. Passing from $\mathbf I+\mathbf L/z$ to $z\mathbf I+\mathbf L$ multiplies a minor deleting $r$ rows and columns by $z^{n-r}$ on a fragment of $n$ vertices. Each hexagon adds four vertices. With $b=z+1$ we obtain
>
> $$
> \begin{aligned}
> \mathbf A_\alpha&=z^4\mathbf H^{-1}\mathbf N_\alpha(1/z)\mathbf H\\
> s_0&=\mathbf A_S(z(z+2),b,b,1,1)^{\mathsf T}\\
> s_i(u)&=\mathbf A_{u_i}s_{i-1}(u)
> \end{aligned}
> $$
>
> The second line turns the initial edge into the first hexagon. After $h$ letters we still need $k$ straight steps and the terminal hexagon. Combine the second and third coordinates by putting $\mathbf T s=(A,B+C,D_0,E)^{\mathsf T}$. Substitution gives
>
> $$
> \begin{aligned}
> \mathbf T\mathbf A_\alpha&=\mathbf M\mathbf T-Wv_\alpha\\
> W&=(0,z+2,1,1)^{\mathsf T}\\
> v_L&=(1,-z-1,1,0,-z)\\
> v_R&=(1,1,-z-1,0,-z)\\
> v_S&=0
> \end{aligned}
> $$
>
> Here $\mathbf M$ consists of columns 1, 2, 4, 5 of $\mathbf T\mathbf A_S$. Write $\mathbf e_1$ for the first coordinate column. Set $\Delta s_h=s_h(u)-s_h(v)$ and $\Delta Q=Q_{uS^k}-Q_{vS^k}$. Introduce an auxiliary polynomial $F$ in $Y$ for the two words and iterate the transfer
>
> $$
> \begin{aligned}
> c_i&=v_{u_i}s_{i-1}(u)-v_{v_i}s_{i-1}(v)\\
> F(Y)&=\sum_{i=1}^h c_i Y^{h-i}\\
> \mathbf T\Delta s_h&=-F(\mathbf M)W\\
> \Delta Q&=-\mathbf e_1^{\mathsf T}\mathbf M^{k+1}F(\mathbf M)W
> \end{aligned}
> $$
>
> Before step $i$ the fragment has $4i+2$ vertices. The leading terms cancel in $A-(z+1)B$ and $A-(z+1)C$, so $\deg c_i\le4i+1$. At $z=0$ we have $A=0$ and $B=C$ by the matrix-tree theorem. Hence $z$ divides every $c_i$.
>
> **Four roots.** Expanding the determinant and the required cofactors gives
>
> $$
> \begin{aligned}
> p(Y)&=\det(Y\mathbf I-\mathbf M)\\
> &=Y^4-A_*(Y^3+Y)+{}\\
> &\quad+B_*Y^2+1\\
> A_*&=z^4+10z^3+32z^2+{}\\
> &\quad+36z+12\\
> B_*&=2A_*+4z^2+16z+14\\
> G(Y)&=\mathbf e_1^{\mathsf T}\operatorname{adj}(Y\mathbf I-\mathbf M)W\\
> &=z(D_*Y^2-C_*Y+1)\\
> D_*&=(z^2+5z+5)^2\\
> C_*&=A_*+z^2+4z+2
> \end{aligned}
> $$
>
> The polynomial $p$ is irreducible over $\mathbb Q(z)$. By Gauss's lemma a factorization of the monic polynomial would yield monic factors over $\mathbb Q[z]$ preserving their degrees at $z=1$. But $Y^4-91Y^3+216Y^2-91Y+1$ has neither root $\pm1$. Two monic integer quadratics cannot both have constant term $-1$ because the coefficients of $Y,Y^3$ would then be opposite. If both constants are 1, the linear coefficients sum to $-91$ and multiply to 214, with nonsquare discriminant 7425.
>
> If $F$ vanishes at one root of $p$, then $p\mid F$ and $F(\mathbf M)=0$. The states agree after applying $\mathbf T$, in particular at $z=1$. Jacobi's identity $BC=AE+D_0^2$ together with the sum recovers $B,C$ up to interchange. Interchange corresponds to global reflection. The [[en/Graph Transformations and Gluing/Spectra of Isomers/Rooted Forests and Decoding the Boundary State#The inverse algorithm and the decoding theorem|decoding theorem]] gives equality of $u,v$ up to reflection. Thus all four values of $F$ are nonzero for inequivalent full words.
>
> **Degree bound.** For a series at infinity the degree is the highest exponent of $z$. Put $V=Y+1/Y$. In $p(Y)/Y^2=V^2-A_*V+B_*-2=0$ one root in $V$ has leading term $z^4$ and the other equals $2+4z^{-2}+O(z^{-3})$ since $p(1)=4(z+2)^2$. This gives four distinct roots
>
> $$
> \begin{aligned}
> \lambda&\sim z^4,\quad \lambda^{-1}\sim z^{-4}\\
> \mu_\pm&=1\pm 2/z+O(z^{-2})
> \end{aligned}
> $$
>
> | Root $\rho$ | $\deg p'(\rho)$ | $\deg G(\rho)$ | $\deg F(\rho)$ |
> |---|---:|---:|---:|
> | $\lambda$ | 12 | 13 | $\ge1-12h$ |
> | $\lambda^{-1}$ | 4 | $\le1$ | $\le4h+1$ |
> | $\mu_\pm$ | 3 | $\le4$ | $\le4h+1$ |
>
> The derivative $p'$ with respect to $Y$ gives a product of three root differences. At $\mu_\pm$ the leading terms of $G$ contain $Y^2-Y$, losing at least one degree. For the three bounded roots the estimate on $F$ follows from $\deg c_i\le4i+1$. The product $\prod_{p(\rho)=0}F(\rho)$ is a nonzero resultant in $\mathbb Z[z]$. Since $z\mid F$ it is divisible by $z^4$. The degrees sum to at least 4, giving $\deg F(\lambda)\ge4-3(4h+1)=1-12h$.
>
> Partial fractions of $G(Y)/p(Y)$ give
>
> $$
> -\Delta Q=\sum_{p(\rho)=0}\rho^{k+1}F(\rho)\frac{G(\rho)}{p'(\rho)}
> $$
>
> For $k\ge4h$ the term with $\lambda$ has degree at least $4k+6-12h\ge4h+6$, while all others have degree at most $4h+2$. The leading term survives. For $h\ge2$ we have $4h+6>11$, proving the bound. At $h=1$, $p_4$ separates S from a turn, and L and R are equivalent. $\square$

The condition $k\ge4h$ is sufficient. Appending straight steps changes the toponome. The theorem alone does not solve the problem for the original chain without that end.

## Exact computation and the open question

> [!example] Enumeration of classes
> **Direct computation.** At each $4\le N\le20$, the initial segments $p_1,\ldots,p_D$ distinguish all classes. The search covered $145\,307\,288$ classes, including $96\,864\,964$ at $N=20$. In this range $D$ is the exact minimum initial length for each $N$.

> [!example]- How all classes were checked
> Read both halves from the ends to the centre. With a central turn use global reflection to choose L and enumerate unordered pairs of halves. With no centre or a central S take each half up to reflection and test both relative orientations when neither half is straight. If one half is straight a single choice suffices. Compare the count with [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectral Distinguishability of SLR Chains#Why a fixed number of leading coefficients is insufficient|Burnside's formula]] for $m=N-2$
>
> $$
> \frac{3^m+1+3^{\lceil m/2\rceil}+3^{\lfloor m/2\rfloor}}4
> $$
>
> Agreement through grade $D$ implies equal residues of $P_w(2)$ modulo $2^{\min(64,D+1)}$. Seven pairs had equal residues, one at each of $N=5,7,19$ and four at $N=20$. For these 14 words compute $P_w(2^b)$ modulo $2^{b(D+1)}$ with $b=8N+8$. Hadamard's inequality for the positive definite matrix $\mathbf I+\mathbf L$ gives $0\le p_j\le P_w(1)\le4^n<2^b$. Each coefficient therefore occupies its own digit without carries. All seven pairs differ.
>
> Already at $N=7$ the 70 classes have affine dimension 23 for the full coefficient vectors and 13 for the initial segments through $p_{18}$. These are the ranks of the difference matrices relative to a fixed row. Thus even in this finite example the omitted coefficients cannot all be affine functions of the retained ones.

**Where a counterexample could occur.** It would require $N\ge21$ and equal bend counts of at least four. With four bends the position sets must differ even after reversal. With more bends the contributions might still cancel even at identical positions.

## Provenance and reproducibility

The bound for at most three bends follows from the first-difference tables and arm formulas. The even-cycle comparison and interval reflection use the subword expansion. The four prescribed positions use turn matrices, while the straight end uses transfer and boundary state decoding. These deductions were obtained within PMG. Priority has not been investigated.

The [verification program](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/verify_slr_prefix.py) constructs Laplacians from edges for 30 pairs of even-cycle chains at $M=6,8,10,12$ and $g=0,1,2$, the examples and every hexagonal class at $4\le N\le7$. Separate checks cover 630,625 interval reflections at $1\le m\le10$, 14,056 four-bend comparisons changing all three labels at $s\le25$, and symbolic straight step identities. Use `--max-n 20` to reproduce the [enumeration through 20 hexagons](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/slr-prefix-results.json). The [instructions](https://github.com/magin67/pmg-notes/blob/v5/checks/isomer-spectra/README.md#initial-coefficients-of-the-vertex-toponome) distinguish these checks.
