---
title: "Three Cycles - How Many Derivatives Suffice"
date: 2026-12-20
updated: 2026-12-20
revision: 1
translated_revision: 1
status: published
text_prepared_by: ChatGPT
lang: en
translation_key: hex-assemblies-derivatives
order: 7
description: "Sharp derivative orders with up to 24 edges on cycles and unrestricted trees and connecting paths."
---

The [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Three Cycles - A Counterexample on Ten Hexagons|ten-hexagon counterexample]] shows that data through the second derivative are insufficient in the general class. Does the third derivative help, and what changes when twists are forbidden?

[[ru/Преобразования и сочленения графов/Гексагональные сборки/Три цикла - сколько производных нужно|Русский]] · [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Hexagonal Assemblies|Series guide]] · [Code and instructions](https://github.com/magin67/pmg-notes/tree/v5/checks/hex-assemblies)

> [!info] Result with a finite computer check
> Let the core graph $H$ be connected and simple, of cycle rank three. Write $p$ for the number of edges lying on at least one simple cycle. Count shared edges once. In the class **$p\le24$** with unrestricted bridge count and known degree of $F_G$, both statements hold.
>
> 1. In the general model $F_H$ is uniquely recoverable from $F_G(-1)$ and derivatives through the **third**. Data through the second derivative are insufficient.
> 2. Without twisted closures $F_G(-1)$ and the **first** derivative suffice. The value alone is insufficient.
>
> These are the exact minimum orders among consecutive derivatives from order zero through $k$. Both conjectures remain open for unrestricted $p$.

The positive statements compare assemblies that **both** satisfy the bound on $p$. With $N\le22$ cores it holds automatically since $s=|E(H)|=N+2$. For larger $N$ the bound on $p$ becomes an additional hypothesis. Any counterexample to either sufficient set outside this range would have $N\ge23$ with $p\ge25$ in at least one core graph.

## 1. The model and the restriction on twists

Assemble $G$ from unit copies of $C_6$, with each pair of neighbouring cores sharing a single edge. Seams on each hexagon are pairwise vertex-disjoint. There are no additional contacts. The vector toponome $F_X(t)$ counts forests by edge count. At rank three,

$$
\deg F_G=4N-5,\qquad s=N+2,\qquad |E(G)|=5s-12
$$

For any simple cycle of the core graph, keep only its hexagons and the gluings along its edges. First separate all other seams, including those corresponding to chords. Delete the internal seam edges of the resulting ring. Two circuits indicate an ordinary closure and one indicates a twisted closure. The second problem requires ordinary closure **on every simple cycle**. An embedding in the plane hexagonal lattice suffices for this condition but is not required.

Equivalently, choose orientations of the hexagons that run in opposite directions on every shared edge. Propagate the first orientation along a spanning tree of the core graph. Consistency on each remaining edge means there is no twist on its fundamental cycle. With consistent orientations, transport along any closed walk returns the direction unchanged.

## 2. Why fewer data do not suffice

In the general model the [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Three Cycles - A Counterexample on Ten Hexagons|pair of ten-hexagon assemblies]] agrees through the second derivative and gives $\tau(H_A)=55$ and $\tau(H_B)=56$. Here $p=11$. The third derivatives differ by $347\,064$.

**An untwisted pair.** Specify four junction hexagons numbered 0 to 3. Each entry $ij$ denotes a path from junction $i$ to junction $j$. Lengths count edges of $H$. The three seams of each junction occupy alternating sides in the order the incident paths occur in the list. Traverse each seam from end 0 to end 1. Intermediate hexagons have opposite seams. The sign $+$ connects equally labelled ends by the longitudinal sides and the sign $-$ interchanges the ends.

| Data | Graph K | Graph M |
|---|---|---|
| Paths | $01,02,03,12,13,23$ | $01,01,23,23,02,13$ |
| Lengths | $1,1,1,1,1,4$ | $1,2,2,2,1,1$ |
| Signs | $+,-,+,+,-,+$ | $+,+,+,+,+,+$ |
| Junction orientations | $+,-,+,-$ | $+,-,-,+$ |
| $\deg F_G$ | 23 | 23 |
| $F_G(-1)$ | $-20\,682$ | $-20\,682$ |
| $F'_G(-1)$ | $568\,214$ | $577\,418$ |
| $\tau(H)$ | 40 | 44 |

