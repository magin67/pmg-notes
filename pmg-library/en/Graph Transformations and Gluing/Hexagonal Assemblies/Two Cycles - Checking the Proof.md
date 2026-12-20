---
title: "Two Cycles - Checking the Proof"
date: 2026-12-20
updated: 2026-12-20
revision: 1
translated_revision: 1
status: published
text_prepared_by: ChatGPT
lang: en
translation_key: hex-assemblies-audit
order: 5
description: "A second calculation of logarithmic bounds and a formula for the derivative based on shortening paths."
---

This review checks the [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Reconstruction and the First Derivative|theorem for two independent cycles]] and its [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Separating the Lengths|arithmetic appendix]]. At known cycle rank two, the degree, value and first derivative of the assembly’s vector toponome recover the vector toponome of the core graph $H$. The assembly is $G$ and the evaluation point is $t=-1$.

[[ru/Преобразования и сочленения графов/Гексагональные сборки/Два цикла - проверка доказательства|Русский]] · [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Hexagonal Assemblies|Series guide]] · [Code and instructions](https://github.com/magin67/pmg-notes/tree/v5/checks/hex-assemblies)

> [!info] Conclusion
> **Review outcome.** No error invalidating the proof was found. A separate implementation reproduced the sole exception in the arithmetic lemma. A calculation with boundary partitions confirmed that the first derivative resolves both this exception and the coincidence between two rings and three paths. The result places no upper bound on lengths.

> [!note] Scope of independence
> Both implementations were prepared with ChatGPT in the same project. The [new program](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/audit_bicyclic.py) imports neither the original algorithm nor its tests. The derivative formulas were derived afresh. The two implementations differ in the partition of infinite ranges, the cutoff for final lengths, the logarithm series and the thresholds in the Diophantine reduction. They share the original formulation, normalization and use of Matveev’s theorem. This is an internal review with a separate implementation. There has been no external review or formal proof verification.

## What was checked

In the model with a simple connected $H$, hexagons have unit edges and the seams of each hexagon are vertex-disjoint. There are no additional contacts. Twisted closures are allowed. Put

$$
N=|V(H)|,\quad s=|E(H)|=N+1,\quad
m=|E(G)|=5N-1,\quad N=(\deg F_G+3)/4
$$

It suffices to compare

$$
B=-F_G(-1),\qquad C=mB-F'_G(-1),\qquad \Omega=B/2^s
$$

For fixed size, comparing $(B,C)$ is equivalent to comparing the value and first derivative. Each bridge of $H$ multiplies $B$ by two beyond the product for the parts and adds $1/2$ to the sum of their ratios $C/B$. This follows from the full [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Recovering the Toponome of the Core Graph|gluing rule]] modulo $(1+t)^2$. The remaining computations can be performed on cyclic components.

After pruning leaves two vertices have degree three. Suppressing degree-two vertices leaves either two loops joined by an edge or three parallel edges. Computing $F_H$ requires the two ring lengths in the first case and the three path lengths in the second. Subtract their sum from $s$ to obtain the total bridge count.

## Arithmetic argument

Retain the notation $x=2/3$, $y=1/3$ and $R=3/2$. We use two [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Separating the Lengths|explicit formulas]] for $\Omega=R^K P$.

- A pair $(u,v)$ represents rings of lengths $u+2,v+2$ or three paths $(1,u+1,v+1)$ with positive sign on the first path. Here $K=u+v+2$.
- A triple $(a,b,c)$ has $K=a+b+c$. If $a=1$, the first path must have negative sign. Always $b\ge2$.

Lengths are sorted within each representation. Signs at equal lengths may be permuted. We check coincidences between different length lists, including comparisons of pairs with triples. Distinguishing the two realizations of one pair will require $C$.

### Intervals for prefixes

Let $U$ be the limit of $P$ as all unspecified lengths tend to infinity and let $j$ be the actual next length. The new program uses a tighter estimate.

$$
\frac12 x^j\le U-P<4x^j
$$

