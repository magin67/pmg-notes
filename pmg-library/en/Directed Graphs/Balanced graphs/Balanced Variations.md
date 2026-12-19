---
title: Balanced Variations
date: 2026-10-24
updated: 2026-12-19
revision: 6
translated_revision: 6
status: draft
text_prepared_by: ChatGPT
translation_key: balanced-graph-variations
lang: en
description: 'Exact balanced variations: rank-one bilinear updates, exchanging recipients, adding a directed cycle, and inserting a vertex into an arc; rooted potentials after a one-arc addition.'
order: 5
aliases:
  - "en/Balanced graphs/Balanced Variations"
  - "en/Directed Graphs and Extensions/Balanced graphs/Balanced Variations"
---

A balanced variation preserves equality of incoming and outgoing weights at every vertex. Changing one directed arc breaks balance; coordinated changes to several arcs can have a particularly simple polyform expression.

[[ru/Направленные графы/Балансовые графы/Балансовые вариации|Русский]]

Our basic tool is a variation $t[u,v]$ with affine vectors $u,v$. Its square vanishes, so the entire exponential changes by one multiplication by $e+t[u,v]$. Exchanging two recipients and inserting a vertex into an arc provide graph applications. Adding a directed cycle is another important balance-preserving operation. The concluding section separately considers loss of balance through one arc and its relation to directional projections.

