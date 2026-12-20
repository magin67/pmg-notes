---
title: "Hexagonal Assemblies"
date: 2026-12-20
updated: 2026-12-20
revision: 1
translated_revision: 1
status: published
text_prepared_by: ChatGPT
lang: en
translation_key: hex-assemblies-guide
order: 0
description: "Which data from the vector toponome of an assembly recover the vector toponome of its core graph, and where the known bounds end."
tags: [gluing, forests-and-spanning-trees, reconstruction, boundary-data]
---

Two assemblies of ten hexagons have vector toponomes of the same degree, with equal values at $-1$ and equal first and second derivatives there. Yet one core graph has 55 spanning trees and the other has 56. Why does the first derivative suffice with two independent cycles, while three cycles allow such a pair?

[[ru/Преобразования и сочленения графов/Гексагональные сборки/Гексагональные сборки|Русский]] · [[en/Graph Transformations and Gluing/Graph Transformations and Gluing|Section]]

## Two graphs and one question

The assembly $G$ consists of hexagons glued along edges. In the core graph $H$ each hexagon becomes a vertex and each seam becomes an edge. The vector toponome $F_G(t)$ counts all forests by the number of edges, including the empty forest. The goal is to recover $F_H(t)$, in particular its leading coefficient $\tau(H)$. With unit edge weights this is the spanning-tree count.

> [!info] Data needed from the assembly
> Suppose the cycle rank of $H$ and the degree of $F_G$ are known. With one cycle the value $F_G(-1)$ suffices. With two independent cycles we also need the first derivative. The lengths are unrestricted. With three independent cycles derivatives through order three suffice when at most 24 distinct edges lie on cycles. In the same range the value and first derivative suffice without twists.

## Reading order

1. [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Recovering the Toponome of the Core Graph|Recovering the Toponome of the Core Graph]]. The model, the bridge rule, a single ring and an overview. Two assemblies of six hexagons show why the derivative is necessary.
2. [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Trees of Cores and the Subgraph Component Polynomial|Trees of Cores and the Subgraph Component Polynomial]]. Grade 14 reveals the number of branching vertices. The bridge rule and planar duality are enough background.

### Two independent cycles

3. [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Reconstruction and the First Derivative|Two Cycles - Reconstruction and the First Derivative]]. Two types of core graphs, spanning-tree counts and a reconstruction algorithm. The three-path graph has three simple cycles but only two independent cycles.
4. [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Separating the Lengths|Two Cycles - Separating the Lengths]]. A finite check for unbounded lengths. This step proves that the list of coincidences is exhaustive.
5. [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Two Cycles - Checking the Proof|Two Cycles - Checking the Proof]]. A second calculation using boundary partitions, a separate arithmetic check and a short argument distinguishing the two types modulo 3.

### Three independent cycles

6. [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Three Cycles - A Counterexample on Ten Hexagons|Three Cycles - A Counterexample on Ten Hexagons]]. Both assemblies are specified explicitly. The construction extends to every size from ten cores onwards. Minimality is checked separately.
7. [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Three Cycles - How Many Derivatives Suffice|Three Cycles - How Many Derivatives Suffice]]. Enumeration for a bounded cyclic part and a formula that handles trees of arbitrary size.

### Comparison with the literature

8. [[en/Graph Transformations and Gluing/Hexagonal Assemblies/Direct and Inverse Problems in the Literature|Direct and Inverse Problems in the Literature]]. Connections with Tutte and flow polynomials, known specializations and the limits of claims about priority.

## Sources of the results

| Result | Source or derivation | Role in PMG | Novelty |
|---|---|---|---|
| Chain invariance and ring formulas | Došlić, Dobrynin and Vesnin, Chang and Shrock | Starting point for the inverse problem | Known results and specializations |
| Trees and grade 14 | Duality and a substitution in the subgraph component polynomial | Branching count | Priority unconfirmed |
| Two cycles with unrestricted lengths | Length separation and the first derivative | Recovery of the entire $F_H$ | No direct counterpart found in the works examined |
| Three cycles | Explicit pair and hexagon insertion | Limit of reconstruction using two derivatives | Priority unconfirmed |
| Up to 24 edges on cycles | Bridge formula and finite enumeration | Sharp orders in two classes | Enumeration awaits independent review |

## Code and reproduction

Both language versions use the same [eight programs and instructions](https://github.com/magin67/pmg-notes/tree/v5/checks/hex-assemblies). The two six-hexagon examples take the number of cores $N$ and the parameters $B=-F_G(-1)$ and $C=|E(G)|B-F'_G(-1)$. Run these commands in the program directory.

```powershell
python -B recover_bicyclic.py 6 648 1620
python -B recover_bicyclic.py 6 648 2872
```

The outputs give 9 and 8 spanning trees. The checks rely on `assert` statements, so run Python without optimization.

## Related topics and open questions

The series [[en/Graph Transformations and Gluing/Chains of cores/Chains of Cores|Chains of Cores]] explains which changes of seam positions preserve the cycle matroid. The series [[en/Graph Transformations and Gluing/Spectra of Isomers/Spectra of Isomers - Results and Open Questions|Spectra of Isomers]] studies a different problem, including the recovery of bends from the vertex toponome. The section [[en/Invariants, Decompositions, and Spectra/Invariants, Decompositions, and Spectra|Invariants, Decompositions, and Spectra]] collects other reconstruction problems for graph invariants.

- Can the bound on edges lying on cycles be removed at rank three? This is a separate question for general and untwisted assemblies.
- Can the full polynomial $F_G$ coincide for two assemblies with different $F_H$? The assemblies with 55 and 56 spanning trees in their core graphs have different full polynomials.
- What changes if other polygons replace hexagons while seams remain disjoint?
