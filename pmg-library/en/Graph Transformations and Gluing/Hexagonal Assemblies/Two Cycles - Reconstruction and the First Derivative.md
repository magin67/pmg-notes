---
title: "Two Cycles - Reconstruction and the First Derivative"
date: 2026-12-20
updated: 2026-12-20
revision: 1
translated_revision: 1
status: published
text_prepared_by: ChatGPT
lang: en
translation_key: hex-assemblies-two-cycles
order: 3
description: "Two rings joined by a path and three paths between two junctions. Derivation of the formulas and resolution of two ambiguities."
---

**Problem.** The core graph $H$ has two independent cycles. Given just the vector toponome $F_G$ of its assembly, recover the vector toponome $F_H$ of the core graph. Even the graph type and the seam positions are unknown.

[[ru/Преобразования и сочленения графов/Гексагональные сборки/Два цикла - восстановление и первая производная|Русский]] · [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Hexagonal Assemblies|Series guide]] · [Code and instructions](https://github.com/magin67/pmg-notes/tree/v5/checks/hex-assemblies)

> [!info] A computer-assisted result
> **Theorem.** In the model below three integers suffice.
>
> $$
> \deg F_G,\qquad F_G(-1),\qquad F'_G(-1)
> $$
>
> They determine the type of the cyclic part of $H$, its cycle or path lengths and the total number of bridges. This yields $F_H$ and $\tau(H)$. Recovery of $H$ itself is not claimed. For instance, the attachment sites of trees are irrelevant to computing $F_H$.

The proof combines a combinatorial argument with [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Separating the Lengths|arithmetic separation of lengths]]. The latter uses Matveev’s theorem and finite checks with integers and rationals. An [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Checking the Proof|internal review with a separate implementation]] confirmed both parts. There has been no external review. [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Direct and Inverse Problems in the Literature|Priority]] is assessed separately.

## 1. Model and answer

All graphs are finite. The graph $H$ is simple and connected. Each vertex corresponds to a hexagon $C_6$. Each edge identifies two hexagon sides using either endpoint correspondence. The shared edge retains unit weight. Seams on each hexagon are pairwise vertex-disjoint. There are no additional identifications or edges between cores. Abstract assemblies, including twisted ones, are allowed. All conductances are one. The vector toponome $F_X(t)$ counts all forests by the number of edges, including the empty forest.

Write $N=|V(H)|$, $s=|E(H)|$, $n=|V(G)|$ and $m=|E(G)|$. Then

$$
s=N+1,\qquad n=6N-2s=4N-2,\qquad m=6N-s=5N-1
$$

Hence $N=(\deg F_G+3)/4$, with $[t]F_G=5N-1$ as a check. These are necessary conditions. The input is assumed to belong to the class.

Prune leaves of $H$ until the minimum degree is two. Exactly two degree-three vertices remain, since the total excess over degree two is two. Suppressing intermediate degree-two vertices gives either two loops joined by an edge or three parallel edges.

**Two cycles joined by a path, type D.** Write $a,b\ge3$ for the cycle lengths. The bridge count $h=s-a-b\ge1$ includes the connecting path and all pendant branches. With $U_i=(1+t)^i-t^i$ we have

$$
F_H(t)=(1+t)^h U_a U_b,\qquad \tau(H)=ab
$$

**Three paths, type $\Theta$.** There are three simple cycles, one for each pair of paths. Any two form a basis of the cycle space over $\mathbb F_2$ and the third is their symmetric difference. Thus two cycles are independent.

Let $1\le a\le b\le c$, $b\ge2$ and $L=a+b+c$. Then $h=s-L\ge0$. No two paths may be selected in full together. Inclusion-exclusion gives

$$
\begin{aligned}
F_H(t)=(1+t)^h\big[&(1+t)^L-t^{a+b}(1+t)^c-t^{a+c}(1+t)^b\\
 &-t^{b+c}(1+t)^a+2t^L\big],\\
\tau(H)&=ab+ac+bc
\end{aligned}
$$

## 2. Two numbers from the toponome

For a connected graph $X$ put $B(X)=(-1)^{|V(X)|-1}F_X(-1)$. For the assembly $G$ use

$$
B=-F_G(-1),\qquad C=mB-F'_G(-1)=\sum_{f\in E(G)}B(G-f),\qquad \Omega=B/2^s
$$

Every edge lies on a cycle. The identity for $C$ counts each forest once per edge it omits. A bridge implies $F(-1)=0$. Subdividing one edge once changes the sign of $F(-1)$ while preserving $B$. This follows by summing weights of full and incomplete selections of two edges in series at $t=-1$.

### Bridge rule for the core graph