**Reading order.** The main part uses only form algebra and determinants. The final section on [[Balanced Variations#One-way variation and loss of balance|a single arc]] is a metric continuation, best read after [[One-Way Resistance and Hitting Times]], [[Resistance Geometry and Circulation]], and [[The Gram Matrix and Directional Coordinates of a Balanced Graph]].

## Conditions for preserving balance

Let $G$ be a loopless balanced graph on fixed vertices $a_1,\ldots,a_n$, $n\ge2$. Each arc $i\to j$ has weight $f_{ij}\ge0$. We use the outgoing convention.

$$
L_{ii}=\sum_j f_{ij},\qquad L_{ij}=-f_{ij}\quad(i\ne j)
$$

Write $\mathbf L$ for the matrix and $L$ for its polyform. Weight changes $\delta f_{ij}$ preserve balance exactly when

$$
\sum_j\delta f_{ij}=\sum_j\delta f_{ji}\quad\text{for all }i
$$

In matrix form, this means

$$
\boxed{\Delta\mathbf L\,\mathbf1=0,\qquad
\mathbf1^{\mathsf T}\Delta\mathbf L=0}
\tag{1}
$$

A graph with nonnegative weights also requires $f_{ij}+\delta f_{ij}\ge0$. Algebraic balance alone does not ensure this inequality.

Let $V$ be the formal vertex space and $\varepsilon$ the affine-weight functional defined by $\varepsilon(a_i)=1$. The space of affine vectors is $W=\ker\varepsilon$. As shown in [[The Bilinear Laplacian of a Balanced Graph]], every $[u,v]$ with $u,v\in W$ has zero row and column sums. Linear combinations of these forms satisfy (1). Conversely, every matrix with these zero sums has a representation by forms on $W$.

This describes all algebraic balanced variations on a fixed vertex set. Graph admissibility depends on the signs of the resulting weights.

## An elementary bilinear variation

Retain $[X,Y][U,V]=[XU,YV]$ and $e=[1,1]$. The exponential $M=\exp L$ uses polyform multiplication, as in [[The Laplacian Exponential of a Balanced Graph]], and differs from the matrix exponential.

> [!info] Exact variation formula
> **Theorem.** Let $u,v\in W$, $H=[u,v]$, and $L_t=L+tH$. For every $t\in\mathbb R$,
>
> $$
> \boxed{M(t)=\exp L_t=M(e+tH)=M+tMH}
> \tag{2}
> $$
>
> This is an algebraic identity. A graph interpretation requires nonnegative weights for $L_t$.

> [!note]- Proof
> **Proof.** The exterior self-products of the vectors $u,v$ vanish, so $H^2=[u\wedge u,v\wedge v]=0$ and $\exp(tH)=e+tH$. Polyform multiplication is commutative and all series are finite, hence $\exp(L+tH)=(\exp L)(\exp tH)$. $\square$

Let $M_k$ denote the component of grade $k$. Taking that component in (2) gives

$$
M_k(t)=M_k+tM_{k-1}H,\qquad k\ge1
$$

Dependence on $t$ is exactly linear in every grade. For $u=v$, the variation is quadratic, $t[u]^2$. If $u=(ab)$, it adds the same weight $t$ to both $a\to b$ and $b\to a$.

## Change in the spanning-tree coefficient

On the fixed vertex set, define $T_n=[(a_1\ldots a_n)]^2$ and the linear functional $\tau(P)$ by $P_{n-1}=\tau(P)T_n$. For $M=\exp L$, the coefficient $\tau(M)=\tau(G)$ is the common principal minor of order $n-1$, or the sum of tree weights toward one fixed root. This is proved in [[The Laplacian Exponential of a Balanced Graph#The spanning-tree form and common coefficient|the spanning-tree form section]]. It vanishes when $G$ is disconnected.

Applying the functional to (2) gives

$$
\boxed{\tau(G_t)=\tau(G)+t\,\tau(M[u,v])}
\tag{3}
$$

In the notation of the [[Core specification#Potential and the metric identity|form potential]], put $u_M(H)=\tau(MH)$. This algebraically extends the definition to a balanced-graph exponential without yet assuming a metric interpretation. The coefficient of $t$ in (3) is $u_M(H)$, involving only $M_{n-2}$.

Equation (3) remains valid when $\tau(G)=0$. Division by the original coefficient requires it to be nonzero.

### A matrix check and argument order

Choose reference vertex $a_r$ and basis $b_i=a_i-a_r$, $i\ne r$. Let $\mathbf C=\mathbf L_{\widehat r,\widehat r}$ be the coefficient matrix of $L$ in this basis, and let $\mathbf u,\mathbf v$ be the coordinate columns of $u,v$. Then

$$
\mathbf C_t=\mathbf C+t\mathbf u\mathbf v^{\mathsf T}
$$

If the original graph is connected, $\mathbf C$ is invertible and

$$
\boxed{\frac{\tau(G_t)}{\tau(G)}
=1+t\,\mathbf v^{\mathsf T}\mathbf C^{-1}\mathbf u}
\tag{4}
$$

> [!note]- Independent determinant derivation
> **Proof.** Factor out $\mathbf C$ and put $\mathbf x=\mathbf C^{-1}\mathbf u$. In the column expansion of $\det(\mathbf I+t\mathbf x\mathbf v^{\mathsf T})$, selecting two or more update columns gives zero because they are proportional to $\mathbf x$. The term of degree $0$ is $1$, and the terms of degree $1$ sum to $t\sum_i v_i x_i$. Thus
>
> $$
> \det(\mathbf C+t\mathbf u\mathbf v^{\mathsf T})
> =\det\mathbf C\,(1+t\mathbf v^{\mathsf T}\mathbf C^{-1}\mathbf u)
> $$
>
> Principal minors equal spanning-tree coefficients, giving (4). The updated matrix $\mathbf C_t$ may be singular. $\square$

Comparing (3) and (4) gives

$$
\frac{\tau(M[u,v])}{\tau(M)}=\mathbf v^{\mathsf T}\mathbf C^{-1}\mathbf u
$$

The order $\mathbf v^{\mathsf T}\mathbf C^{-1}\mathbf u$ matters: a nonsymmetric Laplacian does not permit replacing it by $\mathbf u^{\mathsf T}\mathbf C^{-1}\mathbf v$. The normalized potential therefore cannot be assumed to be a symmetric inner product. Its directional meaning is developed in [[One-Way Resistance and Hitting Times]], and its symmetric and circulation parts in [[Resistance Geometry and Circulation]].

For an admissible nonnegative graph $G_t$ with connected original $G$, the condition $1+t\mathbf v^{\mathsf T}\mathbf C^{-1}\mathbf u>0$ is equivalent to retaining connectedness. For $u=v=(ab)$, the factor becomes the familiar $1+tR_{ab}$ from [[Variation of a Single Edge]].

## Reassigning two couplings

Choose four distinct vertices $a,b,c,d$. Decrease weights of $a\to c$ and $b\to d$ by $t$, and increase those of $a\to d$ and $b\to c$ by $t$. Every incoming and outgoing total is preserved: the outgoing allocation changes at $a,b$, and the incoming allocation at $c,d$.

The full admissible interval depends on four weights:

$$
-\min(f_{ad},f_{bc})\le t\le\min(f_{ac},f_{bd})
$$

The unit contribution of $x\to y$ is $[x,x-y]$. Hence

$$
\begin{aligned}
\Delta L
&=t\bigl([a,a-d]+[b,b-c]-[a,a-c]-[b,b-d]\bigr)\\
&=t[a-b,c-d]=t[(ab),(cd)]
\end{aligned}
$$

One bilinear form therefore describes changes to four arcs, and

$$
M(t)=M\bigl(e+t[(ab),(cd)]\bigr)
$$

### Two directed 2-cycles become one directed 4-cycle

Start with unit 2-cycles $a\leftrightarrow c$ and $b\leftrightarrow d$, reassigning $a\to c$ and $b\to d$. At $t=1$, the result is the unit cycle $a\to d\to b\to c\to a$.

![[images/Reassigning Two Couplings.svg]]

*All arcs in the two endpoint diagrams have weight $1$. Orange arcs are reassigned; gray arcs are retained. Two separate 2-cycles become one 4-cycle. For $0<t<1$, old orange arcs have weight $1-t$ and new ones weight $t$; all incoming and outgoing totals remain $1$.*

The original exponential is

$$
M_0=\bigl(e+[(ac)]^2\bigr)\bigl(e+[(bd)]^2\bigr)
$$

Put $H=[(ab),(cd)]$. Then

$$
M(t)=M_0(e+tH),\qquad
(M_0)_2H=[(ac)(bd)(ab),(ac)(bd)(cd)]=T_4
$$

For the last equality, use $u=b-a$, $v=c-a$, $w=d-a$: both exterior arguments equal $uvw$. Consequently,

$$
\boxed{\tau(G_t)=t,\qquad 0\le t\le1}
\tag{5}
$$

Independently, consider trees toward $a$. Arcs $c\to a$ and $d\to b$ are forced. At $b$, choosing $b\to d$ would create a cycle, leaving $b\to c$ of weight $t$. For $t>0$, there is exactly one tree, $d\to b\to c\to a$, of weight $t$. It disappears at $t=0$.

The graph is disconnected at $t=0$ and connected for $t>0$. The highest nonzero grade of the exponential rises from $2$ to $3$. At the endpoints these are [[Balanced Graphs and Spanning-Tree Potentials#Degree-one balanced graphs and permutations|derangement digraphs]]. At intermediate values, $a,b$ each have two outgoing arcs, although the total outgoing weight at each vertex remains one. In the gift model, the endpoint operation exchanges two donors' recipients.

## Adding a directed cycle

Let $C$ be a unit directed cycle of length $k\ge2$ on existing vertices, with Laplacian $L_C$. Adding weight $t$ to all its arcs preserves balance:

$$
L_t=L+tL_C,\qquad M(t)=M\exp(tL_C)
$$

For $t\ge0$, nonnegativity is automatic. For $t<0$, require $t\ge-\min_{(i\to j)\in C}f_{ij}$.

The vector space on the cycle's $k$ vertices has dimension $k-1$. Therefore $L_C^k=0$ and

$$
\boxed{\exp(tL_C)=\sum_{j=0}^{k-1}\frac{t^jL_C^j}{j!}}
\tag{6}
$$

Unlike a single bilinear form, a cycle Laplacian has a nonzero square when its length exceeds $2$. The components of $M(t)$ and its spanning-tree coefficient are polynomials in $t$ of degree at most $k-1$. For nonnegative original weights, the polynomial $\tau(G_t)$ has nonnegative coefficients, by its directed spanning-tree expansion.

### Directed 2- and 3-cycles

For a 2-cycle, $L_C=[(ab)]^2$, giving factor $e+t[(ab)]^2$.

For a unit 3-cycle on $a,b,c$, the [[The Laplacian Exponential of a Balanced Graph#Example: the unit directed 3-cycle|direct exponential calculation]] gives $L_C^2=2T_3$ and $L_C^3=0$. Hence

$$
\exp(tL_C)=e+tL_C+t^2T_3,\qquad T_3=[(abc)]^2
$$

For example, add a reverse cycle of weight $t\ge0$ to the unit cycle $a\to b\to c\to a$. Then

$$
L_t=L_{abc}+tL_{acb},\qquad
\boxed{\tau(G_t)=1+t+t^2}
\tag{7}
$$

For $t>0$, there are exactly three trees toward $a$: $b\to c\to a$ of weight $1$; arcs $b\to a$, $c\to a$ with product $t$; and $c\to b\to a$ of weight $t^2$. Their sum independently verifies (7). At $t=0$, only the first remains. At $t=1$, the graph is a symmetric triangle with coefficient $3$.

Thus the number of added cycles differs from the number of elementary bilinear factors. Even one cycle can produce several powers of the parameter.

See [[en/PythonExamples/Example - Balanced Graphs#Adding the reverse directed cycle|the notebook calculation]].

## Inserting a vertex into a directed arc

Suppose $G$ contains $a\to c$ of weight $q>0$. Add a new vertex $b$ and replace the arc by $a\to b\to c$, assigning weight $q$ to both new arcs. No other arc meets $b$.

Vertices $a$ and $c$ retain their incoming and outgoing totals. Both totals at the new vertex equal $q$, so the resulting graph $G'$ is balanced.

![[images/Inserting a Vertex into a Directed Arc.svg]]

*An arc $a\to c$ of weight $q$ is replaced by two successive arcs of the same weight. Vertex $b$ is new; the rest of the graph is retained. The Laplacian change is $-q[(ab),(bc)]$.*

To compare polyforms, embed the old space into the space containing $b$. Initially its Laplacian row and column are zero. The difference is

$$
\begin{aligned}
\Delta L
&=q\bigl([a,a-b]+[b,b-c]-[a,a-c]\bigr)\\
&=q[b-a,b-c]=-q[(ab),(bc)]
\end{aligned}
$$

Equation (2) gives the exact identity

$$
\boxed{M'=M\bigl(e-q[(ab),(bc)]\bigr)}
\tag{8}
$$

Multiplication now takes place on $n+1$ vertices. The original $M$ has no grade-$n$ component, so its spanning-tree coefficient relative to the new vertex set is zero. The old $\tau(G)$ is extracted from grade $n-1$ on the old set. Thus normalized formula (4) cannot be applied to (8) while retaining the old meaning of $\tau$.

### The spanning-tree coefficient after insertion

> [!info] Vertex insertion and trees
> **Theorem.** Replacing an arc of weight $q$ by two successive arcs of the same weight gives
>
> $$
> \boxed{\tau(G')=q\,\tau(G)}
> \tag{9}
> $$
>
> Each coefficient uses its own vertex set. Insertion into a unit arc preserves the coefficient.

> [!note]- Proof using directed trees
> **Proof.** Fix an old vertex as root $r$. For each original tree toward $r$, there are two cases.
>
> If it contains $a\to c$, replace that arc by $a\to b\to c$. The weight is multiplied by $q^2/q=q$.
>
> If the tree omits $a\to c$, add only $b\to c$. This attaches the new vertex and also multiplies the weight by $q$.
>
> The correspondence is reversible. Every new tree toward an old root must contain $b\to c$. If $a\to b$ is also present, contract the two-arc path to $a\to c$. Otherwise delete $b$ and its sole tree arc $b\to c$. Tree-weight sums therefore differ by factor $q$. Balance identifies each sum with its graph's common spanning-tree coefficient. $\square$

For a disconnected original graph, both sides of (9) vanish: insertion does not join components. Identity (8) also needs no connectedness.

### Check on a directed 2-cycle

The original $a\leftrightarrow c$ with weights $q$ has $\tau(G)=q$. Insertion produces $a\to b\to c\to a$ with weights $q$ and $\tau(G')=q^2$.

Check directly with $u=b-a$, $v=c-b$, so $c-a=u+v$ and $uv=(abc)$:

$$
M=e+q[u+v]^2,\qquad
M'=\bigl(e+q[u+v]^2\bigr)(e-q[u,v])
$$

The grade-two component is

$$
-q^2[(u+v)u,(u+v)v]
=-q^2[-uv,uv]=q^2[(abc)]^2
$$

This gives the same coefficient $q^2$. The negative sign of the variation form agrees with positive spanning-tree weights.

## Comparing the operations

Here $M$ is the original exponential. The first three rows retain the vertex set; the last enlarges it.

| Operation | Laplacian change | Variation factor | Incoming/outgoing weights and spanning-tree coefficient |
| --- | --- | --- | --- |
| Equal addition to opposite arcs | $t[(ab)]^2$ | $e+t[(ab)]^2$ | Both totals at $a,b$ increase by $t$; $\tau(G_t)$ is linear in $t$ |
| Reassigning two couplings | $t[(ab),(cd)]$ | $e+t[(ab),(cd)]$ | Every incoming and outgoing total is preserved; $\tau(G_t)$ is linear in $t$ |
| Adding a directed $k$-cycle | $tL_C$ | $\exp(tL_C)$, of degree $k-1$ in $t$ | Both totals at each cycle vertex increase by $t$. The degree of $\tau(G_t)$ is at most $k-1$ |
| Inserting a vertex into an arc of weight $q$ | $-q[(ab),(bc)]$ | $e-q[(ab),(bc)]$ | Old totals are preserved; both new totals are $q$; $\tau(G')=q\tau(G)$ |

Preserving balance keeps the calculation within boundary forms. The variation determines the complexity of $\exp(\Delta L)$; extracting the top grade gives the spanning-tree change. When the vertex count changes, the space dimension and coefficient-extraction functional must be tracked separately.

Equation (3) gives the bilinear form potential an algebraic meaning as the coefficient of a change in $\tau$. Its relation to the metric, symmetry, and circulation is developed in [[One-Way Resistance and Hitting Times]] and [[Resistance Geometry and Circulation]].

## One-way variation and loss of balance

This section uses the directional pairing and pair resistance defined in the metric notes. Here we compare potentials at different roots after balance is lost.

Now consider a change that leaves the class of balanced graphs. Let the original $G$ be connected, let $a\ne b$, and add an arc $a\to b$ of weight $t\ge0$ or increase its existing weight by $t$. Put

$$
\mathbf d=\mathbf e_a-\mathbf e_b,\qquad
\mathbf L(t)=\mathbf L+t\mathbf e_a\mathbf d^{\mathsf T}
$$

Here $\mathbf e_a,\mathbf e_b$ are unit coordinate columns. Balance is lost for $t>0$, so replace the common spanning-tree coefficient by individual rooted potentials

$$
\tau_i(t)=\det\mathbf L(t)_{\widehat i,\widehat i},\qquad
\tau_i(0)=\tau>0
$$

For the original balanced graph, use the bilinear potential $\beta(u,v)=P_M([u,v])=\mathbf v^{\mathsf T}\mathbf{Gr}\mathbf u$, where $\mathbf{Gr}=\mathbf L^+$. The first argument has role $\mathrm{out}$ and the second $\mathrm{in}$; see the [[The Gram Matrix and Directional Coordinates of a Balanced Graph#Sources and receivers|direction convention]]. For $v=b-a$, $w_i=a_i-a$, and $R_{ab}=\beta(v,v)>0$, define

$$
\theta_i^{\mathrm{out}}=\frac{\beta(w_i,v)}{R_{ab}},\qquad
\theta_i^{\mathrm{in}}=\frac{\beta(v,w_i)}{R_{ab}}
$$

These are the coefficients of $b$ in two affine projections of vertex $a_i$ onto line $ab$. In the corresponding role, the projection is $(1-\theta_i)a+\theta_i b$, with coefficient $1-\theta_i$ at $a$. The orthogonality conditions differ in argument order:

$$
\beta(w_i-\theta_i^{\mathrm{out}}v,v)=0,\qquad
\beta(v,w_i-\theta_i^{\mathrm{in}}v)=0
$$

> [!info] Rooted potentials after adding one arc
> **Theorem.** Under these assumptions, for every $t\ge0$,
>
> $$
> \boxed{\tau_i(t)=\tau\bigl(1+tR_{ab}\theta_i^{\mathrm{out}}\bigr)}
> \tag{10}
> $$
>
> In particular,
>
> $$
> \tau_a(t)=\tau,\qquad \tau_b(t)=\tau(1+tR_{ab}),\qquad
> \tau_a(t)\le\tau_i(t)\le\tau_b(t)
> $$
>
> The potential at the source $a$ stays unchanged. Other vertices may share the minimum with $a$ or the maximum with $b$.

> [!note]- Proof using rooted minors and the maximum principle
> **Proof.** A connected balanced graph with nonnegative weights is strongly connected, and adding an arc preserves this property. By the directed matrix-tree theorem, the column of principal minors satisfies $\mathbf L(t)^{\mathsf T}\boldsymbol\tau(t)=0$, and this kernel is one-dimensional. Deleting row and column $a$ removes the entire update, so $\tau_a(t)=\tau$.
>
> Put $\mathbf y=\mathbf{Gr}^{\mathsf T}\mathbf d$. Balance and the Green-matrix identities give
>
> $$
> \mathbf L^{\mathsf T}\mathbf y=\mathbf d,\qquad
> \mathbf L^{\mathsf T}\mathbf1=0
> $$
>
> The column $\mathbf s=\tau[\mathbf1+t(y_a\mathbf1-\mathbf y)]$ has $s_a=\tau$ and satisfies
>
> $$
> \mathbf L(t)^{\mathsf T}\mathbf s
> =-t\tau\mathbf d+t\mathbf d\,s_a=0
> $$
>
> Hence $\boldsymbol\tau(t)=\mathbf s$. Since $y_a-y_i=\beta(w_i,v)=R_{ab}\theta_i^{\mathrm{out}}$, this proves (10); the equality $y_a-y_b=R_{ab}$ gives $\tau_b(t)$.
>
> By balance, $\mathbf L^{\mathsf T}$ is the Laplacian of the graph with all arcs reversed. For $i\notin\{a,b\}$, the equation $\sum_j f_{ji}(y_i-y_j)=0$ says that the value is a weighted average over incoming neighbors. An internal maximum or minimum propagates along positive arcs to $a$ or $b$. The equations $(\mathbf L^{\mathsf T}\mathbf y)_a=1$ and $(\mathbf L^{\mathsf T}\mathbf y)_b=-1$ exclude a minimum at $a$ and a maximum at $b$. Thus $y_b\le y_i\le y_a$, giving $0\le\theta_i^{\mathrm{out}}\le1$ and the asserted bounds on $\tau_i(t)$. $\square$

For $t>0$, formula (10) is equivalent to

$$
\boxed{\frac{\tau_i(t)-\tau_a(t)}{\tau_b(t)-\tau_a(t)}
=\theta_i^{\mathrm{out}}}
$$

Thus normalized differences of rooted potentials reproduce the outgoing projection in the original balanced graph's metric. The perturbed digraph has one potential vector, determined by the left kernel of its Laplacian; the two projections correspond to the two argument roles of the original bilinear form. Their relation to problems for $\mathbf L$ and $\mathbf L^{\mathsf T}$ is explained in the [[Selected Vertices and the Dirichlet Problem#Two Dirichlet problems in a balanced graph|balanced-graph extension]], and their difference is measured by the [[Resistance Geometry and Circulation#Circulation and two projections onto a line|circulation potential]].

### Check on a directed 3-cycle

For the unit cycle $a\to b\to c\to a$, the original values are $\tau=R_{ab}=1$. Increasing the weight of $a\to b$ to $1+t$ gives

$$
\mathbf L(t)=
\begin{pmatrix}
1+t&-1-t&0\\
0&1&-1\\
-1&0&1
\end{pmatrix}
$$

Its three principal minors of order $2$ directly give $1$, $1+t$, and $1+t$, independently of (10). Projection coefficients are computed from the original bilinear form:

| Vertex | $\tau_i(t)$ | $\theta_i^{\mathrm{out}}$ | $\theta_i^{\mathrm{in}}$ |
| --- | --- | --- | --- |
| $a$ | $1$ | $0$ | $0$ |
| $b$ | $1+t$ | $1$ | $1$ |
| $c$ | $1+t$ | $1$ | $0$ |

Vertex $c$ shares the maximum rooted potential with $b$, whereas its incoming projection coincides with $a$. In a symmetric graph the two projections coincide, and this directional distinction disappears.

## Sources and connections

The variation identities follow from polyform multiplication; (10) is proved using the left Laplacian kernel and the maximum principle. Its principal-minor check is independent of the polyform derivation. [Reproducible examples](https://github.com/magin67/pmg-notes/tree/v5/checks/balanced) include single-arc variations on 12 weighted balanced graphs. Reference [1, §2.1] relates exterior powers to minors without symmetry assumptions; the proof of (9) uses the directed matrix-tree theorem [2].

1. M. L. Labbi. [On some algebraic identities and the exterior product of double forms](https://arxiv.org/abs/1112.1346). *Archivum Mathematicum* **49** (2013), 241-271. [DOI: 10.5817/AM2013-4-241](https://doi.org/10.5817/AM2013-4-241). §1.1: double-form multiplication; §2.1: exterior powers and minors.
2. A. Postnikov, notes by A. Lin. [Lecture 29: Proof of Directed Matrix Tree Theorem based on induction](https://ocw.mit.edu/courses/18-212-algebraic-combinatorics-spring-2019/4b3d3325c633bfb7fdea92ab6d6f6d1e_MIT18_212S19_lec29.pdf). *18.212 Algebraic Combinatorics*, 2019. The directed matrix-tree theorem.

Related library notes:

- [[Balanced Graphs and Spanning-Tree Potentials]]: balance, connectedness, rooted trees, and permutation digraphs.
- [[The Bilinear Laplacian of a Balanced Graph]]: affine-vector representations and reference vertices.
- [[The Laplacian Exponential of a Balanced Graph]]: the finite exponential, determinant coefficients, and directed forests.
- [[Variation of a Single Edge]]: symmetric variations, spanning-tree coefficients, and effective resistance.
- [[The Circulation Form]]: the skew-symmetric cycle part and its distinction from the full Laplacian.

