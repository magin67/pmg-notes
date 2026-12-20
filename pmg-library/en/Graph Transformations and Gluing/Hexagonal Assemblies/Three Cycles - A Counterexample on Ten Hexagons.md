---
title: "Three Cycles - A Counterexample on Ten Hexagons"
date: 2026-12-20
updated: 2026-12-20
revision: 1
translated_revision: 1
status: published
text_prepared_by: ChatGPT
lang: en
translation_key: hex-assemblies-counterexample
order: 6
description: "Two assemblies agree through the second derivative although their core graphs have different spanning-tree counts."
---

For [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Reconstruction and the First Derivative|core graphs with two independent cycles]] the value and first derivative suffice when the degree is known. Does one more derivative suffice with three independent cycles?

[[ru/Преобразования и сочленения графов/Гексагональные сборки/Три цикла - контрпример на десяти гексах|Русский]] · [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Hexagonal Assemblies|Series guide]] · [Code and instructions](https://github.com/magin67/pmg-notes/tree/v5/checks/hex-assemblies)

> [!info] A limit of reconstruction
> For a connected core graph $H$ of cycle rank three we ask whether
>
> $$
> \deg F_G,\qquad F_G(-1),\qquad F'_G(-1),\qquad F''_G(-1)
> $$
>
> determine the vector toponome $F_H$ from data on the assembly $G$. For $N\le9$ cores a finite check gives an affirmative answer. For **every $N\ge10$** there are assemblies agreeing on all four numbers whose core graphs differ even in their spanning-tree counts. The smallest example gives $55$ and $56$.
>
> The model allows twisted closures. For subgraphs of the plane hexagonal lattice the question remains open beyond the verified range. Reconstruction from the entire $F_G$ at unrestricted sizes also remains open.

The [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Three Cycles - How Many Derivatives Suffice|check of derivative sufficiency]] proves that the third derivative and all preceding data suffice with at most 24 edges on cycles. Without twists the degree, value and first derivative suffice over the same range.

## 1. Counting cycles

The graph $H$ is simple and connected. Replace each vertex by a unit hexagon $C_6$. Each edge identifies two sides using either endpoint correspondence. The common side remains one edge. The seams of each hexagon are pairwise vertex-disjoint. There are no additional identifications or edges.

The vector toponome $F_X(t)$ of $X$ counts forests by the number of selected edges, including the empty forest. For connected $X$ its degree is $|V(X)|-1$ and its leading coefficient is the spanning-tree count $\tau(X)$.

The graph $\Theta$ consists of three internally disjoint paths $P_1,P_2,P_3$ with common ends. It has **three simple cycles** $C_{12},C_{13},C_{23}$ where $C_{ij}=P_i\cup P_j$. In the cycle space over $\mathbb F_2$ addition is symmetric difference of edge sets. Thus

$$
C_{12}\mathbin{\triangle}C_{13}=C_{23}
$$

Any two of the three cycles form a basis. Add a separate ring and join it to $\Theta$ by a bridge. There are now four simple cycles and three independent ones. Both core graphs below have precisely this structure.

With $N=|V(H)|$ and $s=|E(H)|$, rank three gives

$$
s-N+1=3,\qquad s=N+2,\qquad
n=|V(G)|=6N-2s=4N-4,\qquad m=|E(G)|=6N-s=5N-2
$$

Consequently $N=(\deg F_G+5)/4$. At fixed rank the degree also determines the edge count $m=[t]F_G$.

## 2. Two distinct core graphs

Path lengths count edges. Vertices of both graphs are numbered from 0 to 9.