Glue two assemblies $X,Y$ along a common edge $e$ whose ends have degree two on both sides before gluing. Deleting $e$ creates a bridge in each part. Hence in $X-e$ the sums of forest weights connecting and separating the ends of $e$ are $F_X(-1)$ and $-F_X(-1)$, respectively. Indeed, separating forests contribute $F_{X/e}(-1)$ and $F_X(-1)=-F_{X/e}(-1)$. The same holds for $Y$.

With the shared edge absent, the ends cannot be connected on both sides. With it present, both sides must separate the ends. Each group contributes $-F_X(-1)F_Y(-1)$. For the result $Z$ this gives

$$
B_Z=2B_XB_Y,\qquad
C_Z=2C_XB_Y+2B_XC_Y+B_XB_Y
$$

For the second identity, deleting the seam itself contributes $B_XB_Y$. When another edge of one part is deleted, the first identity applies if the edge is disjoint from the seam. For an adjacent edge the remaining edge at the other end of the seam on that side becomes a bridge, so the contribution vanishes both before and after gluing. Each part is a union of cycles before gluing.

A hexagon has $B=1,\ C=0$. Each bridge of the core graph multiplies $B$ by two and adds $1/2$ to $C/B$ beyond the contributions of its parts. Cutting all bridges of $H$ leaves individual rings or a three-path block and possibly isolated hexagons.

## 3. One ring and type D

For a ring of length $a$ the sign $e=1$ indicates two circuits after deleting all seams, while $e=-1$ indicates one. Set $u_a(e)=3^a-2^a-e$. In the ring without attachments let $l$ cores have side lengths $1,3$ between the seams, with the remaining cores having lengths $2,2$.

$$
B_a=u_a(e),\qquad C_a=a\,u_{a-1}(e)+2l\,3^{a-2}
$$

> [!note]- Deriving the ring formulas
> **Derivation.** Fix $r$ selected rungs, contract them and delete the others. If $r=0$, the contribution is $e$ to $F(-1)$. For $r\ge1$ we obtain a subdivided cycle with doubled edges. The cases $r=1,2$ give two loops or four parallel edges. An even number of degree-two vertices was removed. Including the factor $(-1)^r$ for selected seams, the contribution is $1-2^r$. Summing gives $-B_a=e+2^a-3^a$.
>
> Deleting one seam leaves $a-1$ positions in the sum and keeps the closure sign. Deleting an edge on a side longer than one leaves a bridge. When the only edge on a short side is deleted, both neighbouring seams must be selected or a bridge appears in that group. One doubled edge becomes single. The contribution to $B$ is $2^{r-1}$. Summing over the other $a-2$ positions gives $2\cdot3^{a-2}$. $\square$

For one cycle with trees we again obtain $B=2^{s-a}u_a(e)$ and

$$
a=\operatorname{round}\big(\log_{3/2}(1+\Omega)\big)
$$

For type D with signs $e,d$ and $h$ bridges let $u=u_a(e),\ v=u_b(d)$. Then

$$
\begin{aligned}
B&=2^h uv,\\
C&=\frac{hB}{2}+2^h\big[
a\,u_{a-1}(e)v+b\,u_{b-1}(d)u+
2l_a3^{a-2}v+2l_b3^{b-2}u\big]
\end{aligned}
$$

We may enlarge the ranges to $1\le l_a\le a$ and $1\le l_b\le b$. At least one bend provides an attachment site for the connecting path. When pendant branches are removed a three-seam core becomes a core with sides $1,3$.

## 4. Three paths

Denote the two junction hexagons by $A,B_0$. Number the three seams on each in path order $1,2,3$, choosing a traversal direction separately for each hexagon. At the end seam of path $i$, end 0 faces the preceding seam and end 1 faces the next. In each junction three free edges connect $(i,1)$ to $(i+1,0)$ cyclically.

Removing the seams along a path leaves side lines connecting the two initial ends to the two final ends. The sign $e_i=1$ means that numbering is preserved and $-1$ that the ends are exchanged. All eight sign patterns can be enumerated. Each sign refers to a path. Cycle signs are a separate convention.

For lengths $a_i$ set $p_i=3^{a_i}$ and $x_i=2^{a_i}$. In a sum over $i$, write $j,k$ for the remaining paths. Without attachments,

$$
\begin{aligned}
4B_0^*&=9p_1p_2p_3+4x_1x_2x_3+3e_1e_2e_3\\
&\quad-\sum_i (4x_i+e_i)p_jp_k+
\sum_i e_je_k(4x_i-3p_i)
\end{aligned}
$$

The asterisk distinguishes the number $B_0^*$ from the name of the second junction. With $h$ bridges the assembly has $B=2^h B_0^*$ and $C=hB/2+2^h C_0^*$.

