# Equality in the two-arc estimate

In the [two-arc case](chords.md) equality in (1) forces the sphere to be round. Here is a direct version of [Pu's averaging argument](https://u.cs.biu.ac.il/~katzmik/egreg826.pdf#page=172) that includes the regularity of the gluing.

Use either disk $D$ bounded by the isometric geodesic circle of length two. Form a sphere $S$ from two copies by gluing each boundary parameter $s$ on the first to $s+1$ on the second, modulo two. Exchanging the copies by the identity of the original disks induces a fixed-point-free orientation-reversing involution $J$ that preserves the metric. In boundary normal coordinates the metric is $dr^2+G(s,r)^2ds^2$ with $G(s,0)=1$ and $G_r(s,0)=0$ because the seam is geodesic. The signed normal coordinate on the glued surface therefore gives a $C^{1,1}$ metric, even with the shift on the second side.

If $p$ lies on the seam, every rectifiable path in $S$ from $p$ to $Jp$ has length at least one. Parametrize by arclength and replace every excursion off the seam by a shorter or equal seam arc at constant speed. This is possible since the excursion lies in a single copy and its endpoints have intrinsic distance there equal to their shorter seam distance. Replacing finitely many excursions never increases length. The replacements converge uniformly as we exhaust the countably many excursions, since the lengths of the remaining excursion intervals tend uniformly to zero. The limiting path lies on the seam and has length at least one, given by its variation in the arclength parameter. Lower semicontinuity of length proves the claim.

Use oriented isothermal charts on $S$, available already for $C^{1,\alpha}$ metrics by [DeTurck and Kazdan, Lemma 1.2 and the following paragraph](https://www.numdam.org/item/10.24033/asens.1405.pdf#page=4). By uniformization $S$ has metric $f^2g_0$ with $g_0$ the unit round sphere and $f$ positive continuous. We may choose coordinates making $J$ antipodal. Indeed it is antiholomorphic. Sending an exchanged pair to $0,\infty$ makes it $z\mapsto c/\bar z$, with $c$ real by the involution condition and negative by freeness. Rescaling gives $c=-1$.

Every round great circle meets the seam since it is $J$-invariant and $J$ exchanges the two components of the complement. Splitting at a seam point and its antipode shows that each such circle has metric length at least two. Averaging over rotations, with brackets denoting normalized round area average, gives $2\pi\langle f\rangle\ge2$. Hence
$$
      2\operatorname{area}(D)=4\pi\langle f^2\rangle
                \ge 4\pi\langle f\rangle^2\ge 4/\pi.
$$
Equality requires $f\equiv1/\pi$. If equality holds in (1), this applies separately to both disks. Each original open disk then has curvature $\pi^2$, hence by continuity so does the original smooth sphere. It is round by the classification of complete simply connected constant-curvature surfaces.
