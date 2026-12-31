# What the four images reveal

Use the [Hamiltonian and readout model](README.md#model). Write
$`m_i(z)`$ for a recorded bit mean, $`C_{ij}(z)`$ for a recorded pair
covariance at distinct sites, and $`k_i=s_i g_i^2`$. Define

```math
f(z)=\frac{4\sin^2(z/2)}{z^2},\qquad h(z)=\frac{2f'(z)}{z},
\qquad f(0)=1,\quad h(0)=-1/3 .
```

All derivatives at removable singularities use the analytic extension.

## Four independent single-site responses

The mean has the expansion

```math
\begin{aligned}
m_i(z)={}&b_i+t^2 k_i f(z)+t^3 k_i d_i f'(z)\\
 &+t^4 k_i\left[d_i^2 f''(z)/2+g_i^2 h(z)\right]+O(t^5).
\end{aligned}
```

For one isolated spin subtract the scalar half-detuning from its
Hamiltonian. The remaining two-by-two matrix squares to a scalar, so the
true excitation probability is exactly

```math
t^2g_i^2 f\!\left(\sqrt{(z+td_i)^2+4t^2g_i^2}\right).
```

Expanding the even analytic function gives the stated terms after
readout. At resonance the leading probability is $`t^2g_i^2`$. The
quartic correction contains a second dependence on drive strength,
allowing its separation from contrast.

To justify the same orders with interactions, expand the forward and
backward amplitudes of a diagonal occupation measurement. Starting and
ending at all zeros, the combined history must flip every visited spin
an even number of times. Both endpoints of an interaction must be
excited for it to act. A term containing that interaction needs at least
four drive factors and one interaction factor. Thus interactions first
enter the mean at order five. Terms disconnected from the measured
site cancel by unitarity.

At the four settings use columns $`1,f,f',h`$. At $`2\pi`$ all three
nonconstant columns vanish. The odd difference at $`\pi,-\pi`$ isolates
$`f'`$, with $`f'(\pi)=-8/\pi^3`$. The remaining two-by-two determinant
of $`f,h`$ evaluated at $`0,\pi`$ is

```math
\frac{4(\pi^2-12)}{3\pi^4}\ne0 .
```

Consequently their evaluations form a basis. The fourth setting isolates
the constant column of this basis. The full finite-time mean at that
setting can still contain higher-order contributions.

## A signed pair response

For distinct sites,

```math
C_{ij}(z)=t^5 k_i k_j V_{ij} f(z)f'(z)+O(t^6).
```

Independent assignment errors multiply the true covariance by
$`s_i s_j`$ and cancel both offsets. The true joint occupation requires
each of the two observed sites to flip on both amplitude branches.
At order five only a direct interaction can contribute an interaction
term, since an additional excited site would require two more flips.
All terms without interactions cancel against the product of means by
independent dynamics. Interaction corrections to that product start at
order seven because the two true means start at order two.

Scale the pulse to unit duration. Let $`u,v`$ be the fractions of the
pulse remaining after the first excitation of each site on a forward
branch. Both time orderings together cover the unit square. At leading
order the double-excitation amplitude divided by $`-g_i g_j t^2`$ is

```math
A(z)=\int_0^1\!\int_0^1 e^{-iz(u+v)}\,du\,dv .
```

The first interaction correction multiplies the integrand by
$`-itV_{ij}\min(u,v)`$, the phase over the common excited interval.
Using $`2\min(u,v)=u+v-|u-v|`$, the part from $`u+v`$ contributes
$`tV_{ij}A'(z)/2`$ to the normalized amplitude. For the other part,
reflect the square about its center. The integral weighted by
$`|u-v|`$ and the unweighted integral both become real when multiplied by
$`e^{iz}`$. Hence their product with one conjugated is real, and the
extra imaginary factor kills the linear probability correction.

The net effect on normalized probability is therefore half the
derivative of $`|A(z)|^2=f(z)^2`$ times $`tV_{ij}`$. In particular,

```math
f(\pi)f'(\pi)=-32/\pi^5 .
```

This fixes the interaction sign without a transverse measurement.
A missing edge may still have a small higher-order covariance through
indirect paths.

## Remainders uniform in the array size

The error terms just given have the indicated orders also for
**differences** of responses, multiplied by the maximum absolute
difference of parameters. This property controls inference at a
nonzero fixed duration.

In the interaction picture of $`z\sum_i n_i`$ on the unit interval,
each other Hamiltonian term carries one power of $`t`$. Its support
is unchanged by that picture. A nonzero nested commutator with an
initial one- or two-site observable must add a term touching the current
support. After $`j`$ choices there are at most $`j+2`$ sites. Comparing
two parameter choices, use the union graph of degree at most $`2D`$.
This also covers different sets of zero edges.

At order $`l`$ the number of possible strings is at most
$`C^l(l+1)!`$. Norms of nested commutators cost another constant to the
power $`l`$. The ordered unit-time integral has volume $`1/l!`$.
Telescoping the change of a string costs at most an extra factor
$`l`$ times the parameter distance, after increasing the constant.
The series and difference series are thus dominated by sums of the form

```math
\sum_{l\ge0}(l+1)^2 (C't)^l .
```

For sufficiently small $`t`$ the tail starting at any fixed order has
that order uniformly in size. Products of expectations and the local
affine detector maps preserve these estimates. This justifies using a
finite-array amplitude expansion for the coefficients and a local
commutator argument for their [uniform inversion](inference.md).