### Computing and checking both quantities

Define a function $W$ on triples of path states, one for each path. Each path admits four states.

- 0 or 1. No seams are selected. Add two longitudinal edges joining the ends directly or with a swap.
- 2. Identify the two ends of the path within each junction, keeping the resulting vertices distinct.
- 3. Identify all four ends of this path with a single vertex.

Together with the six free edges of the junctions these operations give a small multigraph. Let $W$ be its $F(-1)$ with multiplicities preserved and loops excluded from forests. Denote by $\mathcal B$ the negative sum of $W$ weighted by the products of the three path weights. If a free edge is specified as missing, delete it from the small graph before computing $W$.

For a path of length $a$ put $p=3^a,\ x=2^a$. In the first weight column only state 0 receives the listed weight for a positive sign and only state 1 for a negative sign. The other state has weight zero.

| Choice for one path | No seams | State 2 | State 3 |
|---|---:|---:|---:|
| All forests | $1$ | $(p+1)/2-x$ | $(1-p)/2$ |
| One specified seam edge deleted | $1$ | $(p/3+1)/2-x/2$ | $(1-p/3)/2$ |
| An internal short side deleted | $0$ | $p/9$ | $-p/9$ |
| An end seam required | $0$ | $p/3-x/2$ | $-p/3$ |

> [!note]- Derivation of the path weights
> **Checking the weights.** With $r\ge1$ selected seams, a chain of $r-1$ doubled edges remains between their contracted images. The connected weight including seam selection is $(-1)^r(-2)^{r-1}=-2^{r-1}$. The separated weight is $2^{r-1}-1$. For $r=1$ only state 3 remains. After contracting selected seams and before reducing the chains, the number of retained vertices is the sum of all $r$ plus four per inactive path. The number of suppressed vertices is even, since the original $n$ is even and there were exactly $\sum r$ contractions. This accounts for the absence of an extra sign. Each path without selected seams retains four terminal labels.
>
> If the only seam on a path of length one is absent, its initial and final labels coincide in pairs. In states 0 and 1 we draw them separately and add two longitudinal edges. This amounts to two subdivisions of free junction edges because both ends of the missing seam have degree two. The sign is preserved. If an incident free edge is deleted, omitting the seam would leave a pendant edge, so that seam is required in this term.
>
> For the first row sum over $\binom ar$ choices. For the second replace $a$ by $a-1$. In the third both adjacent seams are mandatory. One doubled edge becomes single. The total chain weight vanishes and the connected contribution is $-2^{r-2}$, yielding $-3^{a-2}$ after summation. The final row has $\binom{a-1}{r-1}$ choices. $\square$

The first row gives $\mathcal B=B_0^*$. Expanding this finite sum gives the formula above. For $C_0^*$ add the following contributions.

1. For each path $i$ replace only its row by the second and multiply $\mathcal B$ by $a_i$.
2. For each path of length at least two replace only its row by the third and multiply by the internal bend count $l_i$, where $0\le l_i\le a_i-1$.
3. Omit each of the six free junction edges in turn. Use the fourth row for the two adjacent paths. If either adjacent seam is absent, a bridge appears in this group and the contribution vanishes.

Deleting an edge of any long side leaves a bridge. This exhausts the edges. The verification program expands the finite identities in the function symbolic. An [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Checking the Proof|alternative derivation using boundary partitions]] expresses $C_0^*$ in terms of $B_0^*$ for the original and shortened paths, the ring factors $u_i$ and the bend counts.

## 5. Ambiguities and their resolution

The [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Separating the Lengths|arithmetic lemma]] shows that $\Omega$ has only the following two sources of coincidences relevant to recovering $F_H$.

### Two rings joined by a path and three paths with a common edge

For $a,b\ge3$ compare type D with cycle lengths $a,b$ to type $\Theta$ with lengths $1,a-1,b-1$ and signs $1,e,d$. Direct substitution gives

$$
2B_0^*(1,a-1,b-1)=u_a(e)u_b(d)
$$

The two graphs have the same $\Omega$ for any connecting path and attachments. Their spanning-tree counts are $ab$ and $ab-1$. For fixed $a,b$ the product $u_a(e)u_b(d)$ determines the signs up to exchanging equal rings. This follows from strict increase of $3^i-2^i$.

Compute $h=s-a-b$ in the same way for both candidates. The second graph has $h+1$ bridges. If $h<1$ the first candidate is impossible. For $h\ge1$ calculate

$$
D_*=\frac{C-hB/2}{2^h}-a\,u_{a-1}(e)v-b\,u_{b-1}(d)u,
\qquad u=u_a(e),\quad v=u_b(d)
$$

