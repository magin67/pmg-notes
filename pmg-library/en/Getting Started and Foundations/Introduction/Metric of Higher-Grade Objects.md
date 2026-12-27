---
title: Metric of Higher-Grade Objects
date: 2026-10-06
updated: 2026-12-27
revision: 13
translated_revision: 15
status: draft
text_prepared_by: ChatGPT
translation_key: higher-grade-object-metric
lang: en
description: Extension of the inner product to boundaries at each grade. Mixed Gram determinants, norms, areas and volumes, and numerical evaluation of forms.
order: "9"
aliases:
  - "en/Introduction/Metric of Higher-Grade Objects"
---

Vector inner products compare directions. How can we compare two oriented triangles, for example triangles sharing a side? Their boundaries are products of two vectors. We define an inner product of these objects through the inner products of their constituent vectors, then extend the rule to every grade.

[[ru/Начало работы и основания/Введение/Метрика объектов высших грейдов|Русский]]

In [[Basic Objects and Operations of Polyform Algebra]], boundaries of grade $k$ form $\Lambda^kW$, where $W$ is the space of affine vectors. We compare structures within one grade; no inner product between different grades is introduced here.

The original metric on $W$ is assumed to be positive definite. For a graph, this is the resistance metric of a finite connected undirected graph with positive conductances on its existing edges. This note does not define a metric on the entire space of formal vertices $V$.

## A simplex and its boundary

