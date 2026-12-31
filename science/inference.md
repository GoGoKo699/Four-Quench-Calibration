# Inverting the exact signal

Use the [four response columns](response.md#four-independent-single-site-responses)
at the specified settings. Throughout, vector distances are measured by
the largest absolute coordinate difference.

## Normalized features

Expand the quadruple of reported means at each site in the basis
$`1,f,f',h`$. Divide the corresponding coordinates by
$`1,t^2,t^3,t^4`$. Let $`a`$ be the coefficient of $`h`$ in the expansion
of $`f''/2`$ at these same nodes. The four leading coordinates are

```math
B_i=b_i,\quad K_i=k_i,\quad P_i=k_i d_i,\quad
Q_i=k_i(g_i^2+a d_i^2).
```

Include for each pair the measured covariance at $`\pi`$ divided by
$`t^5 f(\pi)f'(\pi)`$. Its leading feature is
$`W_{ij}=k_i k_j V_{ij}`$.

Write $`M_t(\theta)`$ for the **exact** normalized features of parameter
vector $`\theta`$ and $`L(\theta)`$ for their leading values above.
By the [uniform remainder estimate](response.md#remainders-uniform-in-the-array-size)
the difference $`R_t=M_t-L`$ satisfies

```math
\|R_t\|_\infty\le Ct,\qquad
\|R_t(\theta)-R_t(\theta')\|_\infty\le Ct\|\theta-\theta'\|_\infty .
```

The extra $`f''/2`$ contributions to the first three coordinates have
at least one remaining power of time and are included in these bounds.

## Stability at a fixed duration

The leading inverse $`T`$ recovers each local parameter by

```math
\begin{aligned}
b_i &= B_i,\qquad d_i=P_i/K_i,\\
g_i &= \sqrt{Q_i/K_i-a d_i^2},\qquad s_i=K_i/g_i^2,\\
V_{ij}&= W_{ij}/(K_i K_j).
\end{aligned}
```

The positive lower bounds on contrast and drive keep all denominators
and square-root arguments uniformly away from zero near valid leading
data. Each output uses a fixed number of coordinates. Direct subtraction
of the quotient formulas and the square-root identity bound the inverse
by a uniform Lipschitz constant $`C_0`$ on the leading image, even for
parameter pairs far apart.

Apply the triangle inequality to the exact map to obtain

```math
\|M_t(\theta)-M_t(\theta')\|_\infty
\ge (C_0^{-1}-Ct)\|\theta-\theta'\|_\infty .
```

Choose a sufficiently small fixed time to make this coefficient positive.
Simply evaluating the leading inverse would leave a fixed bias as shot
noise disappears. The lower Lipschitz bound holds for the exact response.

## Upper shot bound

Estimate all means and all required raw second moments, then subtract
products of empirical means. A maximum raw error $`u`$ gives covariance
error at most $`3u`$ since the means lie in the unit interval.
The linear feature extraction has a fixed finite norm depending on
$`t`$. Hoeffding's inequality and a union bound over at most a constant
times $`n^2`$ entries give feature error at most a sufficiently small
multiple of $`\epsilon`$ using

```math
O_t\!\left(\epsilon^{-2}\log(n/\delta)\right)
```

full-array shots, divided equally across the four settings. No
independence across sites within a shot is needed for this concentration
step. Conditional independence of the detectors was used for the
covariance formula.

Minimize the maximum feature residual over the compact parameter model.
The true parameter is feasible, so the fitted signal differs from it by
at most twice the feature error. Stability gives the requested parameter
accuracy. A [local arithmetic procedure](computation.md) avoids assuming
a global minimization oracle.

## Three predetermined settings cannot suffice

For an isolated spin choose a small three-sphere in four real coordinates
$`(b,s,g,d)`$ around an interior point. For any three fixed shifts, the
map from the sphere to three Bernoulli means is continuous. By the
[Borsuk–Ulam theorem](../references/README.md#mathematical-inputs)
two antipodal points have the same image. Their maximum coordinate
distance is at least the sphere radius. All repeated data have the same
law at those points.

This excludes uniform high-confidence recovery at sufficiently small
error. The sphere need not depend on the chosen shifts. The argument
covers deterministic fixed menus with occupation readout. It makes no
minimality claim for more general controls, adaptive choices of
previously unspecified settings or additional observables.

## Matching lower shot bound

Set all interactions to zero. Fix uniformly interior detector probabilities
and change only one offset by $`3\epsilon`$ at one unknown site, keeping
the contrast fixed. All these parameter vectors and the baseline are
pairwise separated by more than $`2\epsilon`$. At any setting the
changed Bernoulli mean differs by exactly $`3\epsilon`$. Its divergence
from the baseline is $`O(\epsilon^2)`$ by the chi-square upper bound and
the uniform distance from zero and one. Isolated-spin data factorize.

By the chain rule this costs at most $`C M\epsilon^2`$ divergence for
$`M`$ shots, even if each next setting is chosen using earlier data.
A uniform prior on the alternatives has mutual information at most the
average divergence to the baseline. Fano's inequality gives
$`M=\Omega(\epsilon^{-2}\log n)`$ for large $`n`$.

For a single alternative against the baseline, map the data to the
binary decision. Errors bounded by $`\delta`$ require divergence at
least $`(1-2\delta)\log((1-\delta)/\delta)`$. This supplies the
confidence term and also covers bounded array sizes. The larger of the
two logarithms is within a factor two of their sum.
