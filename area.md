# From the obstruction to an area estimate

Use the [three arcs and the chord obstruction](chords.md). We work at width one and show
$$
                          \operatorname{area}(M)>114/125.         \tag{3}
$$

## 1. Comparison

Each closed digon with its intrinsic distance is a compact geodesic space of Alexandrov curvature at least zero. Indeed local convexity gives this locally, then use [Alexander, Kapovitch and Petrunin, Theorem 8.31](https://arxiv.org/pdf/1903.08539#page=95). In that metric, for a fixed point $Q$ and any unit-speed minimizing segment $A$, the function
$$
                   v\longmapsto d_D(Q,A(v))^2-v^2               \tag{4}
$$
is concave. This is precisely comparison with the Euclidean triangle on the two endpoints of any subsegment and $Q$, since the distance to the intermediate point is at least the Euclidean comparison distance. Boundary sides and shortest intrinsic chords are permitted. All distances in applications of (4) are intrinsic to the indicated digon and give upper bounds on ambient distances.

Take $0<t\le1/2$. Write $c_i=c_i(t)$ for the shortest intrinsic chord length between the points of parameter $t$ in $D_i$. Put
$$
 r_i=\frac{c_i}{2t}\in(0,1),\qquad a=1-t,\qquad
 m_i=\sqrt{a^2+(1-a^2)r_i^2}.
$$
Fix $i$ and use $B,C,L,q,s$ from (2). We claim
$$
                            |s-t|\le m_i-t .                     \tag{5}
$$
Put $u$ equal to the shorter of the lengths from $q$ to the endpoints on $L$, say from $B$. Along $L$, formula (4) gives
$$
 d_{D_i}(X,q)^2\ge t^2-u(c_i-u),\qquad
 d_{D_i}(Y,q)^2\ge a^2-u(c_i-u).
$$
The side through $B$ has intrinsic distances $t,a$ from $B$ to the poles. Apply (4) with $Q=q$ along this side, extrapolating from $0,t$ to $1$ and in reverse. This gives
$$
 \begin{aligned}
 d_{D_i}(Y,q)^2 &\le a^2+u^2+(a/t)c_i u\le m_i^2,\\
 d_{D_i}(X,q)^2 &\le t^2+u^2+(t/a)c_i u\le m_i^2.
 \end{aligned}
$$
For instance, for the first bound, the slope from $t$ to $1$ for (4) is at most the slope from $0$ to $t$, and $u\le t r_i$. The second bound uses $t\le a$. By paths through $X,Y$, inequality (2) forces $1-m_i\le s\le m_i$, proving (5).

Now $B$ and $A_i(s)$ belong to the sides of $D_k$. Use (4) in $D_k$ with $Q=B$ on the side $A_i$, extrapolating from $0,t$ if $s\ge t$, and from $1,t$ if $s<t$. We obtain
$$
 \begin{aligned}
 d(B,A_i(s))^2 &\le (s-t)^2+
   c_k^2\begin{cases}s/t &s\ge t,\\(1-s)/a&s<t\end{cases}\\
 &\le (m_i-t)^2+4t m_i r_k^2 .
 \end{aligned}
$$
Indeed both factors are at most $1+|s-t|/t$. The analogous estimate for $C$ uses $D_j$ and $r_j$. The two paths from $q$ via $B,C$ have combined chord length $c_i$. Thus by (2),
$$
  2-c_i\le d(B,A_i(s))+d(C,A_i(s)).
$$
Square, use the sum-of-squares bound and divide by four. It follows that
$$
          (1-t r_i)^2\le (m_i-t)^2+2t m_i(r_j^2+r_k^2).            \tag{6}
$$

## 2. A scalar inequality

Choose $r_i=x$ smallest and write $r_j=y,r_k=z$, $m=m_i$. Rearranging (6),
$$
      y^2+z^2\ \ge\ 1+\frac{a(1-x^2)-x}{m}.
$$
For $x\le v\le1$, $v^2\le(1+x)v-x$. Adding this upper estimate for $y,z$ yields
$$
 \begin{aligned}
 x+y+z &\ge 2-\frac{(m-a)(1-x)+(1-m)x/(1+x)}{m}\\
       &=2-t F(t,x),\\
 F(t,x)&=\frac{(1+a)x(1-x)}{m}
              \left(\frac1{1+m}+\frac{x}{m+a}\right).            \tag{7}
 \end{aligned}
$$
Here $m^2=a^2+(1-a^2)x^2$. No restriction on $x$ beyond $[0,1]$ is needed for bounding $F$.

## 3. Slicing the digons

In each digon apply coarea to the ambient distance to $X$, a 1-Lipschitz function. For each $0<t<1$ its level contains a connected compact set joining the two boundary points at parameter $t$. To see this, approximate the distance function uniformly on a parameter disk by piecewise linear functions with boundary values the linear arclength parameters on the two sides. One can use a planar diamond with the left and right vertices corresponding to the poles and the upper and lower vertices to side midpoints. Avoid the level $t$ at vertices by a slight change of the level tending to $t$. The level arcs have precisely two boundary endpoints and so one arc joins them. Take a Hausdorff limit of such arcs. It is connected, lies on the desired level and contains the two prescribed endpoints.

Consequently the one-dimensional Hausdorff measure of that level is at least $c_i(t)$, since the intrinsic distance from one endpoint covers the whole interval $[0,c_i(t)]$ on the connected set. Intrinsic and ambient metrics agree locally by local convexity. Boundary curves have zero area, and the function $c_i$ is continuous by the triangle inequality. Hence
$$
 \operatorname{area}(M)\ge\int_0^1\sum_i c_i(t)\,dt
   \ \ge\ 1-4\int_0^{1/2} t^2 \max_{0\le x\le1} F(t,x)\,dt .      \tag{8}
$$
For the second half of the integral apply (7) from the other pole, with parameter $1-t$. No symmetry of the metric is assumed.

## 4. Integer verification

The following enclosure of (8) is implemented in [check.py](check.py). Partition the rectangle $[0,1/2]\times[0,1]$ into squares of side $1/n$, $n=1024$. In the square starting at $(i/n,j/n)$ set $b=n-i-1$ and
$$
       h=\left\lfloor\sqrt{b^2 n^2+(n^2-b^2)j^2}\right\rfloor.
$$
Since $m$ increases with $a$ and $x$, we have $a\ge b/n$ and $m\ge h/n^2$. Bound the numerator factors $1+a,x,1-x$ by $(2n-i)/n,(j+1)/n,(n-j)/n$ respectively, use $(j+1)/n$ again for the last numerator $x$, and bound the denominators below as just indicated. This gives
$$
     F\le\frac{(2n-i)(j+1)(n-j)\big(n(h+bn)+(j+1)(h+n^2)\big)}
                  {h(n^2+h)(h+bn)} .
$$
Round this fraction **up** to multiples of $10^{-8}$ and take the largest over $j$ for each $i$. Integrate $t^2$ exactly on that strip, multiplying the strip bound by $((i+1)^3-i^3)/(3n^3)$. The resulting lower bound on area in (8) rounded down to millionths is $912273/10^6$, strictly above $114/125$. This proves (3).