Retain the [[Basic Objects and Operations of Polyform Algebra#The boundary operator|boundary and grade conventions]]: $\partial a=1$, $\partial1=0$, and parentheses for boundaries. For example, $[abc]$ is a simplex of grade $3$, while $(abc)=\partial[abc]$ is its boundary of grade $2$.

The exterior product

$$
(ab)(bc)=(ab)(ac)=(abc)
$$

gives the triangle boundary. Here its norm will measure the squared area of the parallelogram spanned by $(ab),(ac)$, namely $4S_{abc}^2$. It is not the triangle perimeter: side lengths are not added. We define the norm below and derive this relation to area.

## The inner product within one grade

Begin with two products $u_1u_2$ and $v_1v_2$. Define their inner product by

$$
(u_1u_2)\cdot(v_1v_2)
=(u_1\cdot v_1)(u_2\cdot v_2)-(u_1\cdot v_2)(u_2\cdot v_1)
$$

When the two vector pairs coincide, the right-hand side is the Gram determinant, already familiar as the squared area of a parallelogram. Exchanging $u_1,u_2$ reverses the sign, just as it reverses the exterior product. The general formula preserves these properties.

An exterior structure is called decomposable if it can be represented as a single product of vectors. Let

$$
X=u_1 \cdots u_k,\qquad
Y=v_1 \cdots v_k,\qquad u_i,v_i\in W
$$

> [!info] The induced inner product
> **Definition.** For decomposable structures of grade $k$, set
>
> $$
> X\cdot Y=\det(u_i\cdot v_j)_{i,j=1}^k
> \tag{1}
> $$
>
> The right-hand side is called the mixed Gram determinant. The rule extends to linear combinations of decomposable objects by bilinearity:
>
> $$
> \left(\sum_\alpha s_\alpha X_\alpha\right)\cdot
> \left(\sum_\beta t_\beta Y_\beta\right)
> =\sum_{\alpha,\beta}s_\alpha t_\beta(X_\alpha\cdot Y_\beta)
> $$

For $k=1$, this is the original metric on $W$. For $k=0$, the inner product of scalars is their ordinary product; in particular, $1\cdot1=1$.

> [!info] Well-definedness and positivity
> **Theorem.** Formula (1) and its bilinear extension define a unique positive definite inner product on $\Lambda^kW$. The result depends on the objects $X,Y$, rather than on the chosen decomposition into exterior products.

> [!note]- Proof
> **Proof.** Choose an orthonormal basis $w_1,\ldots,w_d$ of $W$. The products
>
> $$
> \prod_{i\in I}w_i,\qquad I\subseteq\{1,\ldots,d\},\quad |I|=k
> $$
>
> taken in increasing order of $i$ form a basis of $\Lambda^kW$. Declare this basis orthonormal. This defines a positive definite inner product on all linear combinations.
>
> If $U$ and $V$ contain the coordinate columns of $u_i$ and $v_i$, then the coordinates of the decomposable objects $X$ and $Y$ in this exterior basis are the corresponding minors of $U$ and $V$. By the Cauchy-Binet formula, the sum of the products of these minors is $\det(U^{\mathsf T}V)$, the right-hand side of (1).
>
> Thus (1) agrees with the defined inner product and is independent of the representation of the object. Decomposable objects span $\Lambda^kW$, so the bilinear extension is unique. $\square$

## Norm and volume

> [!info] The norm of an object
> **Definition.** For a boundary $X$, write
>
> $$
> X^2=X\cdot X=\|X\|^2
> $$
>
> In PMG, this number is the **norm**, or quadratic norm; in the resistance metric, it is also called the resistance norm. The quantity $\|X\|=\sqrt{X^2}$ is the **linear norm**, which on $\Lambda^kW$ agrees with the usual Euclidean norm. The number $X^2$ differs from the exterior product $X\wedge X$ and from the formal quadratic form $[X]^2$. When needed, the product of an object with itself is written explicitly as $X\wedge X$.

For a decomposable object $X=u_1 \cdots u_k$, formula (1) gives

$$
X^2=\det(u_i\cdot u_j)_{i,j=1}^k=V_{\parallel}^2
\tag{2}
$$

Here $V_{\parallel}$ is the $k$-dimensional volume of the parallelotope spanned by the vectors $u_i$. It is zero when those vectors are linearly dependent. Positive definiteness gives $X^2=0$ if and only if $X=0$, including for nondecomposable exterior structures.

For a general object, the norm is computed using the bilinear extension. For example, if $X,Y$ have the same grade, then

$$
(X+Y)^2=X^2+2X\cdot Y+Y^2
$$

A general linear combination of exterior products need not be representable by a single parallelotope. Its norm is defined independently of such a geometric interpretation.

## Two triangles with a common side

Consider points $a,b,c,d$ in an affine space whose vector space is $W$. These points need not be base vertices of the graph. Set

$$
u=(ab),\qquad v=(ac),\qquad w=(ad)
$$

The triangle boundaries are $X=(abc)=u v$ and $Y=(abd)=u w$. By (1),

$$
(abc)\cdot(abd)
=\det\begin{pmatrix}u^2&u\cdot w\\v\cdot u&v\cdot w\end{pmatrix}
=u^2(v\cdot w)-(u\cdot v)(u\cdot w)
\tag{3}
$$

![Two triangles sharing a side](images/Metric%20of%20Higher-Grade%20Objects%20-%20two%20triangles.svg)

The figure shows general Euclidean configurations. Its planar case does not represent four distinct base vertices of a resistance simplex: such vertices are affinely independent.

For $u\ne0$, decompose $v$ and $w$ into components parallel and perpendicular to $u$. Denoting the perpendicular components by $v_\perp,w_\perp$, formula (3) gives

$$
(abc)\cdot(abd)=u^2(v_\perp\cdot w_\perp)
$$

For nondegenerate triangles in the same plane, the sign is positive when $c,d$ lie on the same side of the line $ab$, and negative when they lie on opposite sides. In higher-dimensional space, the inner product is zero when the transverse directions $v_\perp,w_\perp$ are orthogonal.

> [!example] Orthogonal boundaries of grade two
> Let $u,v,w$ be orthonormal affine vectors, and set $b=a+u$, $c=a+v$, $d=a+w$. Then
>
> $$
> (abc)^2=(abd)^2=1,\qquad (abc)\cdot(abd)=0
> $$
>
> Both boundaries are nonzero and orthogonal. The triangles each have area $1/2$.

Reversing the orientation of one boundary changes the sign of the mixed inner product but preserves its norm. Reversing both orientations also preserves the mixed inner product.

The [[en/PythonExamples/Example - Unit Triangle Geometry#Two boundaries and the volume of a tetrahedron|tetrahedron Python example]] computes the mixed inner product and checks the sign change under orientation reversal.

## A common factor and the Plücker relations

Any two boundaries of the same grade have an inner product. One mixed Gram determinant (1) suffices for decomposable boundaries, and bilinearity gives the value for linear combinations. The common side in example (3) also allows the **polar form** to be expressed in terms of squares of decomposable boundaries.

Let $X,Y$ be nonzero decomposable boundaries of grade 2. For a bivector $Z$, the Plücker relations can be written as $Z\wedge Z=0$. They characterize the bivectors that can be written as $p\wedge q$. Both $X$ and $Y$ satisfy these relations individually. Polarization raises the question of whether their sum $X+Y$ also satisfies them.

> [!info] When squares of decomposable boundaries suffice
> If $X=u\wedge v$ and $Y=u\wedge w$, then $X+Y=u\wedge(v+w)$. Thus all three squares in the polarization identity
>
> $$
> \{X,Y\}=[X+Y]^2-[X]^2-[Y]^2
> $$
>
> have decomposable arguments. If there is no common vector factor, the identity still holds, but $X+Y$ cannot be written as a single exterior product. In this case the form $\{X,Y\}$ itself cannot be expressed as a linear combination of squares of decomposable boundaries.

> [!note]- Why a common factor is necessary
> In the absence of a common factor, the planes of the two bivectors intersect only at zero. The four vectors in their factorizations are therefore linearly independent and $X\wedge Y\ne0$. For the sum we get $(X+Y)\wedge(X+Y)=2X\wedge Y\ne0$. To check the claim about forms, apply the linear map $[U,V]\mapsto U\wedge V$. It sends each square $[Z]^2$ of a decomposable boundary to zero, while $\{X,Y\}=[X,Y]+[Y,X]$ maps to $2X\wedge Y\ne0$. $\square$

> [!example] Two boundaries without a common side
> Take $X=(abc)$ and $Y=(def)$ on the unit path $a-d-b-e-c-f$. The four vectors $(ab),(bc),(de),(ef)$ are linearly independent. The signed lengths of the pairwise path intersections suffice to compute the number $X\cdot Y$. For example, the paths $a\to b$ and $d\to e$ traverse the edge $d\to b$ in the same direction. Formula (1) gives
>
> $$
> X\cdot Y=
> \det\begin{pmatrix}(ab)\cdot(de)&(ab)\cdot(ef)\\(bc)\cdot(de)&(bc)\cdot(ef)\end{pmatrix}
> =\det\begin{pmatrix}1&0\\1&1\end{pmatrix}=1
> $$

## Areas and volumes of simplices

A simplex boundary is expressed through vectors based at one vertex:

$$
(a_0\ldots a_k)=(a_1-a_0) \cdots (a_k-a_0)
$$

Its norm is the squared volume of the corresponding parallelotope. Denote the simplex volume by $V_\triangle$. It is $1/k!$ times the parallelotope volume, so

$$
V_\triangle^2=\frac{(a_0\ldots a_k)^2}{(k!)^2}
\tag{4}
$$

For a triangle and a tetrahedron,

$$
S_{abc}^2=\frac14(abc)^2,\qquad
V_{abcd}^2=\frac1{36}(abcd)^2
$$

Formula (4) computes the geometric volume of a simplex from the norm of its boundary. It does not define a norm of the formal object $[a_0\ldots a_k]$ in $\Lambda^{k+1}V$.

> [!example] The resistance triangle of $K_3$
> For $K_3$ with unit conductances, $(ab)^2=(ac)^2=2/3$ and $(ab)\cdot(ac)=1/3$. Hence
>
> $$
> (abc)^2=\det\begin{pmatrix}\frac23&\frac13\\\frac13&\frac23\end{pmatrix}
> =\frac13,\qquad S_{abc}^2=\frac1{12}
> $$
>
> This agrees with the calculation in [[From Lengths to Areas and Volumes]].

## Numerical evaluation of forms

Forms, their transposition, and polarization were defined in [[Basic Objects and Operations of Polyform Algebra#Forms: bilinearity and basic operations|the section on forms and bilinearity]]. Once the metric is specified, a form on boundaries $[X,Y]$ is assigned the numerical value $X\cdot Y$. Evaluation extends linearly to forms of a fixed grade.

| Formal object | Numerical evaluation |
|---|---|
| $[X,Y]$ | $X\cdot Y$ |
| $[X]^2=[X,X]$ | $X^2=\|X\|^2$ |
| $[Y,X]$ | $Y\cdot X=X\cdot Y$ |
| $\{X,Y\}=[X,Y]+[Y,X]$ | $2X\cdot Y$ |
| $e=[1,1]$ | $1$ |

Symmetry of the numerical evaluation does not imply equality of the forms $[X,Y]$ and $[Y,X]$. In particular, their difference may be a nonzero form with zero evaluation.

The product of two forms follows the same multiplication rule

$$
[X,Y][A,B]=[X A,Y B]
$$

Its numerical evaluation is $(X A)\cdot(Y B)$. For vectors of grade one, formula (1) gives

$$
(X A)\cdot(Y B)
=(X\cdot Y)(A\cdot B)-(X\cdot B)(A\cdot Y)
$$

Thus the evaluation of a product of forms is generally not the product of their evaluations. For example,

$$
[(ab)]^2[(ac)]^2=[(abc)]^2
$$

The evaluation of the right-hand side is $(abc)^2$, determined by (2), rather than the product $(ab)^2(ac)^2$.

> [!example] Two different numbers for unit-conductance $K_3$
> Using the values computed above,
>
> $$
> (ab)^2(ac)^2=\frac23\cdot\frac23=\frac49
> $$
>
> Multiplying the forms first and then evaluating the result instead gives
>
> $$
> (abc)^2=(ab)^2(ac)^2-\bigl((ab)\cdot(ac)\bigr)^2
> =\frac49-\frac19=\frac13
> $$
>
> The difference accounts for the angle between the vectors. Thus evaluation is linear, but does not preserve the product of forms.

## Further reading

The note [[Laplacian Exponential]] collects products of coupling forms by grade into a single polyform. It will prove that evaluating a form using the induced metric agrees with normalized extraction of the highest-grade coefficient from its product with the Laplacian exponential.

In [[Further Reading for the PMG Introductory Series|the reading recommendations]], sources [7] and [8] cover exterior powers, bilinear forms, and Gram determinants; the geometry of the resistance simplex is discussed in [4].