In both cases $N=7$ and $p=s=9$. With junction orientations $\eta_i$, consistency on path $ij$ means $\sigma_{ij}=-\eta_i\eta_j$. The listed patterns satisfy this on all six paths, including parallel ones. To check the counts, K has 8 spanning trees of $K_4$ using the distinguished edge and 8 omitting it. Replacing it by a path of length 4 gives $8+8\cdot4=40$. The two doubled segments of M have branch lengths $1,2$ and $2,2$. Choosing one of two transverse edges gives $2\cdot 3\cdot4$ spanning trees. Choosing both requires cutting both branches of one segment, giving $1\cdot2\cdot4+2\cdot2\cdot3$ spanning trees. The total is 44.

## 3. Separating the core graph from arbitrary trees

Delete all bridges of $H$. Suppose $m$ nontrivial components $H_i$ and $q$ isolated vertices remain. Each nontrivial component consists of edges on cycles. Let $X_i$ denote the corresponding assemblies. If $h=s-p$ is the bridge count, contracting the components yields a tree with $m+q=h+1$ vertices.

Compare target polynomials in the variable $z=t/(1+t)$. Here $Q_H$ denotes the normalized vector toponome. The two-variable component polynomial of a tree is a separate object. Write

$$
Q_H(z)=\frac{F_H(t)}{(1+t)^s}=\prod_{i=1}^{m}Q_{H_i}(z)
$$

A bridge is chosen independently in a forest and contributes a factor $1+t$, so it disappears from $Q_H$. For known $s$ the transformation is reversible. It therefore suffices to separate distinct $Q_H$.

A cycle of length $a$ gives $Q=1-z^a$. If $H_i$ is obtained by replacing edges of a multigraph $E$ by paths of lengths $l_e$, then

$$
Q_{H_i}(z)=\sum_{D\subseteq E}(-1)^{|D|}F_{(V,D)}(-1)\,z^{\sum_{e\in D}l_e}
$$

Indeed, a fully selected path has normalized weight $z^{l_e}$ and an incomplete path has weight $1-z^{l_e}$. Fully selected paths must form a forest in the multigraph. Expanding the product for the remaining paths gives the stated sum. No loop can enter a forest and at most one edge in a parallel class can be chosen.

## 4. How bridges affect the first four coefficients of the assembly

This section does not require $p\le24$. Put $u=1+t$. All congruences in the section are modulo $u^4$. Introduce the functions

$$
g=\frac{t-1}{t^2},\qquad f=t^4(1-t),\qquad F_{C_6}=u^6-t^6,\qquad
gF_{C_6}\equiv f
$$

On each assembly $X_i$ mark the set $M_i$ of free edges where core graph bridges attach. Define

$$
A_i=F_{X_i}+\frac{1}{t-1}\sum_{e\in M_i}F_{X_i-e}
$$

> [!info] Correction for branching
> **Lemma.** Let $r$ count vertices of the core graph with three incident edges, all bridges. Then
>
> $$
> \boxed{F_G\equiv g^{m-1}f^{q}\left(\prod_i A_i\right)
> \left(1+\frac{r}{8}u^3\right)\pmod{u^4}}
> \tag{1}
> $$

> [!note]- Proof
> **Proof.** Gluing $X$ and $Y$ along one edge $e$ gives, by the [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Three Cycles - A Counterexample on Ten Hexagons|gluing formula]],
>
> $$
> t^2F_Z=(t-1)F_XF_Y+F_{X-e}F_Y+F_XF_{Y-e}-(t+1)F_{X-e}F_{Y-e}
> $$
>
> Expand this identity along the tree of components. Each bridge gives four terms corresponding to deletion of its marked edge on neither side, one of the two sides, or both. This substitution remains valid after deleting other marked edges because seams are vertex-disjoint. Factor out $g$ per bridge. A deletion on one side leaves the factor $1/(t-1)$.
>
> In a nontrivial component each hexagon already has two or three seams. Three leave no new site. With two, the only possible additional seam is the middle edge of a side of length three, hence at a bend. Deleting a marked edge leaves two pendant edges. These pairs are distinct for different marks. Deleting two or more marks simultaneously therefore contributes a factor $u^4$.
>
> An isolated core with one, two or three marks deleted gives $u^5,u^4,u^3$ respectively, since a forest remains. Thus any nonempty deletion within a component contributes at least $u^2$. A term with deletions on both sides of a bridge vanishes modulo $u^4$. The remaining terms may be multiplied componentwise because the extra products involving deletions on both sides vanish as well.
>
> Nontrivial components give $A_i$. An isolated hexagon with three marks adds $u^3/(t-1)^3$ to $F_{C_6}$. Its relative factor is $1+u^3/8$ modulo $u^4$ since $F_{C_6}(-1)=-1$. There are $r$ such hexagons. Finally $g^h F_{C_6}^q\equiv g^{m-1}f^q$. This proves (1). $\square$

