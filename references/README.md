# Experimental context and proof ingredients

The [bibliography](bibliography.bib) collects identifiers, versions where
relevant and source links.

## Physical motivation

[Cai et al.](https://arxiv.org/html/2511.02249v1) study multiplexed
couplers and static interactions in superconducting processors. A common
control can simplify wiring and restrict what can be varied separately.
The [model here](../science/README.md) is a driven two-level array.
It does not describe higher transmon levels or an entire coupler circuit.

[Wang et al.](https://arxiv.org/abs/2311.01785) examine short-time
connected correlations for dynamically tuned Ising systems.
[Yan, Kuang and Li](https://arxiv.org/abs/2612.25270) infer geometric
parameters from occupation time series after a ground-state quench.
The present task uses a fixed duration and a bounded-degree graph with
arbitrary signed couplings. An unrestricted long-range tail falls outside
the guarantee.

## What is calibrated

[Xu, Liu and Chen](https://arxiv.org/abs/2611.05561) study the broader
problem of learning dynamics in the presence of preparation and
measurement errors. [Liu, Wu and Niu](https://arxiv.org/abs/2510.07818)
consider parallel learning tailored to known device structure. The
comparison here concerns the observation model. Ground preparation and
global controls are trusted, both assignment probabilities are unknown
at every site, and only the final occupations are read. The comparisons
to Wang, Yan and Xu use indexed summaries of the respective studies.

Two related calculations use other controls.
[Single-Time Ising Calibration](https://github.com/GoGoKo699/Single-Time-Ising-Calibration/tree/ae32d33c36e145359bf1c54990e2ab7e7355f0e5)
uses transverse coherences in commuting dynamics.
[Two-Snapshot Hamiltonian Learning](https://github.com/GoGoKo699/Two-Snapshot-Hamiltonian-Learning/tree/d16016d581e9db99d817d7c4d0da4ba7170538d3)
uses local product probes and trusted measurements. The
[signed-response calculation](../science/response.md) here works directly
with the population signal of a noncommuting drive.

## Mathematical inputs

The [reading bridge](../learning/bridge.md) translates the Rabi
equations in Kärtner's Chapter 6. For the obstruction see
[Arora, Lecture 13, Theorem 1](https://www.cs.princeton.edu/courses/archive/spr05/cos598B/lec13.pdf)
for the continuous-map version of Borsuk–Ulam. It applies with a
three-dimensional sphere and a three-dimensional vector of means.

The probability estimates use Hoeffding's bounded-sample inequality,
Fano's decoding inequality and relative entropy data processing in their
usual classical forms. The [shot proof](../science/inference.md)
specifies the independent samples, hypothesis packing and divergence
bound. The [computation](../science/computation.md) is an arithmetic
construction using local commutators and inclusion-exclusion.
