# The experiment and its cost

A calibrated common shift changes how long an excited amplitude collects
phase during a pulse. Those phases let a population image distinguish
interaction signs. The same shots can separate weak driving from a
detector that often misses a true excitation.

## Model

On $`n`$ spins put $`n_i=|1\rangle\langle1|_i`$ and let $`X_i`$ flip
that spin. Start each shot in the all-zero state. In units with
$`\hbar=1`$ evolve for a known time $`t>0`$ under

```math
H_z=\sum_i \big[g_i X_i+(d_i+z/t)n_i\big]
       +\sum_{i\lt j} V_{ij}n_i n_j .
```

The dimensionless setting $`z`$ stays fixed during the shot. Measure every
occupation. At site $`i`$ the recorded bit has conditional mean
$`b_i+s_i x_i`$ on true bit $`x_i`$. Thus the false-positive and
false-negative probabilities are $`b_i`$ and $`1-b_i-s_i`$. Reports
are independent conditional on the true string. Shots are fresh and
all parameters are static.

The unknown parameters are restricted to a known compact model.

- Drives lie in a positive interval $`[g_{\min},g_{\max}]`$.
- Static detunings and signed interactions obey fixed absolute bounds.
  The graph of nonzero interactions has maximum degree $`D`$. Neither the
  graph nor the signs are given.
- The detector pair satisfies $`b_i\ge0`$, $`s_i\ge s_{\min}>0`$ and
  $`b_i+s_i\le1`$.

For the lower bounds assume that the single-site constraints admit a
four-dimensional interior. No lower bound on a nonzero interaction is
needed. All bounds, including the degree cap, are independent of size.

## Four settings and matching shot bounds

Choose

```math
z\in\{0,\pi,-\pi,2\pi\}.
```

For all sufficiently small **fixed** durations $`t`$, the minimum number
of full-array shots for maximum absolute error at most $`\epsilon`$
with probability at least $`1-\delta`$ has order

```math
\Theta\big(\epsilon^{-2}\log(n/\delta)\big)
```

for sufficiently small $`\epsilon`$ and $`0<\delta<1/4`$. Constants
may depend on time and the fixed model bounds. Estimating offsets and
contrasts is equivalent up to constants to estimating both error
probabilities. Three deterministic preassigned shifts cannot provide
uniform recovery even with unlimited repetitions.

The [response calculation](response.md) identifies a uniform leading
inverse. [Statistical inference](inference.md) controls the exact map and
proves necessity. [Local computation](computation.md) gives an iterative
fit with polynomial arithmetic at fixed degree.

## What the guarantee requires

Access to $`2\pi/t`$ as a detuning is part of the model. The shot bound
places no independent limit on bandwidth. The interaction information
comes from a term of order $`t^5`$, so reducing duration can be expensive
in shots. Reliable state preparation, independent readout and the chosen
drive sign convention are essential to the stated identification.

For example, conjugating by a local computational-basis phase flip
changes a drive sign while preserving the initial state and occupation
measurement. That sign would be unobservable. An additive accuracy
guarantee for couplings also allows missing arbitrarily small nonzero
edges. Exact recovery of the interaction graph would need a separation
condition.