For type D this integer is divisible by three. In the other graph each internal bend contributes $2\cdot3^{a-2}v$ or $2\cdot3^{b-2}u$, both divisible by three. With no internal bends write $D_*$ as $J$. Expanding six free-edge terms and three seam terms in the weight table gives

$$
2J=185\cdot3^{a+b-4}
-8(3^{a-2}2^b+3^{b-2}2^a)
-5(d\,3^{a-2}+e\,3^{b-2})+ed .
$$

Consequently $2D_*\equiv ed\pmod3$ in the second case. Symbolic expansion for all four sign pairs also checks the coefficients of this identity. The [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Checking the Proof|proof review]] gives a short derivation modulo 3 without expanding the full expression for $J$. The algorithm can simply compare possible values of $C$.

### Two different triples

Allow permutations of signs within each group of equal lengths. At $B_0^*=2348$ two triples of total length 7 coincide. The table gives for the first

$$
(1,2,4),\quad (-,+,+),\qquad
C_0^*=8082+714i+594j,\qquad 0\le i\le1,\quad 0\le j\le3
$$

For the second,

$$
(2,2,3),\quad (+,+,-),\qquad
C_0^*=7650+726i+630j,\qquad 0\le i,j\le2 .
$$

The first set of values is $\{8082,8676,8796,9270,9390,9864,9984,10578\}$ and the second is $\{7650,8280,8376,8910,9006,9102,9636,9732,10362\}$. They are disjoint. Both have the same number of bridges, so the bridge rule preserves the distinction.

## 6. Example and reproduction

For $N=6$ both graphs have $s=7$. In the first, a bridge joins two triangles and the intermediate nonjunction hexagons are straight. In the second, the shared edge of two triangles is the path of length one. A leaf attaches to each of the two degree-two vertices. All signs are positive in both assemblies under the conventions above.

```mermaid
graph LR
    subgraph D["Two rings joined by a bridge"]
        d0((0)) --- d1((1)) --- d2((2)) --- d0
        d2 --- d3((3))
        d3 --- d4((4)) --- d5((5)) --- d3
    end
    subgraph Q["Three paths with two leaves"]
        q0((0)) --- q1((1))
        q0 --- q2((2)) --- q1
        q0 --- q3((3)) --- q1
        q2 --- q4((4))
        q3 --- q5((5))
    end
```

| Core graph | $F_G(-1)$ | $F'_G(-1)$ | $C$ | $\tau(G)$ | $\tau(H)$ |
|---|---:|---:|---:|---:|---:|
| D | $-648$ | $17172$ | $1620$ | $291648$ | $9$ |
| $\Theta$ | $-648$ | $15920$ | $2872$ | $173327$ | $8$ |

$$
\begin{aligned}
F_D(t)&=1+7t+21t^2+33t^3+27t^4+9t^5,\\
F_\Theta(t)&=1+7t+21t^2+33t^3+26t^4+8t^5
\end{aligned}
$$

The [reconstruction program](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/recover_bicyclic.py) enumerates lengths of total at most $s$ without enumerating assemblies. It keeps candidates compatible with $B$ and compares $C$ with lists over the allowed bend ranges. Even enlarged lists for different answers remain disjoint. It returns the type, lengths, number of bridges, coefficients of $F_H$ in ascending grade and $\tau(H)$. A single argument supplies the coefficient list of $F_G$ in JSON. Three arguments supply $N,B,C$. With no arguments the program prints the two examples in the table.

```powershell
python -B recover_bicyclic.py
python -B recover_bicyclic.py 6 648 1620
python -B recover_bicyclic.py 6 648 2872
python -B verify_bicyclic.py
python -B verify_profiles.py
```

The [graph verification code](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/verify_bicyclic.py) requires SymPy and NetworkX. The other two programs use only the Python 3.10+ standard library. Run without optimization because the checks use assert statements.

The checks include exact symbolic expansion of identities, four control assemblies and 236 other tests with total length of paths or cycles and connecting path at most 10. Of the 236 tests, 184 concern three paths and 52 concern rings joined by a path. There are attachments in 128. One placement is tested for each selected set of lengths and signs. Direct edge enumeration on each graph stores the partition of the current forest boundary and encodes the polynomial as an integer in base $2^{m+1}$, large enough for every coefficient. These tests do not enumerate all placements. The [arithmetic certificate](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/verify_profiles.py) addresses the separate problem of excluding coincidences for unrestricted lengths.

**Scope.** The input graph must satisfy the assembly model specified above. The proof does not cover triple contacts, adjacent seams on a hexagon, arbitrary weights or higher cycle rank. Recognition of an arbitrary input polynomial is not guaranteed.
