# Four-quench calibration

How much of a driven quantum array can be calibrated from a ground-state
preparation and a noisy occupation image?

**Four global detunings at one fixed duration suffice** to recover all
signed pair interactions, positive drives, static detunings and both
detector error probabilities at each site. Three preassigned detunings
can already fail for a single isolated spin.

| Observation | Information it supplies |
| --- | --- |
| Four site means | Background, contrast times squared drive, local detuning and a drive correction |
| Pair covariances at one of the four settings | Sign and magnitude of each direct interaction |

For a bounded-degree array with $`n`$ spins, uniform accuracy $`\epsilon`$
and failure probability $`\delta`$, the optimal number of full-array shots
has order $`\epsilon^{-2}\log(n/\delta)`$. The duration is sufficiently
short and fixed independently of size and precision. The constants can
be large. The result requires known ground preparation, calibrated global
shifts, positive drive and contrast floors, and independent static
assignment errors.

## Follow the calculation

- [Experiment and results](science/README.md) define the Hamiltonian and the cost.
- [Single-site and pair response](science/response.md) derives the sign-sensitive covariance.
- [Stable inference](science/inference.md) proves both shot bounds and the three-setting obstruction.
- [Local computation](science/computation.md) gives a polynomial arithmetic construction at fixed degree.
- [Learning map](learning/README.md) begins with a driven two-level system.
- [Sources and comparisons](references/README.md) distinguish different controls and noise models.

## Reproduction

Install the pinned package with `python3 -m pip install -r verification/requirements.txt`.
Then run `python3 verification/check.py` from the repository root. The
[verification guide](verification/README.md) explains the full three-spin
matrix calculation and its limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
