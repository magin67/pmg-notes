---
title: "Two Cycles - Separating the Lengths"
date: 2026-12-20
updated: 2026-12-20
revision: 1
translated_revision: 1
status: published
text_prepared_by: ChatGPT
lang: en
translation_key: hex-assemblies-lengths
order: 4
description: "An arithmetic proof that the list of coincidences is exhaustive for unbounded lengths."
---

This appendix supports [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Reconstruction and the First Derivative|reconstruction of the core toponome]]. All comparisons use exact numbers. The [program](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/verify_profiles.py) carries out the finite part of the proof. A [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Checking the Proof|review with a separate implementation]] subdivides the ranges differently and recomputes the error bounds.

[[ru/Преобразования и сочленения графов/Гексагональные сборки/Два цикла - разделение длин|Русский]] · [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Hexagonal Assemblies|Series guide]] · [Code and instructions](https://github.com/magin67/pmg-notes/tree/v5/checks/hex-assemblies)

## 1. Two representations

Put $R=3/2,\ x=2/3,\ y=1/3$ and $A(i,e)=x^i+ey^i/4$ for $e=\pm1$. We compare values $\Omega=R^K P$.

**Pair.** For two cycles of lengths $u+2,v+2$ with signs $e,d$ take $1\le u\le v$ and

$$
K=u+v+2,\qquad P=\frac49\left(\frac94-A(u,e)\right)\left(\frac94-A(v,d)\right)
$$

The triple of lengths $1,u+1,v+1$ with signs $1,e,d$ uses the same representation. It gives exactly the same $\Omega$, as proved in the main note. The derivative distinguishes the two realizations of a pair.

**Triple.** For the remaining three-path configurations with $1\le a\le b\le c$ and $b\ge2$ take signs $e,d,h$. If $a=1$, require $e=-1$. Put $K=a+b+c$. Dividing the expression for $B_0^*$ by $3^K$ gives

$$
\begin{aligned}
P={}&\frac94-A(a,e)-A(b,d)-A(c,h)+x^K\\
&+dh\,y^{b+c}(x^a-3/4)+eh\,y^{a+c}(x^b-3/4)\\
&+ed\,y^{a+b}(x^c-3/4)+\frac34 edh\,y^K
\end{aligned}
$$

Signs at equal lengths may be sorted. Only the type of representation and the list of lengths matter for the arithmetic lemma.

> [!info] Length separation
> **Lemma.** If two representations with different length lists give the same $\Omega$, then up to permutations they are the triples
>
> $$
> (1,2,4)\text{ with signs }(-,+,+),\qquad (2,2,3)\text{ with signs }(+,+,-)
> $$
>
> Both give $\Omega=2348/2^7$. In particular equal values never mix different pairs or a pair with a remaining triple.

## 2. How the program covers infinite ranges

Both types satisfy $1/3<P<9/4$. For a triple the lower bound follows from $a\ge1,\ b,c\ge2$ by bounding the absolute values of negative terms from above. The upper bound follows from the positive decrease from the limit proved below. For a pair $1\le P<9/4$. After exchanging the two representations if necessary, it suffices to compare

$$
R^\Delta P_1=P_2,\qquad \Delta=K_1-K_2\in\{0,1,\dots,5\}
$$

Indeed, $R^5>27/4$. We include 5 for extra margin.

A partial representation specifies a prefix of signed lengths and a lower bound $m$ on the next length. Successive lengths are nondecreasing. The limit $U$ as the remaining lengths tend to infinity is respectively

$$
\frac94,\qquad V=\frac94-A(a,e),\qquad
M=V-x^b-\frac{d(1+3e y^a)}4 y^b
$$

when zero, one or two terms have been fixed. The last case occurs only for a triple.

When only the final term of length $i$ and sign $h$ is unknown, the exact expression is $U+D x^i+E y^i$. For a pair $D=-4V/9,\ E=-hV/9$. For a triple,

$$
D=-1+x^{a+b}+ed\,y^{a+b},\qquad
E=h\left[-\frac14+e y^a(x^b-3/4)+d y^b(x^a-3/4)+\frac34 ed\,y^{a+b}\right]
$$

For a triple $-D\ge2/3,\ |E|<2/3,\ i\ge2$. For a pair $V\ge3/2$. The successive differences of limits $9/4-V$ and $V-M$ are positive and lie between $3x^i/4$ and $5x^i/4$ for the corresponding new term. Adding these bounds gives, for actual next length $j$,

$$
\frac{x^j}{5}<U-P<6x^j
$$

In particular, for $j\ge m$ the value lies in $[U-6x^m,U]$.

### The profiles recursion

1. For each pair of types and each $\Delta$ compare the intervals with factor $R^\Delta$ on the left. Disjoint intervals exclude the whole range.
2. If one side has just one length left, raise its minimum using $K_1-K_2=\Delta$. Suppose it is on the left and $l>1$ lengths remain on the right, the first being $j\ge n$. Let $s_1,s_2$ denote the sums of fixed lengths, adding 2 for a pair. Then the final left length is at least $s_2+lj+\Delta-s_1$. When the scaled limits agree, exclude the range if
   $6R^\Delta x^{s_2+ln+\Delta-s_1}<x^n/5$.
   As $j$ increases the ratio of the bounds only decreases. Interchanging sides gives the mirror case.
3. If one length remains on each side, they are $i+u,j+u$ with $u\ge0$. Take both signs even if the length repeats the preceding one. Clearing denominators and multiplying by $3^u$ gives an equation of the form
   $A3^u+B2^u+C=0$.
   Test $u$ from zero until the first nonzero growing term strictly dominates the sum of absolute values of the others. Dominance persists. If $A=B=0$, only a constant remains. For different lengths the program separately checks that the three coefficients never vanish simultaneously.
4. Otherwise choose a side with at least two lengths remaining. Split into next length exactly $m$ with every allowed sign and next length at least $m+1$. This partition is exhaustive. Reaching the safeguard of 400 at an unresolved node raises an error. The safeguard discards no cases.
5. Two infinite cases at $\Delta=0$ are excluded before branching by Sections 3 and 4. The first covers empty prefixes with both minima at least 32. The second covers one fixed term per side with equal first lengths and both next minima at least 32.

The recursion made 270,120 calls, including 143,042 comparisons of final lengths for different lists. The largest iteration count for the last parameter $u$ was 17. Up to ordering, the only pair found was the one stated in the lemma.

## 3. Large first lengths

Suppose $\Delta=0$ and the smaller of the two first lengths is $m\ge32$. For equal first lengths apply Section 4 immediately. For unequal ones compare sums of $x^i$ over lengths after dividing by $x^m$. The total error in replacing both quantities $9/4-P$ by the corresponding sums after normalization is less than $8x^{32}<1/1000$. For pairs expand the product. For triples use $y^m\le x^{2m}$ and $K\ge3m$.

**Two pairs.** Subtracting $m$ gives $(0,u)$ and $(d,u-d)$ with $1\le d\le u-d$. The gap $(1-x^d)(1-x^{u-d})$ is at least $1/9$.

**Two triples.** After shifting we have $(0,u,v)$ and $(d,e,f)$ with $1\le d\le e\le f$ and equal sums of lengths. If $v\ge f$, transfer one unit to the zero entry from $u$ when $u\ge2$ and otherwise from $v$. The power sum decreases by at least $1/9$. The resulting triple still majorizes the second, as seen from the smallest and largest entries. Convexity of $x^t$ gives the bound.

When $v<f$ we have $u>d+e$. If $d\ge2$ or $e\ge3$ the difference is at least $1/27$ since $x^v>x^f$. This leaves $d=1,\ e=1,2$. Check

$$
\left|x^u+x^v-x^{u+v-1-e}-(x+x^e-1)\right|>1/1000
$$

For $u\ge10$ the first two powers sum to at most $2x^{10}$. For $u<10,\ v\ge20$ the difference of the second and third powers is at most $x^{20}$. The remaining range is finite. The function big_minimum checks these inequalities.

**A pair and a triple.** The pair lengths $u,v$ satisfy $u+v+2=a+b+c$. If the triple starts at $m$ then $v\ge(3m-2)/2$, and the normalized sum for the pair is at most $x+x^{15}<1-1/1000$. If the pair starts at $m$ then $v-m\ge m+1$. It suffices to separate one from a sum of three positive powers of $x$. The program checks exponents $1,\ldots,25$ and substitutes zero for each power with exponent at least 26. The total error, including the second term of the pair, is at most $3x^{26}+x^{33}$. The gap still exceeds $1/1000$ after subtracting this error.

## 4. Equal first length and large second lengths

Suppose $\Delta=0$, the common first length is $a$ and both second lengths are at least 32. Two pairs with the same $K$ already have identical lengths. Two different triples can be written as

$$
(a,b,b+d+j),\quad (a,b+d,b+j),\qquad 1\le d\le j
$$

Subtract the common term $x^K$ from both triples. By the explicit formula the corrections to $9/4-A(a,e)-x^b-x^c$ in each triple have total absolute value at most $2y^b$. The difference between the two sums of final powers is $x^b(1-x^d)(1-x^j)\ge x^b/9$. Equal first signs preclude equality. With opposite first signs, equality requires

$$
\left|x^b(1-x^d)(1-x^j)-y^a/2\right|\le 4y^b
$$

Comparing a triple $(a,b,c)$ with a pair, the second length of the pair is $b+c-2$. For the triple the deviation from $9/4-A(a,e)-x^b-x^c$ is at most $2y^b+x^{2b}$ in absolute value. For the pair the deviation from its first limit is at most $5x^{2b-2}/4$. Equal first signs again preclude equality. Opposite signs require

$$
\left|x^b(1+x^j)-y^a/2\right|\le 2y^b+4x^{2b},\qquad j=c-b\ge0
$$

Dividing both bounds by $y^a/2$ leads to a single problem. With $t=b-a$ and $A=2^{b+1}3^{-t}$ we obtain

$$
|AW-1|\le40x^b,\qquad
W=(1-x^d)(1-x^j)\ \text{or}\ 1+x^j,\qquad 1/3\le A\le11
$$

Indeed, in the first case the error is at most $4A\,2^{-b}$ and $W\ge1/9$, giving $A<10$. In the second the error is at most $A(2\cdot2^{-b}+4x^b)$ and $W\ge1$, giving $A<2$. In both cases $W\le2$. We show that there are no solutions for $b\ge32$.

### 4.1. Initial upper bound

Apply [Matveev’s bound in the real case, Theorem 9.4 of Bugeaud, Mignotte and Siksek](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=16) over the rationals to products $\Gamma$ formed from $A$ by successively including zero, one or two factors of $W$. Each $\Gamma$ differs from one because its numerator is even and its denominator odd. For $j=0$ absorb the factor $1+x^j=2$ into the power of two.

For the heights of 2 and 3 we may use parameters 1 and 2. For $1\pm x^i$ with $i\ge1$ we can use $2i$ since numerator and denominator are at most $2\cdot3^i$. The absolute exponents are at most $b+2$. With at most four bases and field degree one, the theorem gives the following bound with room to spare.

$$
\log|\Gamma-1|>-10^{15}(1+\log(b+2))\prod i ,
$$

The product includes only exponents of correction factors already included. The empty product is one. For four bases the numerical constant is at most $1.4\cdot30^7\cdot4^{4.5}\cdot8=125\,411\,328\,000\,000$.

If the first omitted exponent is $i$, then $|\Gamma-1|\le40x^b+2A x^i\le60x^{\min(i,b)}$. The absolute difference between $\Gamma$ and $AW$ is at most $2A x^i$ since $d\le j$. Here we use the stronger bounds $A<10$ for two negative corrections and $A<2$ for one positive correction. For the full product the bound is $40x^b$. Put $M=10^{16}(1+\log(b+2))$. Since $\log(3/2)>0.4$, successive application with two corrections yields

$$
\min(d,b)<M,\qquad \min(j,b)<Md,\qquad b<Mdj
$$

If $b<M$ then $b<M^4$ immediately. Otherwise $d<M$. If $b<Md$ we have $b<M^2$. In the remaining case $j<Md<M^2$, so $b<Mdj<M^4$. One correction gives $b<M^2$ and no corrections give $b<M$. At $b=10^{80}$ already $M^4<b$, and $b/M^4$ increases on this range. Thus $b<10^{80}$.

### 4.2. Reduction to small exponents

Put $\alpha=\log_3 2$. Each chosen product satisfies

$$
\log_3\Gamma=B\alpha-t+\beta,
$$

where $B=b+1$ or $b+2$, and $\beta$ is the sum of logarithms of included correction factors. For $d=1$ the logarithm of $1-x$ is $-1$ and is absorbed into the integer part.

The function reduce_large obtains three reduced fractions $p_i/q_i$ satisfying $|q_i\alpha-p_i|<1/q_i$ with

$$
10^{82}\le q_0<10^{86},\quad
10^{105}\le q_1<10^{109},\quad
10^{140}\le q_2<10^{144}
$$

Continued fraction division on an approximation produces the fractions. The program then verifies the required inequality with the error included. For integral $\beta$ we have $|B\alpha-t+\beta|>1/(2q_0)$ since $0<B<q_0/2$ and $\gcd(p_0,q_0)=1$. Otherwise use distance to the nearest integer

$$
\|q_i\beta\|\le B/q_i+q_i|\log_3\Gamma|
$$

Suppose $b\ge1000$. If the exponent of the first omitted correction and $b$ are both at least $r$, the bound in Section 4.1 gives $|\log_3\Gamma|\le120x^r$ for the values $r\ge520$ used below. For the complete product use $r=1000$.

1. Apply $q_0$ without corrections. Since $120q_0x^{520}<1/2$, we get $d<520$ or, in the plus case, $j<520$.
2. For all $\beta=\log_3(1-x^d)$ with $2\le d<520$ and $\beta=\log_3(1+x^j)$ with $1\le j<520$ we verified $\|q_1\beta\|>10^{-10}$. If $j\ge700$ for the second negative correction, the right side would be less than $2\cdot10^{-11}$. Hence $j<700$. This entirely excludes the plus case. Integral corrections use the bound for $q_0$.
3. For $1\le d<520,\ d\le j<700$ we verified $\|q_2(\log_3(1-x^d)+\log_3(1-x^j))\|>10^{-10}$ except at $(1,1)$ where the sum is integral. For the full product the right side is again less than $2\cdot10^{-11}$, a contradiction.

**Error control.** The program uses integers scaled by $S=10^{400}$. For $1/3\le z\le3$ it computes the series $\log z=2\sum_{k\ge0}w^{2k+1}/(2k+1)$ with $w=(z-1)/(z+1)$ and $|w|\le1/2$. For $z<1$ first take the reciprocal. The tail after 750 terms is less than $1/S$. The rounding error in $w$ is less than one scale unit and in $w^2$ less than two. The errors in odd powers satisfy $E_{k+1}\le E_k/4+3$, hence $E_k\le4$. Including divisions and doubling gives an error below $10^4/S$ for the natural logarithm. Since $\log 3>1$, the base-three logarithm uses the conservative bound $10^5/S$. For a sum of two logarithms the distance check subtracts $2q_i10^5/S$.

### 4.3. Finite remainder

It remains to consider $32\le b<1000$. The function reduce_small checks all $0\le t\le b$ with $1/3\le A\le11$. Replace correction exponents at least $b$ by infinity, setting the corresponding power of $x$ to zero. The error is at most $22x^b$. The enlarged tolerance $70x^b$ therefore suffices for exclusion. For fixed $d$ the expression with two negative corrections increases with $j$, and its minimum at $j=d$ increases with $d$. Binary search finds the first term at or above the lower tolerance bound. If it exceeds the upper bound there is no suitable term. For one positive correction the sequence decreases. All comparisons clear denominators.

The check covered 3,081 pairs $(b,t)$. None fell within the enlarged tolerance. This completes separation for large second lengths and, with Sections 2 and 3, proves the lemma.

## Reproduction

```powershell
python -B verify_profiles.py
```

The program uses only the standard library and runs offline. Keep assertions enabled. Its summary gives denominator sizes, lower bounds on distances, the number of finite checks and the only different length lists yielding equal values. Integer bounds control all logarithms used by the program.