> [!note]- Checking the inequality
> **Proof.** The first decrease from the limit is $x^j+e y^j/4$, between $7/8$ and $9/8$ in units of $x^j$. The second decrease for a triple obeys the same bounds because $j\ge2$ and $|1+3e y^a|\le2$. For a pair the last decrease multiplies the first expression by $4V/9\in[2/3,1)$, where $V$ is the limit after the first length.
>
> For the last length of a triple write $P=U+D x^j+E y^j$. The explicit expression gives $2/3\le-D\le1$ and $|E|<2/3$. Since $y^j/x^j=2^{-j}\le1/4$, the decrease lies between $x^j/2$ and $7x^j/6$. There are at most three decreases and later lengths are at least the first unknown length. $\square$

The initial bound $1/3<P<9/4$ holds. For a triple, subtract from $9/4$ the quantities $3/4$, twice $17/36$ and $(3/4)(2/27+1/81+1/243)$. The remainder exceeds $1/3$. After exchanging records we therefore need only $0\le\Delta=K_1-K_2\le4$ since $R^5>27/4$. The original check also included $\Delta=5$ for extra margin.

### A second partition of the infinite range

The original algorithm chooses which list to refine next. At level $j$ of the new check **both lists** specify how many times length $j$ occurs, from zero to one less than the number of open slots. The last slot stays variable. It may repeat the preceding length. This covers all ordered lists including repetitions. At level 1 a triple allows only an empty choice or one occurrence with a minus sign.

Let $r_1,r_2$ be the remaining counts and $D$ the required difference of their sums from the constraint on $K$. If only one length remains on the left and the actual next length on the right is $i\ge j$, the last left length is at least $D+r_2 i$. When the scaled limits agree we can discard the region if

$$
D+(r_2-1)j-\Delta\ge6
$$

Indeed, the ratio of the upper bound on the left decrease to the lower bound on the right is at most $8x^6<1$ and decreases further as $i$ grows. For the other side reverse the signs of $D,\Delta$. With different limits discard the region only if the intervals are disjoint. For a lower bound $m$ on the next length use $[U-4x^m,U]$, with the factor $R^\Delta$ on the left. For a single remaining length its minimum accounts for both the last fixed length and the sum difference. Two regions at $\Delta=0$ are handled separately below.

When just one length remains on each side, write them as $i+v,j+v$ with $v\ge0$. Set $Z=4\Omega 2^K$. For a pair this is the product of two numbers $3^l-2^l-e$ for the actual ring lengths $l$. For a triple it is the integer $4B_\Theta$. The formulas give

$$
Z_1-2^\Delta Z_2=A3^v+B_1 2^v+C_1
$$

Three direct integer evaluations at $v=0,1,2$ determine the coefficients. For $A\ne0$ equality requires $(3/2)^v\le (|B_1|+|C_1|)/|A|$. If the integer part of the right side has $k$ binary digits, it suffices to check $v<2k$, since $(3/2)^2>2$. If $A=0$ and $B_1\ne0$, bound $2^v$ similarly. For $A=B_1=0$ the check verifies $C_1\ne0$ for different lengths.

The check examined 165,333 states including 91,829 comparisons with two final variables for distinct lists. The highest level reached was 40. Every terminal comparison needed only $v<20$. These are **outputs** of the exhaustive partition. Level 40 was never imposed as a length bound. Reaching the safeguard of 500 raises an error and prevents a successful conclusion.

### Unequal first lengths of at least 32

At $\Delta=0$ let the smaller first length be $m_0\ge32$. If the first lengths agree, go directly to the next section since both second lengths are also at least 32. Otherwise subtract $m_0$ from every length. Replace $(9/4-P)/x^{m_0}$ by the sum of $x^i$ over shifted lengths $i$. By the two formulas the combined error is below $8x^{32}$. Before division, each signed term linear in $y$ is bounded by $x^{2m_0}/4$. The product term for a pair is at most $(4/9)(9/8)^2 x^{2m_0}$. For a triple there remain $x^K\le x^{3m_0}$, three terms of magnitude at most $(3/4)y^{2m_0}$ and one at most $(3/4)y^{3m_0}$. For each representation $4x^{2m_0}$ suffices.

Replace each shifted exponent $i\ge30$ by a marker 30 contributing zero to the power sum. A necessary condition for coincidence is that the two truncated sums differ in absolute value by less than

$$
8x^{32}+6x^{30}<1/1000
$$

The minimum shift is zero on the left and at least one on the right. For either list a marker 30 allows the sum of exponents only to increase from the recorded value. It places no upper bound. For matching types the shifted sums of exponents must agree. For different types the sum for the pair minus the sum for the triple equals $m_0-2\ge30$.

