# A chord obstruction at the first positive critical distance

Normalize the width $W_d$ to one. Write $M$ for the smooth positively curved sphere, $d$ for ambient distance, and $X,Y$ for a width pair. We use [Montezuma and Ribeiro, Diastolic inequalities, §2](https://arxiv.org/pdf/2611.05315#page=5), abbreviated MR. In particular:

* By MR Theorem 2.3 there are two or three distinct minimizing unit-speed arcs from $X$ to $Y$ on $[0,1]$ whose tangent vectors balance at each end with strictly positive weights. See also [the critical point theorem, Theorem 1.8](https://arxiv.org/abs/2503.12477).
* By MR Definition 2.4 and Proposition 2.5 a disk bounded by a simple locally convex polygon of geodesics admits a degree-one disk parametrization with its boundary parametrized once and concentric circles of length at most the perimeter. The convexity needed here means that nearby boundary points have their short minimizing segment in the closed disk. Here and in the disk parametrization we take the closed region including its stated boundary image, as in MR Lemma 2.6. For the polygons below the interior angles are strictly below $\pi$. Along a side this property follows in a normal convex neighborhood, and at a corner it follows by intersecting the two local geodesic half-disks. Indeed a short minimizing arc cannot cross and then recross the same geodesic in such a neighborhood. Positive curvature excludes stable closed geodesics by constant normal variation.

A sphere of **ordered** pairs $(f,g)$ with degrees $(1,0)$ supplies a sweepout by forgetting order. The degree classification deforms the maps separately to an orientation-preserving diffeomorphism and a constant. We will also use this with the domain orientation chosen to give degree one. Compactness forbids such a construction with all distances strictly below one.

## The two-arc case

The two arcs form a smooth simple closed geodesic of length two. Smoothness follows from balance, and distinct minimizers have disjoint interiors, since at a meeting point one could splice the arcs and a minimizing curve has no corner. We claim the circle is **isometric** for ambient distance.

Suppose two opposite points along it have distance less than one. Fix the first point $p$. All circle points have distance strictly less than one from $p$, by the shorter boundary arcs for points other than its opposite. Use the proof of [MR Lemma 2.6](https://arxiv.org/pdf/2611.05315#page=6), choosing $p$ as the marked point. More explicitly, on both sides take a small parallel collar about the geodesic. Nonzero sufficiently close parallels have length less than two and bound locally convex disks on the sides away from the geodesic. Indeed in normal coordinates the tangential metric factor starts at one, has zero initial derivative and second derivative equal to minus curvature at the central curve. It decreases away from that curve. The geodesic curvature of each parallel thus points into the corresponding disk. On the collar use the parallel point as first coordinate and the moving mark at the same normal distance as second coordinate. All distances are strictly below one. Fill each remaining disk by MR Proposition 2.5 with the mark moving on one fixed radius in the parameter disk, so the distance is at most half the shorter perimeter there. The first coordinate has degree one by gluing, the second factors through an interval, a contradiction.

Thus opposite distances are one. Any subarc of length at most one lies in a minimizing half-circle. Both disks are therefore fillings of the length-two metric circle with no boundary shortcuts. Each has area at least $2/\pi$ by the hemisphere filling inequality. For example apply [Ivanov, Theorem 1](https://arxiv.org/abs/0910.2257) to the round hemisphere of radius $1/\pi$, whose interior geodesics are minimizing. This yields
$$
                          \operatorname{area}(M)\ge 4/\pi.          \tag{1}
$$
This argument needs no antipodal isometry of $M$ and no pinching. The [equality argument](rigidity.md) gives another proof of (1) and the roundness conclusion.

## Three arcs

Write the arcs as $A_1,A_2,A_3$. They make a theta graph. At each pole the three outgoing directions cut out angles strictly below $\pi$. Otherwise they lie in a closed semicircle and a positive balance forces all three onto one line, impossible for distinct directions. Write $D_i$ for the closed digon between $A_j$ and $A_k$ missing the interior of $A_i$, where $\{i,j,k\}=\{1,2,3\}$. Each digon is locally convex.

Take $0<t<1$. Let $B=A_j(t)$, $C=A_k(t)$, and take **any** shortest chord $L$ from $B$ to $C$ in the intrinsic metric of $D_i$. Such curves exist by compactness. Local convexity makes this a geodesic, and it lies in the interior except for the endpoints. Tangency would force a coincident side and the angles at the poles exclude passage through them. Its length $c$ satisfies
$$
                         c<2\min(t,1-t)
$$
by shortening the paths through the corners. The chord splits $D_i$ into two locally convex triangles of perimeters $2t+c$ and $2(1-t)+c$, both strictly below two.

**Chord obstruction.** There exist $q\in L$ and $s\in[0,1]$ with
$$
                             d(q,A_i(s))\ge1.                     \tag{2}
$$

To prove this, suppose every such distance is strictly below one. We give an ordered sweepout with all distances below one.

1. In the triangle towards $X$ use its disk parametrization from MR for the first coordinate, and as second coordinate the moving mark on a radius starting at $X$ on the boundary and ending at the center of the parameter disk. Thus the second coordinate is constant $X$ over the whole boundary. The distance is less than one by the perimeter bound. Do the same for the other triangle with $Y$.
2. Insert the rectangle $L\times[0,1]$ between these triangles, with pair $(q,A_i(s))$. Its long edges match the triangle data by construction. Its two other edges at $B,C$ will be included in the boundaries of the two remaining disks. By the supposition all these pairs have distance below one.
3. On the arc $A_i$ use the diagonal pair $(A_i(u),A_i(u))$. We now have boundary pairs for each of the two remaining digons. For instance on the one with sides $A_j,A_i$, the first coordinate goes from $X$ to $B$ on $A_j$, pauses at $B$ while the second runs from $X$ to $Y$ along $A_i$, continues to $Y$ on $A_j$, then returns along $A_i$. The second coordinate on the two unpaused parts of $A_j$ is $X,Y$ respectively. All boundary distances are strictly below one.

   Extend through a collar, keeping the first coordinate fixed and interpolating the parameter of the second along $A_i$ to $1/2$. For any interior point of $A_i$, its distance to every point on either side is less than one. Indeed the shorter route via the poles has length at most one, with a strict shortcut at the intervening corner if needed, and on $A_i$ itself this follows by parameters. At the two poles the boundary pairs were diagonal. Thus interpolation is allowed. With the second point now fixed at $A_i(1/2)$, remove the pause in the boundary parametrization continuously.

   To fill the digon, truncate a tiny corner at $X$ by the minimizing segment between two nearby side points in a convex neighborhood. The remaining polygon is locally convex with perimeter strictly less than two. The boundary homotopy to that polygon can use the truncations of increasing size starting at zero, with the mark fixed, since the changed parts stay near $X$. Keep the mark on the uncut part. Apply MR Proposition 2.5 to this polygon with the mark following a radius as in step 1. Apply the same construction to the other digon.

The two triangles joined by the rectangle form a disk. Attaching the other two disks along the indicated boundary arcs and their common side gives a sphere. The first coordinate has degree one. Indeed the inserted rectangle collapses onto $L$, and the interiors of the original triangles are covered with relative degree one by the triangle maps, with no other contribution there. The second coordinate factors through a tree consisting of an interval parametrizing $A_i$ and four attached intervals parametrizing the four radial marks. This gives degree zero without any regularity assumption on the images of those paths. The contradiction proves (2).