### Why the number of bridges can be unrestricted

Set $S=26$ and multiply the assembly polynomial by $f^{S-s}$. When $s>S$ this is division in the ring of truncated series, valid since $f(-1)=2$. At fixed degree the factor is the same and invertible for both polynomials. By (1),

$$
\widehat F_G=f^{S-s}F_G
\equiv g^{m-1} f^{S-p-m+1}\left(\prod_i A_i\right)
\left(1+\frac{r}{8}u^3\right)
\tag{2}
$$

The right side is independent of bridge count once the attachment sites and $r$ are known. With $p\le24$ and $m\le3$ the exponent $S-p-m+1$ is always nonnegative. The number $S$ is a computational parameter. No physical padding of the assembly is required.

Let $B=-\widehat F_G(-1)>0$. Compare the first four coefficients of $64\widehat F_G$ in powers of $u$. Scaling by 64 clears the denominators of at most three factors $A_i$. Increasing $r$ by one changes only the cubic coefficient, by $-8B$. We may allow all integer values of $r$ and compare cubic coefficients modulo $8B$. This enlarges the tested set. If even this set yields no coincidence between different $Q_H$, actual assemblies cannot produce one. The finite check thus covers arbitrarily many pendant trees, branching vertices and extensions of connecting paths.

## 5. Configurations covered by the program

Use the [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Three Cycles - A Counterexample on Ten Hexagons|classification of rank-three core graphs]]. After deleting bridges the ranks of the nontrivial components form one of the partitions $3$, $2+1$ and $1+1+1$. A connected nontrivial bridgeless component has minimum degree two and maximum degree at most three. Its number of degree-three vertices is twice the rank minus two.

| Ranks | Nontrivial components | Program label |
|---|---|---|
| 3 | Subdivision of $K_4$ or of a multigraph with two opposite doubled edges | K, M |
| $2+1$ | Subdivision of three parallel edges and a ring | U |
| $1+1+1$ | Three rings with any allowed tree of bridges joining them | R |

A loop in the cubic multigraph would make the remaining incident edge a bridge. With four vertices and no loops only K and M are possible. Enumerating cubic multigraphs on four vertices also verifies the classification. The program groups types V and W of the rank-three classification under R.

For K and M enumerate positive lengths of the six paths with total at most 24 up to automorphisms. For U enumerate three path lengths and the ring length. For R enumerate three ring lengths. Among parallel paths at most one may have length 1, and each ring has length at least 3. All path and ring signs are considered up to exchanges of equal lengths. Any permutation of seams at a degree-three vertex can be realized by rotating or reflecting the hexagon, possibly changing endpoint correspondence. We can therefore fix seam order and retain both correspondences per path.

To exclude twists in K and M apply $\sigma_{ij}=-\eta_i\eta_j$ from Section 2. Require equal signs on three parallel paths and ordinary closures on rings. Bridges lie on no cycle and their orientations can be reconciled successively along the tree.

## 6. Filtering and final comparison

### Value and first derivative

Use two integers

$$
B=-\widehat F_G(-1),\qquad C=(5S-12)B-\widehat F'_G(-1)
$$

For an individual block $X_i$ write similarly $b_i=-F_{X_i}(-1)$ and $c_i=|E(X_i)|b_i-F'_{X_i}(-1)$. Since marked-edge corrections start at degree two, (2) gives the bridge rule

$$
B=2^{S-p}\prod_i b_i,\qquad
2C=(S-p)B+2^{S-p+1}\sum_i c_i\prod_{j\ne i} b_j
$$

For rings and $\Theta$ use the [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Reconstruction and the First Derivative|one- and two-cycle formulas]]. For K and M apply the same state table separately on each of the six paths. The following details allow a check of the implementation.

A path of length $l$ and sign $\sigma$ has four weights. The first two represent direct and reversed correspondence when no seam is selected. The third represents separate ends after contracting selected seams, and the fourth connected ends. For $P=3^l$ and $X=2^l$ the weight row is