The function **large_first** compares power sums on a common grid with denominator $3^{30}$. It found 78 close comparisons between triples and 4 between a pair and a triple. In all 78 the smaller exponent sum cannot increase. In all four mixed cases the pair sum cannot increase and the difference is below 30. No two pairs came close.

### Common first length and second lengths of at least 32

Suppose $\Delta=0$. With a common first length $a$ two pairs have identical lists. Exactly two cases remain. In each row, after subtracting the common term $9/4$ and separating the first lengths, the magnitude of the leading difference is $x^b W$ with the stated error. Here $b\ge32$ is the smaller second length.

| Lists | Condition | $W$ | Error |
|---|---|---|---|
| $(a,b,b+d+j)$ and $(a,b+d,b+j)$ | $1\le d\le j$ | $(1-x^d)(1-x^j)$ | $4y^b$ |
| $(a,b,b+j)$ and $(a,2b+j-2)$ | $j\ge0$ | $1+x^j$ | $2y^b+4x^{2b}$ |

In the first row $x^K$ cancels. In a triple the two remaining linear sign terms contribute at most $y^b/2$, and the mixed and cubic terms together at most $(3/4)(2y^a+y^b+y^{a+b})y^b$. The second row also accounts for $x^K\le x^{2b}$ and a decrease in the pair of at most $(5/4)x^{2b-2}$. In both cases the error is smaller than the main term for $b\ge32$.

Equal first signs preclude equality. For opposite signs the first terms differ by $y^a/2$ in absolute value. Write $t=b-a$ and set $A=2^{b+1}3^{-t}$. After dividing by $y^a/2$ we need

$$
|AW-1|\le40x^b,\qquad 1/3\le A\le11
$$

Retain the stronger bounds here. For two triples the original right side is $4A\,2^{-b}$ and $W\ge1/9$, giving $A<10$. For a triple and a pair it is $A(2\cdot2^{-b}+4x^b)$ and $W\ge1$, giving $A<2$. The lower bound follows from $W\le2$.

### Why the upper bound on $b$ is finite

Start $\Gamma$ with $A$, then include factors of $W$ in increasing order of exponents. For $j=0$ absorb $1+x^j=2$ into the power of two immediately. Each partial product has even numerator and odd denominator. Therefore $\Gamma\ne1$ even if both exponents coincide.

If $i$ is the first omitted exponent, then

$$
|\Gamma-1|\le40x^b+2A x^i\le60x^{\min(i,b)}
$$

This uses $A<10$. Substituting $A\le11$ in the same line would give the constant 62. The full product needs only $40x^b$.