```mermaid
graph LR
    subgraph A["A · 55"]
        a0((0)) --- a1((1))
        a0 --- a2((2)) --- a1
        a0 --- a3((3)) --- a4((4)) --- a1
        a3 --- a5((5))
        a5 --- a6((6)) --- a7((7)) --- a8((8)) --- a9((9)) --- a5
    end
    subgraph B["B · 56"]
        b0((0)) --- b1((1))
        b0 --- b2((2)) --- b1
        b0 --- b3((3)) --- b4((4)) --- b5((5)) --- b1
        b3 --- b6((6))
        b6 --- b7((7)) --- b8((8)) --- b9((9)) --- b6
    end
```

| Part of the graph | $H_A$ | $H_B$ |
|---|---|---|
| Three paths | $0{-}1$, $0{-}2{-}1$, $0{-}3{-}4{-}1$ | $0{-}1$, $0{-}2{-}1$, $0{-}3{-}4{-}5{-}1$ |
| Bridge | $3{-}5$ | $3{-}6$ |
| Ring | $5{-}6{-}7{-}8{-}9{-}5$ | $6{-}7{-}8{-}9{-}6$ |
| Simple cycle lengths in increasing order | $3,4,5,5$ | $3,4,5,6$ |

Put $U_k=(1+t)^k-t^k$. For $\Theta(a,b,c)$ with $L=a+b+c$ exclude all edge sets containing two complete paths. The intersection of any two such events requires all three paths. This gives

$$
Q_{a,b,c}=(1+t)^L-t^{a+b}(1+t)^c-t^{a+c}(1+t)^b-t^{b+c}(1+t)^a+2t^L
$$

A bridge can be chosen independently in a forest. Thus

$$
\begin{aligned}
F_{H_A}&=(1+t)Q_{1,2,3}U_5,\\
F_{H_B}&=(1+t)Q_{1,2,4}U_4,\\
F_{H_B}-F_{H_A}&=t^5(1+t)^4
\end{aligned}
$$

In particular the first differing coefficients, at $t^5$, are 746 and 747. A spanning tree in $\Theta$ requires breaking one edge on each of two different paths. Break one edge in the ring. The bridge is mandatory. Hence

$$
\tau(H_A)=(2+3+6)\cdot5=55,\qquad
\tau(H_B)=(2+4+8)\cdot4=56
$$

## 3. Assemblies with identical data

The core graphs alone do not specify $G$. Each row gives the cyclic order of the six vertices of one hexagon. Join consecutive numbers and the last to the first. A repeated edge in the same column is a seam. The columns represent different graphs.

| Hexagon | Assembly $G_A$ | Assembly $G_B$ |
|---|---|---|
| 0 | 0, 1, 2, 3, 6, 7 | 0, 1, 2, 3, 6, 7 |
| 1 | 0, 1, 4, 5, 10, 11 | 0, 1, 4, 5, 13, 12 |
| 2 | 2, 3, 13, 5, 4, 12 | 2, 3, 5, 4, 15, 14 |
| 3 | 6, 7, 9, 8, 15, 14 | 6, 7, 9, 8, 17, 16 |
| 4 | 8, 9, 17, 11, 10, 16 | 8, 9, 19, 11, 10, 18 |
| 5 | 18, 19, 21, 20, 15, 14 | 10, 11, 13, 12, 21, 20 |
| 6 | 20, 21, 23, 22, 29, 28 | 22, 23, 25, 24, 17, 16 |
| 7 | 22, 23, 25, 24, 31, 30 | 24, 25, 27, 26, 31, 30 |
| 8 | 24, 25, 32, 33, 27, 26 | 26, 27, 33, 29, 28, 32 |
| 9 | 26, 27, 35, 18, 19, 34 | 28, 29, 34, 23, 22, 35 |

Each assembly has 36 vertices, 48 edges and 12 seams. Exact enumeration gives the following data.

