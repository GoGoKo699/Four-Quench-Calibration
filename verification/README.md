# Checking the response on three spins

Use Python 3.10 or newer and mpmath 1.3.0. From the repository root
run with assertions enabled.

```sh
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

The script constructs a full eight-dimensional matrix for each of the
four shifts. It exponentiates the matrix at 55 decimal digits and
computes the noisy site and pair statistics directly from all eight
occupation probabilities. The independent detector parameters, drives
and static detunings differ among sites.

## Signed couplings

The input couplings in pair order 01, 02, 12 are −0.8, 0 and 1.2.
After one application of the [leading inverse](../science/inference.md)
the expected values are approximately

| Duration | Pair 01 | Pair 02 | Pair 12 |
| --- | --- | --- | --- |
| 0.01 | −0.801347 | 1.05e−7 | 1.192300 |
| 0.001 | −0.800142 | 1.05e−10 | 1.199242 |
| 0.0001 | −0.800014 | 1.05e−13 | 1.199924 |
| 0.00001 | −0.800001 | 1.05e−16 | 1.199992 |

For this instance all 15 recovered coordinates are compared with the
input. The diagnostic tolerance of eight times the duration permits
first-order truncation corrections. The final run also checks a maximum
error below 0.0001. Extra precision is needed because the covariance
subtracts nearly equal moments before division by the fifth power of time.

## Removing the finite-time bias

At duration 0.001 the script applies five [correction steps](../science/computation.md).
For noiseless means in this interior example, maximum parameter error
falls below 1e−12. The full graph is allowed on three sites, so no
degree projection is needed. This is a check of the inversion mechanism
with exact forward evaluation to numerical precision. It does not test
the local-series implementation, sampling noise or the uniform theorem
for growing arrays.