[Theorem 9.4 of Bugeaud, Mignotte and Siksek, real case](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=16) gives the required consequence of [Matveev’s theorem](https://doi.org/10.1070/IM2000v064n06ABEH000314). The field has degree one, there are at most four bases and the absolute exponents are at most $b+2$. Modified heights 1 and 2 suffice for two and three. For positive rational $1\pm x^i$ with $i\ge1$ use $2i$ since $\log(2\cdot3^i)\le i\log6<2i$. The coefficient of $(1+\log(b+2))\prod i$ over corrections already included is at most

$$
1.4\cdot30^7\cdot4^{4.5}\cdot8
=125\,411\,328\,000\,000<10^{15}
$$

Compare the lower bound on $\log|\Gamma-1|$ with the upper bound using $\log(3/2)>0.4$. With $M=10^{16}(1+\log(b+2))$ we obtain successively

$$
\min(d,b)<M,\qquad \min(j,b)<Md,\qquad b<Mdj
$$

If $b<M$ we are done. Otherwise $d<M$. If $b<Md$ then $b<M^2$. Otherwise $j<Md<M^2$ and hence $b<M^4$. With one correction $b<M^2$ suffices and with no corrections $b<M$ suffices. At $b=10^{80}$ we have $1+\log(b+2)<246$ and $M^4<b$. Beyond this point $b/M^4$ increases since its logarithmic derivative is $1/b-4/((b+2)(1+\log(b+2)))>0$. Consequently $b<10^{80}$.

### Independent reduction to $b<960$

Put $\alpha=\log_3 2$. Then $\log_3\Gamma=B'\alpha-t+\beta$ with $B'=b+1$ or $b+2$, and $\beta$ collects logarithms of included corrections. If $\min(i,b)\ge r\ge530$ we have $|\log_3\Gamma|\le120x^r$ by $|\log(1+z)|\le2|z|$ for $|z|\le1/2$. For the full product take $r=b$.

The function **certificate** looks for three fractions $p_k/q_k$ by approximating the midpoint of the interval for $\alpha$ with denominator limits $10^{87},10^{108},10^{146}$. It accepts a fraction only after checking coprimality and $q_k|q_k\alpha-p_k|<1$ throughout the interval.

Suppose $b\ge960$.

1. For integral $\beta$ the distance from $B'p_0/q_0$ to the nearest integer is at least $1/q_0$ since $0<B'<q_0/2$. Hence $|\log_3\Gamma|>1/(2q_0)$. The check confirms $120q_0x^{530}<1/2$. Applying this bound before any corrections shows that a first correction is necessary and its exponent is below 530. The integral logarithm at $d=1$ and the case $(d,j)=(1,1)$ use the same estimate after including the relevant corrections.
2. For other corrections use $\|q_k\beta\|\le B'/q_k+q_k|\log_3\Gamma|$, where double bars denote distance to the nearest integer. For $k=1$ and $r=730$ each term on the right is below $10^{-11}$. For $\beta=\log_3(1-x^d)$ with $2\le d<530$ and $\beta=\log_3(1+x^j)$ with $1\le j<530$ the lower bound on the left rounded down is $6\,321\,596\cdot10^{-10}$. The plus case is excluded. Two negative corrections must satisfy $j<730$.
3. For $k=2$ and $r=960$ the check covers all sums $\log_3(1-x^d)+\log_3(1-x^j)$ for $1\le d<530$ and $d\le j<730$ except $(1,1)$. The lower bound rounded down is $16\,669\cdot10^{-10}$. The right side is below $2\cdot10^{-11}$, a contradiction.

> [!note]- Logarithm error bounds
> The scale is $S=2^{1500}$. For $1\le z\le3$ put $w=1-1/z$, so $0\le w\le2/3$ and $\log z=\sum_{k\ge1}w^k/k$. For $z<1$ first take the reciprocal. Compute $t_0=S$ and $t_k=\lfloor t_{k-1}w\rfloor$. Induction gives $0\le Sw^k-t_k<3$. Summing the integer parts of $t_k/k$ up to index $n$ underestimates the sum by less than $4n$ units. The tail in the same units is at most $3(t_n+3)/(n+1)$. This yields two-sided bounds at any stopping point, including 2,700 terms. Division by the interval for $\log3$ rounds outwards. For distance to an integer, take the smaller distance from the interval endpoints to the respective ends of a single unit cell. If an integer lies within the interval the test cannot return a positive result.

### Finite check

The function **small_second** checks $32\le b<1000$, overlapping the range from 960 to 999. It enumerates $0\le t\le b$ satisfying $1/3\le A\le11$. Exponents of at least 1,000 are replaced by infinity. The error in $AW$ is at most $22x^{1000}\le22x^b$, so tolerance $70x^b$ suffices.

All powers use a grid of spacing $3^{-1000}$. For one positive correction the check searches for an intersection with a sorted list of values. For two negative corrections and fixed $d$ the only possible interval is

$$
(1-x^d)^2\le W\le1-x^d
$$

For each $d$ whose interval intersects the tolerance range, the program directly checks all remaining $j\ge d$ including infinity. It tested 3,081 pairs $(b,t)$. The first step admitted 2,347 triples $(b,t,d)$. No final matches remained. This completes the separate verification of the arithmetic lemma.

## A second check of the graph formulas

The original proof sums over four states of each path. Here we retain **partitions of four boundary labels** by forest component. This gives an expression for $C$ in terms of values of $B$ on shorter paths.

### A strip with rungs

A path of length $k$ has $k$ seams. The two side lengths between consecutive seams are $(1,3),(2,2)$ or $(3,1)$. Suppressing two degree-two vertices leaves two longitudinal edges in every case. Deleting an edge on a side longer than one leaves a bridge. Thus the deletion sum requires separate consideration only of seams, unit short sides and the six free junction edges.

Order the labels as two left ends followed by two right ends of the strip. There are 15 partitions. Their weights are sums of $(-1)^{|E'|}$ over forests inducing the partition. An edge can be skipped or selected with weight $-1$ by joining two distinct parts. Joining within one part would create a cycle and is forbidden. When a vertex becomes internal its label is dropped.

The initial state without a rung is $V_0=[0101]$. The left and right pairs of labels refer to the same two vertices. Adding a seam gives $V_1=[0101]-[0000]$. The transition $T$ adds a new right pair, two longitudinal edges and a seam, then forgets the old right pair. Thus $V_k=T^{k-1}V_1$ for $k\ge1$.

The operator $P_*$ adds a pendant edge at each of the four labels and moves the label to its free end. Put $W_k=P_* V_k$. Identifying two such ends is allowed only for distinct components. This subdivides each free junction edge once. Six subdivisions preserve the sign. A negative path sign swaps the two right labels. For a ring connect left to right labels according to the sign. The last gap has side lengths $2,2$.

To delete a free junction edge omit the corresponding pendant edges of the adjacent strips, forget their labels and join the rest. Five subdivisions remain, reversing the sign. Closing a ring or assembling three strips is linear in each vector.

### Why a finite check proves identities for all lengths

Set $\chi(z)=(z-1)(z-2)(z-3)$. The function **transfer_identities** verifies the following on each of the 15 basis vectors.

$$
T\chi(T)=0,\qquad P_*\chi(T)=0
$$

Thus $V_k$ satisfies the recurrence with polynomial $\chi$ starting at $k=2$, and $W_k$ starting at $k=1$. The program also checks $W_3-6W_2+11W_1-6W_0=0$. The recurrence for $W_k$ therefore starts at $k=0$. Length zero serves as an auxiliary value of the formula.

| Operation | Contribution and justification |
|---|---|
| Delete a seam | The result is $W_{k-1}$. Suppress one vertex on each longitudinal line. For $k=1$ the initial identification $[0101]$ with boundary edges added remains. |
| Delete a short side between seams $p$ and $p+1$ | Let $k=p+q$ and let $L_*$ be the transition without that longitudinal edge. Then $P_*T^{q-1}L_*V_p=W_k-3W_{k-1}+2W_{k-2}$. Both sides of the strip were checked for $1\le p,q\le4$. From 2 onwards the order-three recurrence applies in each variable. |
| Omit one boundary edge of the strip | The vector on the remaining three labels equals $3^{k-1}S_1$. This was checked for $k=1,2,3,4$ at all four positions, followed by the recurrence. Symmetry of $S_1$ under every permutation was checked separately, so this vector is independent of the path sign. |

Write $u_k(e)=3^k-2^k-e$ and take $b=B_0^*$ from the [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Reconstruction and the First Derivative|three-path formula]]. As functions of any one length, $u_k$ and $b$ are linear combinations of $1,2^k,3^k$. Thus it suffices to compare the closure and the right side at $k=0,1,2$ in each variable. Both ring signs and $8\cdot3^3=216$ three-path cases were checked. Here $B$ is the negative of the forest sum.

For an omitted free edge between paths $j,k$ the result is $3^{a_j+a_k-2}u_{a_i+1}(e_i)$ where $i$ is the third path. The check covered $6\cdot8\cdot3=144$ values accounting for the sign of five subdivisions. Again the recurrence makes three values of the third path length sufficient.

With $L=a_1+a_2+a_3$ write $b_{-i}$ and $b_{-2i}$ for the same expression for $b$ with length $a_i$ reduced by one and two, respectively. If $l_i$ counts internal short sides on the path, the block without bridges satisfies

$$
\boxed{\begin{aligned}
C_0^*={}&\sum_i a_i b_{-i}
+2\sum_i 3^{L-a_i-2}u_{a_i+1}(e_i)\\
&+\sum_{i:\,a_i\ge2}l_i(b-3b_{-i}+2b_{-2i})
\end{aligned}}
$$

For a ring of length $a$ choose the closing gap away from the deleted side. Deleting a short side contributes $u_a-3u_{a-1}+2u_{a-2}=2\cdot3^{a-2}$. This gives $C_a=a u_{a-1}+2l\,3^{a-2}$ as in the original formula.

## How the first derivative resolves both coincidences

### Two rings and three paths

Let $a,b\ge3$ be ring lengths, $X=u_a(e)$, $Y=u_b(d)$, $X'=u_{a-1}(e)$ and $Y'=u_{b-1}(d)$. Primes here denote shortening. Write the three-path value with signs $(+,e,d)$ as $b_\Theta$. The formula for $B_0^*$ gives

$$
2b_\Theta(1,a-1,b-1)=XY,\qquad Z=b_\Theta(0,a-1,b-1)
$$

The first equality holds also for the auxiliary values $a,b\ge1$ by substitution of the expression in powers of two and three. It therefore applies after shortening once or twice, including when a length-two path becomes a formal path of length zero.

Within a pair the product $XY$ distinguishes signs up to permutations of equal lengths. The extreme products use equal signs. The absolute difference of the middle two is $2|(3^a-2^a)-(3^b-2^b)|$.

For $h=s-a-b<1$ two rings joined by a path are impossible. Otherwise compare using

$$
D_*=(C-hB/2)/2^h-aX'Y-bXY'
$$

For two rings $D_*$ is divisible by three. Three paths have $h+1$ bridges, whence $(C-hB/2)/2^h=XY/2+2C_0^*$. By the shortening formula the contributions of internal bends to $D_*$ are multiples of three, namely $2\cdot3^{a-2}Y$ or $2\cdot3^{b-2}X$. This uses $X-3X'+2u_{a-2}(e)=2\cdot3^{a-2}$ and the analogous identity for $Y$. Free-edge contributions are also divisible by three since two adjacent paths have total length at least three. Seams on the long paths have multipliers $a-1$ and $b-1$, and the seam of the length-one path contributes $Z$ to $C_0^*$. Consequently,

$$
2D_*\equiv XY+4Z-2(X'Y+XY')\pmod3
$$

In the explicit expression for $4Z$ the terms with positive powers of three drop out. This leaves $(2^{a-1}+e)(2^{b-1}+d)\equiv X'Y'$. Hence

$$
2D_*\equiv(X+X')(Y+Y')\equiv ed\ne0\pmod3
$$

This distinguishes the types. The function **separation** also checks the original full identity with coefficient 185. After cancellation of the linear factors $a,b$ both sides satisfy the same recurrence in each variable.

### Two triples with distinct length lists

After identifying the two realizations of a pair the arithmetic check found exactly one coincidence of distinct lists. Both triples have $B_0^*$ equal to 2,348.

| Lengths | Signs | $C_0^*$ at zero bends | Increments by path | Number of values |
|---|---|---:|---|---:|
| $(1,2,4)$ | $(-,+,+)$ | 8082 | $0,714,594$ | 8 |
| $(2,2,3)$ | $(+,+,-)$ | 7650 | $726,726,630$ | 9 |

Enumerating $0\le l_i<a_i$ gives closest values 8,796 and 8,910. The minimum gap is **114**. With a fixed bridge count $h$ the distance between these enlarged sets is multiplied by $2^h$. Restrictions on actual attachment sites cannot create an intersection.

## Reproduction and limits of the check

Run in the series code directory with Python 3.10 or later and optimization disabled.

```powershell
python -B audit_bicyclic.py
python -B audit_bicyclic_compare.py
python -B verify_profiles.py
python -B verify_bicyclic.py
```

The first three commands use the standard library. The last requires SymPy and NetworkX.

- The [standalone check](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/audit_bicyclic.py) proves identities by recurrence and handles the arithmetic ranges. Coverage for lengths 1 to 7 was also checked against direct enumeration. This gives 105 pairs and 442 triples under the sign and ordering conventions.
- The [comparison of implementations](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/audit_bicyclic_compare.py) separately imports the original code. For $\log_3 2$ and all 1,218 correction logarithms the new intervals lie within the original error estimates. For the original denominators of 83, 106 and 141 digits the lower distance bounds $2\,638\,354\cdot10^{-10}$ and $5\,797\cdot10^{-10}$ are confirmed. The base values and every increment in the three-path formula agree for 432 length and sign patterns.
- The original [separation check](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/verify_profiles.py) and [graph check](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/verify_bicyclic.py) were reproduced. The former gave 270,120 calls and the same exception. The latter confirmed symbolic identities and direct computations on four control assemblies and 236 other assemblies.

Computation remains essential. The review covers only cycle rank two within the stated model. Priority, external review and sufficiency of derivatives for three independent cycles lie outside its scope.
