# Computing a fit with local series

The [statistical estimate](inference.md#upper-shot-bound) used existence
of an exact minimum. Here is an alternative with polynomially many
arithmetic operations in $`n`$ and $`1/\epsilon`$ at fixed model bounds
and sufficiently small fixed $`t`$, after the empirical data are formed.
This is an arithmetic complexity statement. Constants grow with degree,
and the calculation need not be economical in practice.

## Iterating the leading inverse

Keep the notation of [normalized features](inference.md#normalized-features).
The composite map satisfies

```math
T(M_t(\theta))=\theta+e_t(\theta),\qquad
\operatorname{Lip}(e_t)\le C t .
```

Indeed write the error as the integral of the derivative of $`T`$ along
the segment from $`L`$ to $`L+R_t`$ applied to $`R_t`$. On a fixed
neighborhood of valid leading values the first two derivatives are
bounded, uniformly for each coordinate because its formula depends on
only a fixed number of inputs. For nearby parameters the mean value
formula and the remainder bounds give the displayed estimate. For pairs
a fixed distance apart use the uniform $`O(t)`$ bound on each error and
divide by that distance.

Start at any admissible parameter. Given observed features $`y`$, form

```math
u=\theta+T(y)-T(M_t(\theta)).
```

Take empirical and evaluation errors sufficiently small for both
inverses to stay in their valid neighborhoods. Outside this high-probability
event one can return a fixed admissible answer if an inverse is undefined.
The tentative distance to the true parameter is at most $`Ct`$ times
the previous distance plus a constant times the total feature error.

## Enforcing the degree bound

Clip drives, detunings and couplings to their allowed intervals. Project
each detector pair in Euclidean distance onto its convex polygon. The
latter increases maximum coordinate error relative to any admissible
pair by at most a factor $`\sqrt2`$.

Visit candidate edges in order of decreasing absolute value. Keep each
edge exactly when both endpoints still have capacity under the degree
bound, setting rejected edges to zero. Let $`r`$ be the largest tentative
coupling error after clipping. For a rejected true edge, a saturated
endpoint must have some retained edge absent from the true graph, since
the true degree is at most the same bound. That retained false edge has
magnitude at most $`r`$ and is at least as large as the rejected value.
Hence the true magnitude at the rejected edge is at most $`2r`$.
A rejected edge absent from the true graph has zero final error.

Choose time small enough that the combined contraction factor is at
most one half. Iterating $`O(\log(1/\epsilon))`$ times gives accuracy
$`\epsilon`$ if both empirical and evaluation errors are sufficiently
small multiples of $`\epsilon`$.

## Evaluating each normalized feature

The [local series bound](response.md#remainders-uniform-in-the-array-size)
allows truncation after $`l=O(\log(1/\epsilon))`$ orders for single-site
means and pair expectations. Normalizing uses fixed powers of time.

A nonzero commutator string visits at most $`l+2`$ sites. Every connected
component of its visited set contains one of the one or two observable
sites. There are at most $`C_D^{l+2}`$ candidate sets. Encode each by
one or two bounded-degree tree walks starting at those sites, returning
along every tree edge. Enumerate these walks and discard duplicate sets.

For a candidate set $`S`$ with observable support $`A`$ compute the
contribution of strings visiting precisely $`S`$ by

```math
\sum_{A\subseteq U\subseteq S}
(-1)^{|S|-|U|} P_l(U).
```

Here $`P_l(U)`$ is the expectation polynomial through order $`l`$ on
the induced subsystem $`U`$, evaluated at time $`t`$. Any string
visiting fewer sites appears with opposite signs in paired subsets.
Terms outside the visited set cannot change that string on the initial
product state.

To compute the polynomial take the coefficients through order $`l`$
of the propagator

```math
\exp[-i(z N_U+x H_{0,U})] .
```

The operator $`N_U`$ is total occupation on $`U`$ and $`H_{0,U}`$
omits the common shift. Replacing the scalar $`x`$ by a nilpotent
upper shift of size $`l+1`$ places the coefficients along block
superdiagonals. This follows termwise from the matrix exponential
series, with the identity on the auxiliary factor in the constant term.
Multiply the forward series and its adjoint around the observable,
retaining only total orders through $`l`$.

The lifted dimension is at most $`(l+1)2^{l+2}`$ and the generator norm
is $`O(l+1)`$. The number of inclusion-exclusion summands grows at most
exponentially in $`l`$. Exponentially small absolute error per term
suffices, since the possible coefficient norms also grow at most
exponentially by the generator bound. The exponential Taylor tail
after a sufficiently large constant times $`l+1`$ terms meets this
precision by the factorial bound. Thus all required matrix operations,
set enumerations and edge sorts take polynomial arithmetic at fixed
degree. Processing the raw samples additionally costs at most a constant
times the number of shots times $`n^2`$.