$$
w_l=\left(\mathbf 1_{\sigma=+},\mathbf 1_{\sigma=-},
\frac{P+1}{2}-X,\frac{1-P}{2}\right)
$$

Sum over the $4^6$ states the product of the weights and the value $-F(-1)$ of the small junction graph. This gives $b_i$. For $c_i=-\sum_e F_{X_i-e}(-1)$ distinguish three deletion types.

- Delete one of the $l$ seams of the path. Replace $w_l$ by $w_{l-1}$ and multiply the contribution by $l$.
- Delete an edge on the short side of a bend. Replace $w_l$ by $w_l-3w_{l-1}+2w_{l-2}=(0,0,P/9,-P/9)$ for $l\ge2$ and multiply by the path’s bend count. Deleting an edge on a long side leaves a bridge.
- Delete a free junction edge. Remove it from the small graph and require the end seam on both adjacent paths. Otherwise, in the group missing an end seam, a side line breaks and leaves a bridge. Thus put $w_l-w_{l-1}=(0,0,P/3-X/2,-P/3)$ in both positions.

The last substitution is linear in the four original weights. In summing junction contributions the program applies it in advance with factor 6 at each end and then divides by 36. Since $c_i$ depends linearly on the bend counts of the paths, only these counts need be enumerated. The filter discards only groups with one $Q_H$ and pairs whose possible $2C$ values are already separated by their ranges or residues modulo the greatest common divisor of the increments.

### Second and third derivatives

For groups retaining different $Q_H$ enumerate every placement of bends and both directions of each bend. Internal sections have lengths $(1,3),(2,2),(3,1)$. For a ring we may select an initial bend and exchange the names of the sides. Moving the origin across a twist interchanges the sides. For a nontrivial component with bridges enumerate all nonempty subsets of available marks. For a sole component the empty set is also allowed.

Compute $F_{X_i}$ and every required $F_{X_i-e}$ directly on each constructed graph by connectivity partitions with forward and backward passes. From the exact coefficients extract the expansion through degree three in $u$. If $F_{X_i-e}\equiv a u^2+b u^3$ then the correction to $4A_i$ is $-2a u^2-(2b+a)u^3$. Apply (2) and the comparison modulo $8B$ from Section 4.

### Run results

| Stage | Result |
|---|---:|
| Length and sign records before placing bends | 1,108,020 |
| Untwisted records among them | 138,810 |
| Distinct $B$ in the general model | 483,134 |
| Values of $B$ with different $Q_H$ in the general model | 21,055 |
| Values of $B$ with different $Q_H$ without twists | 2,913 |
| Pairs $(B,2C)$ with different $Q_H$ without twists | **0** |
| Such pairs in the general model | 28 |
| Tuples with different $Q_H$ after including the second derivative | 56 |
| Tuples with different $Q_H$ after including the third derivative and all corrections | **0** |

Of the 28 groups, 15 compare M and U, 11 contain only U variants and two contain only M variants. Each group defined by the first two numbers can split into several ambiguous subgroups when a third number is included. This explains the 56 at the next step. It counts data tuples in the enlarged enumeration. The number of realizable graph pairs was not counted separately.

The zero in the last row proves uniqueness in the stated class. Reconstruction takes the only compatible $Q_H$ and returns $F_H=(1+t)^sQ_H(t/(1+t))$. Recovering the actual graph $H$ is outside the claim.

## 7. Verification and scope

The [verification program](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/check_rank3_derivatives.py) uses [enumeration of core graphs](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/check_rank3_minimum.py), [two-cycle formulas](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/recover_bicyclic.py) and a [direct count for the counterexample](https://github.com/magin67/pmg-notes/blob/v5/checks/hex-assemblies/verify_three_cycles.py). Run in the series code directory with Python 3.10 or later without optimization.

```text
python -B check_rank3_derivatives.py --samples
python -B check_rank3_derivatives.py
```

The first command runs control examples. The second runs those and the entire enumeration. The checks compare formulas with edge counts, verify both lower bounds and test several attachments of branching trees. The control graphs are also checked by deletion and contraction. The full enumeration uses one implementation and still needs independent review before journal publication.

**Scope.** The exact orders are proved for $p\le24$. Formula (1) for the bridge contribution holds for unrestricted $p$. Sufficiency of the same orders for an arbitrary cyclic part remains open.
