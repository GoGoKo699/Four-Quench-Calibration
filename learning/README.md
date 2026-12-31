# A route through the argument

The first ten questions connect a Rabi oscillation to noisy array data.
The next twenty recover the inverse, count the experiments and examine
which computations can implement a fit. The [reading bridge](bridge.md)
maps the single-spin equations to the notation used here.

## Background and preliminaries

### M01 · How can a spin change its occupation?

Relate a transverse drive to probability transfer between two basis states.
Measurement turns the final amplitudes into a binary outcome.

Prerequisites — None · [A driven site](bridge.md#one-driven-site)

### M02 · What is detuning?

Separate the drive strength from a relative energy shift.
Their competition controls the excitation probability.

Prerequisites — M01 · [A driven site](bridge.md#one-driven-site)

### M03 · Why subtract an identity matrix?

Recognize a common phase as invisible in probabilities.
Removing it makes the square of the single-spin Hamiltonian scalar.

Prerequisites — M02 · [A driven site](bridge.md#one-driven-site)

### M04 · Which energy shift is controlled?

Distinguish a fixed static shift from a global detuning equal to phase
divided by duration. The phase remains finite in the expansion.

Prerequisites — M03 · [Experiment](../science/README.md#model)

### M05 · When does an interaction contribute phase?

Use the occupation product to identify the interval in which both
sites are excited. Its length will determine a signed response.

Prerequisites — M01, M02 · [Experiment](../science/README.md#model)

### M06 · What do assignment errors change?

Translate the two error probabilities into an offset and contrast.
The offset can mask a weak signal in one image.

Prerequisites — M01 · [Reading the array](bridge.md#the-missing-calibration-step)

### M07 · Why use covariance as well as site means?

Subtract the product of means and use conditional independence to
cancel offsets while retaining the product of contrasts.

Prerequisites — M05, M06 · [Pair response](../science/response.md#a-signed-pair-response)

### M08 · Which signs can occupation data reveal?

Test a local phase flip on the preparation and measurement.
Its symmetry explains why the drive convention is fixed.

Prerequisites — M01, M06 · [Requirements](../science/README.md#what-the-guarantee-requires)

### M09 · How is the array size allowed to grow?

Distinguish a bounded number of neighbors per site from a known graph.
The bound controls the number of terms influencing a local response.

Prerequisites — M04, M05 · [Experiment](../science/README.md#model)

### M10 · What has to be inferred from a shot?

Identify the full noisy string as one observation and the largest
parameter error as the loss. This determines the role of parallel readout.

Prerequisites — M06, M07, M08, M09 · [Results](../science/README.md#four-settings-and-matching-shot-bounds)

## Narrative and implications

### M11 · What is the isolated response?

Square the traceless generator and obtain the detuned excitation law.
The even function f removes the apparent singularity at resonance.

Prerequisites — M03, M04 · [Local means](../science/response.md#four-independent-single-site-responses)

### M12 · How can unknown contrast be separated from drive?

Compare the second and fourth powers of duration in the population.
The higher coefficient contains another power of squared drive.

Prerequisites — M06, M11 · [Local means](../science/response.md#four-independent-single-site-responses)

### M13 · Can other spins spoil the first four orders?

Count flips in a closed forward and backward history.
Both interaction endpoints must be excited before a phase can act.

Prerequisites — M05, M11 · [Local means](../science/response.md#four-independent-single-site-responses)

### M14 · Why these four global phases?

Use the zero at a full turn, the odd difference at opposite half turns
and the remaining determinant to prove independence of four columns.

Prerequisites — M04, M12, M13 · [Local means](../science/response.md#four-independent-single-site-responses)

### M15 · How early can a pair interaction be visible?

Account for two observed excitations on each branch.
A fifth-order interaction term can involve only their direct edge.

Prerequisites — M07, M13 · [Pair response](../science/response.md#a-signed-pair-response)

### M16 · Which part of the pulse is shared?

Integrate over the two excitation times.
Their overlap is the smaller remaining interval, fixing the coefficient.

Prerequisites — M05, M15 · [Pair response](../science/response.md#a-signed-pair-response)

### M17 · Why does reflection isolate a derivative?

Reflect the integration square and track the common phase.
The absolute-difference term cancels in the linear change of probability.

Prerequisites — M16 · [Pair response](../science/response.md#a-signed-pair-response)

### M18 · What are the normalized features?

Divide site coordinates by their leading time powers and scale pair
covariances using the signed half-turn response.

Prerequisites — M14, M17 · [Features](../science/inference.md#normalized-features)

### M19 · Why is an extensive Hamiltonian manageable?

Follow commutators from one or two observed sites.
Each new term must touch the current support and can add at most one site.

Prerequisites — M09, M13 · [Remainder bound](../science/response.md#remainders-uniform-in-the-array-size)

### M20 · How do different interaction graphs compare?

Count strings on the union graph and telescope a coefficient change.
This controls differences of the remainders uniformly in array size.

Prerequisites — M19 · [Remainder bound](../science/response.md#remainders-uniform-in-the-array-size)

### M21 · How are all parameters recovered at leading order?

Use the drive and contrast floors to justify division and a positive
square root. Remove the detuning correction before finding the drive.

Prerequisites — M12, M18 · [Stability](../science/inference.md#stability-at-a-fixed-duration)

### M22 · Why is a fixed duration sufficient?

Compare the inverse stability margin to the Lipschitz remainder.
Distinguish identification by the exact response from truncation bias.

Prerequisites — M20, M21 · [Stability](../science/inference.md#stability-at-a-fixed-duration)

### M23 · How many moments need to concentrate?

Control site and pair averages by a union bound.
Shared images allow quadratic many estimates with logarithmic shot overhead.

Prerequisites — M10, M22 · [Shot bound](../science/inference.md#upper-shot-bound)

### M24 · How can bias be removed iteratively?

Compose the exact forward map with the leading inverse.
Bound the derivative of its residual to obtain a contraction.

Prerequisites — M21, M22 · [Iteration](../science/computation.md#iterating-the-leading-inverse)

### M25 · What happens when a candidate graph is too dense?

Trace a rejected true edge to a competing false edge.
The degree projection can at most double the entrywise error.

Prerequisites — M09, M24 · [Projection](../science/computation.md#enforcing-the-degree-bound)

### M26 · Why group terms by visited sites?

Encode each connected support by walks from measured sites.
Inclusion and exclusion remove strings visiting a smaller subsystem.

Prerequisites — M19, M20 · [Evaluation](../science/computation.md#evaluating-each-normalized-feature)

### M27 · How can a finite matrix recover many coefficients?

Lift the expansion variable to a nilpotent shift.
Logarithmic truncation makes the exponential dependence on order polynomial in precision.

Prerequisites — M24, M26 · [Evaluation](../science/computation.md#evaluating-each-normalized-feature)

### M28 · Could three fixed settings work instead?

Apply the antipodal-point theorem to four interior parameters on a
three-sphere. Repetition cannot distinguish identical Bernoulli laws.

Prerequisites — M08, M10 · [Insufficient settings](../science/inference.md#three-predetermined-settings-cannot-suffice)

### M29 · Why is the logarithm necessary?

Move one interior detector offset and account for information per shot.
Multiple possible sites and a binary comparison force both logarithms.

Prerequisites — M10, M23 · [Lower shot bound](../science/inference.md#matching-lower-shot-bound)

### M30 · What is optimal and what remains costly?

Combine stable recovery, the setting obstruction and the shot lower bound.
Identify the strong common shift and small covariance as practical limitations.

Prerequisites — M22, M25, M27, M28, M29 · [Results](../science/README.md#four-settings-and-matching-shot-bounds)
