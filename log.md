# Research and audit record · 27 December 2026

## Choice and comparison

[PC-10092](https://openrsi.foundation/openrsi-physics/commons/p/PC-010092/) is an open expert-review problem. We found no specific earlier submission in the catalog or the live issue search, including both forms of the identifier. The goal is the full sharp constant on the class of smooth positively curved spheres. [Montezuma and Ribeiro](https://arxiv.org/abs/2611.05315) prove the sharp comparison under additional hypotheses. Their general positive-curvature estimate uses the length of a closed geodesic. The possibility of instead using the geometry of the minimizing arcs directly suggested that improving the general bound was feasible, even if the exact supremum remained out of reach.

## Route

The [earlier critical point result](https://arxiv.org/abs/2503.12477) and its formulation in Theorem 2.3 of the diastolic paper reduce the alternatives to two or three balancing arcs. We checked the distinction between the width of pairs and the Birkhoff width, also in [Ambrozio, Miranda and Montezuma, §6](https://arxiv.org/abs/2607.12979). In the two-arc case marking a specific point in the collar construction rules out shortcuts. This permits hemisphere filling and a rigidity argument by conformal averaging.

For three arcs we first considered transverse loops with one point on each arc. Contracting the adjacent regions needs compatible marks. Cutting just one digon and allowing a pause at both ends of a transverse chord makes the mark run along the opposite arc. If no pair there realizes at least the width, the four contractions fit together. An initial estimate using distances along the graph was weak. Squared distance comparison on adjacent digons improves it, and bounding the parameter of the obstructing point by applying comparison inside the cut digon improves it further.

The only finite calculation in the proof is an upper enclosure of an explicit continuous function. Exploratory maximization in the unsimplified loss expression in (7) and midpoint integration suggested an area bound near 0.91261 at width one. The integer implementation in [check.py](check.py) uses a uniform partition and outward bounds throughout.

## Review

We checked the two angles at every pole in each digon under consideration, inward convexity at truncations, both strict triangle perimeter inequalities, boundary pauses, all collar distances, and the two mapping degrees including the tree factorization. The separate equality proof was checked for the shifted gluing, arbitrary rectifiable excursions and the involution under uniformization. We checked the intrinsic metrics in (4), the sign of each extrapolation, both sides of (5), the factor in (6), the loss identity in (7) and the coarea argument at levels crossing the cut locus. We clarified that the disk contraction includes the boundary, as in the source's application.

An independent internal reading included evaluation of the rational bounds with the strip maximum taken before rounding, obtaining $24488648026029559/26843545600000000$ at the chosen resolution. Repeating the complete argument and the integer verification after integration gave the stated lower bound in (8) and no outstanding discrepancy. This is a proposed proof for external review. It does not settle the sharp coefficient in the three-arc case.