| Assembly data | $G_A$ | $G_B$ |
|---|---:|---:|
| $\deg F_G$ | 35 | 35 |
| $F_G(-1)$ | $-244\,224$ | $-244\,224$ |
| $F'_G(-1)$ | $10\,166\,048$ | $10\,166\,048$ |
| $F''_G(-1)$ | $-412\,220\,560$ | $-412\,220\,560$ |
| $F'''_G(-1)$ | $16\,269\,384\,600$ | $16\,269\,731\,664$ |
| $[t^4]F_G$ | $194\,579$ | $194\,580$ |
| $\tau(G)$ | $1\,349\,092\,442$ | $1\,415\,896\,278$ |

In particular, with $u=1+t$ we have the exact congruence

$$
F_{G_B}(t)-F_{G_A}(t)\equiv 57\,844\,u^3\pmod{u^4}
$$

The third derivatives differ by $3!\cdot57\,844=347\,064$. The third derivative distinguishes this pair. This leaves its sufficiency for all rank-three assemblies unresolved.

The difference at $t^4$ is also visible from the hexagons. Neither assembly has a triangle. In $G_A$ the edges $1{-}2{-}12{-}4{-}1$ form the only quadrilateral. In $G_B$ there are no quadrilaterals, so all $\binom{48}{4}=194\,580$ four-edge sets are forests.

**Why the examples are nonplanar.** In $A$ isolate hexagons $5,6,7,8,9$ and in $B$ take $0,1,3,4,5$. Removing the five internal seams from each ring leaves one circuit. Its seam ends occur in the following order.

$$
\begin{aligned}
A&:\quad 18,20,22,24,26,\quad 19,21,23,25,27,\\
B&:\quad 0,7,9,11,13,\quad 1,6,8,10,12
\end{aligned}
$$

Seams join corresponding positions of the two halves. Restoring any three of the five seams gives a subdivision of $K_{3,3}$, a six-cycle with three opposite chords after suppressing degree-two vertices. This also gives a direct check on the model restriction.

## 4. Why lengthening the connecting path preserves the counterexample

Glue assemblies $X,Y$ into $Z$ along an edge $e$ whose ends have degree two on either side before gluing. There are no other common vertices or edges. Put $T_X=F_{X-e}$ and let $D_X$ be the total weight of forests of $X-e$ separating the ends of $e$. Use analogous notation for $Y$. Then $F_X=T_X+tD_X$.

When the seam is absent, at least one part must separate its ends. When it is selected both parts must separate them. Therefore

$$
F_Z=D_XT_Y+D_YT_X+(t-1)D_XD_Y
$$

Eliminating $D_X,D_Y$ gives

$$
t^2F_Z=(t-1)F_XF_Y+F_XT_Y+F_YT_X-(t+1)T_XT_Y \tag{1}
$$

In $X-e$ both ends of the deleted edge become leaves and their remaining incident edges become bridges. Thus $u^2$ divides $T_X$ and $T_Y$, where $u=1+t$.

> [!note]- Derivation of the insertion rule
> **Proof.** Insert a hexagon between $X$ and $Y$. Glue $X$ to $C_6$ along $e$ and call the result $X'$. The opposite edge $f$ of the new hexagon will be the seam with $Y$. For a single hexagon $F_{C_6}=u^6-t^6$ and $T_{C_6}=u^5$. By (1),
>
> $$
> F_{X'}\equiv-t^4\big((t-1)F_X+T_X\big)\pmod{u^4}
> $$
>
> Also $T_{X'}=F_{X'-f}=u^4F_X$, since deleting $f$ adds to $X$ two pendant paths of two edges each. Applying (1) again to the new assembly $Z'$ gives
>
> $$
> \begin{aligned}
> t^2 F_{Z'}&\equiv -t^4\big((t-1)F_X+T_X\big)\big((t-1)F_Y+T_Y\big)\\
> &\equiv t^4(1-t)t^2F_Z\pmod{u^4}
> \end{aligned}
> $$
>
> $\square$

> [!info] Insertion at a bridge
> Here $T_XT_Y$ is divisible by $u^4$ and $t$ is invertible modulo this power. Thus **inserting one hexagon with opposite seams at a bridge of the core graph** acts on the first four coefficients at $t=-1$ by the universal rule
>
> $$
> \boxed{F_{Z'}\equiv t^4(1-t)F_Z\pmod{(1+t)^4}}
> $$

Repeat the insertion $r\ge0$ times in both assemblies. Since $t^4(1-t)$ at $t=-1$ equals two and each subdivision of a core graph bridge multiplies its toponome by $1+t$, we get

$$
\begin{aligned}
F_{G_{B,r}}-F_{G_{A,r}}&\equiv 57\,844\cdot 2^r(1+t)^3\pmod{(1+t)^4},\\
F_{H_{B,r}}-F_{H_{A,r}}&=t^5(1+t)^{4+r}
\end{aligned}
$$

For every $N=10+r$ the values and the first two derivatives agree. The core spanning-tree counts remain 55 and 56 since each new bridge is mandatory in a spanning tree. The argument holds for all $r$.

## 5. Checking the polynomials

The [pair verification program](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/verify_three_cycles.py) builds both graphs from the cyclic orders in Section 3 and checks seams, absence of extra contacts, connectivity and rank. For $H$ it tests all $2^{12}$ edge subsets. For $G$ it uses two distinct exact counts.

1. **Deletion and contraction.** Each edge has weights $(x,y)$ for skipping and selecting it, initially $(1,t)$. Replace two parallel edges by $(x_1x_2,x_1y_2+y_1x_2)$ since they cannot both be selected. Two edges in series with a degree-two internal vertex give $(x_1x_2+x_1y_2+y_1x_2,y_1y_2)$ because both are needed to join the ends. A loop gives a factor $x$ and a pendant edge gives $x+y$. When no simplification applies, delete with factor $x$ and contract with factor $y$.
2. **Counting by partitions.** Process one edge at a time. A state partitions the vertices encountered so far that still have unprocessed incident edges by their connected components. Skipping an edge preserves the partition. Selecting it merges the endpoint classes and multiplies the weight by $t$. Selection is forbidden if the ends are already connected. Drop vertices that will no longer occur. Sum the weights of identical states.

Both algorithms can evaluate at the integer $t=2^{m+1}$ and read the coefficients as digits in that base. Each coefficient is at most $2^m$, so there are no carries. For $F(t)=\sum_j f_jt^j$ use

$$
F^{(k)}(-1)=k!\sum_{j\ge k}(-1)^{j-k}\binom jk f_j
$$

Both algorithms gave identical full polynomials for each of the two assembly graphs and each core graph, including insertions of one to four hexagons.

## 6. Why ten cores are minimal

The [finite check](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/check_rank3_minimum.py) covers all connected simple rank-three core graphs with $N\le9$ and all allowed gluings. It tests uniqueness of $F_H$ from the stated data, including degree. Recovery up to graph isomorphism is unnecessary.

### Enumerating graphs without leaves

Pruning leaves down to minimum degree two leaves a connected graph $H_0$ of the same rank with $s_0\le11$ edges. The seam rule bounds degrees by three. Since $\sum_v(d_v-2)=4$, exactly four vertices have degree three. Suppressing degree-two vertices gives a connected cubic multigraph with four vertices and six edges. Loops and multiple edges are allowed.

Checking multisets of six unordered pairs on four vertices up to permutation gives five possibilities. In the table $ij$ denotes an edge joining $i$ and $j$, while $ii$ denotes a loop.

| Program label | Edges |
|---|---|
| K | $01,02,03,12,13,23$ |
| M | $01,01,23,23,02,13$ |
| U | $01,01,02,12,23,33$ |
| V | $00,11,02,13,23,23$ |
| W | $00,11,22,03,13,23$ |

Both graphs in Section 2 are type U. Even knowing this type leaves the ambiguity unresolved.

Replace the six edges by paths of positive lengths totalling 6 to 11. A loop needs length at least three. At most one of a set of parallel edges may have length one. These conditions are exactly what makes $H_0$ simple. Up to automorphisms there are 93 assignments including type.

A branching hexagon has seams on three alternating sides. A hexagon symmetry realizes any permutation of these seams, reversing endpoint order if necessary. Along each of the six paths, number successive seam ends along the two sides of the strip. One binary correspondence choice remains at the far end. In each intermediate hexagon the side lengths between seams are $(1,3),(2,2)$ or $(3,1)$. Thus $93\cdot 2^6=5952$ records together with independent side-length choices cover every gluing. Repetitions are harmless.

### Filtering by the value and first derivative

For an assembly with $m$ edges use

$$
B=-F_G(-1),\qquad C=mB-F'_G(-1)=-\sum_{e\in E(G)}F_{G-e}(-1)
$$

Each forest with $j$ edges occurs $m-j$ times in the sum. Suppressing all intermediate degree-two vertices gives a graph $X$ on $2s_0$ seam ends. Subdividing an edge changes the sign of $F(-1)$ since the incomplete and full selection weights for two edges in series at $-1$ are $(-1,1)$. The number of suppressed vertices is even, two per intermediate hexagon. Thus $B=-F_X(-1)$.

Deleting an edge on any side path longer than one leaves a bridge, so its contribution to $C$ vanishes. Each unit path contributes $-F_{X-e}(-1)$ by the same parity argument. All these quantities are computed on $X$ with one forward and one backward pass over the partitions of Section 5. The forward pass accumulates prefix weights and the backward pass sums possible continuations. For deletion of a particular edge, take only the skip transition at its position. Each pair of sides gives three possible contributions to $C$, zero or the contribution of either side.

To restore $h$ leaves one by one to $H_0$ apply the [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Reconstruction and the First Derivative|bridge rule]], which also follows from (1) with $Y=C_6$ modulo $u^2$. This gives

$$
B\longmapsto 2^hB,\qquad
2C\longmapsto 2^h(2C+hB),\qquad
F_{H_0}\longmapsto (1+t)^h F_{H_0}
$$

To compare all smaller sizes in one pass, formally pad each record to 11 seams using these formulas even if that many leaves cannot actually be added. Two graphs of the same original size undergo the same extra transformation. It preserves equality of $B,C$ and inequality of the target polynomials since multiplication by the same power of $1+t$ is injective. This allows extra comparisons while retaining every possible witness.

### Final count

Of 28,748 pairs $(B,2C)$ after padding to 11 seams, only five correspond to multiple target polynomials. Restoring concrete side lengths for these five pairs leaves 88 type M records and 136 type U records at $s_0=10$, plus 408 type U records at $s_0=11$. Thus at most one leaf needs to be added to test the original sizes. With two seams its only possible site is the middle edge of a side of length three. The two orientations of a single leaf are equivalent by reflection.

| Seams in $H_0$ | Leaves added | Assemblies checked including repetitions |
|---:|---:|---:|
| 10 | 0 | 224 |
| 10 | 1 | 432 |
| 11 | 0 | 408 |

Recomputing the full $F_G$ for 1,064 assemblies by partitions gives 212 distinct tuples $(\deg F_G,F_G(-1),F'_G(-1),F''_G(-1)/2)$. None has two different $F_H$ at the same degree. At fixed degree, comparing target polynomials after formal padding is equivalent to comparing them before padding.

Thus the lower bound $N\ge10$ for a counterexample follows by a finite computer check. The counterexample and its extension are independent of this check.

## 7. Reproduction

Run in the series code directory with Python 3.10 or later without optimization. No third-party libraries are required.

```text
python -B verify_three_cycles.py --crosscheck --full
python -B check_rank3_minimum.py
```

The first command prints all coefficients of the base pair in ascending degree and checks four extensions. The second verifies minimality. An independent review of the full minimality enumeration remains a separate task.
