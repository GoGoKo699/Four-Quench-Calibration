# From a driven atom to four images

The educational source is Franz Kärtner's [MIT 6.974 course](https://ocw.mit.edu/courses/6-974-fundamentals-of-photonics-quantum-electronics-spring-2006/),
*Fundamentals of Photonics: Quantum Electronics*, Spring 2006. Use the
[Chapter 6 notes](https://ocw.mit.edu/courses/6-974-fundamentals-of-photonics-quantum-electronics-spring-2006/2641db6431ea70989c29e8512d5d91a7_chapter6.pdf#page=6)
on the interaction of light and matter, especially Sections 6.2–6.3,
Eqs. (6.42)–(6.55).

## One driven site

The rotating amplitudes $`C_g,C_e`$ in Eqs. (6.48) and (6.49)
are the ground and excited components here. In that order, the diagonal
entries of the traceless generator are $`-\Delta,+\Delta`$ and its
off-diagonal strength is $`\Omega_r`$. The translation to this problem is

```math
\Omega_r=g_i,\qquad 2\Delta=d_i+z/t .
```

The factor two belongs to the energy difference. The Hamiltonian here
also has a scalar part that contributes just a global phase. On resonance
the probability of excitation starting in the ground state is
$`\sin^2(g_i t)`$, in accord with Eq. (6.55). Off resonance the exact
formula in [the response calculation](../science/response.md)
follows by squaring the traceless generator.

## The missing calibration step

At resonance and short duration the detector mean is approximately the
offset plus the contrast times $`g_i^2 t^2`$. A weak drive and a weak
contrast can look identical at this order. Taking data at opposite
detunings adds sensitivity to the local detuning. The quartic response
and a full-turn setting give the remaining separation.

A second site introduces phase only when both occupations equal one.
The [overlap integral](../science/response.md#a-signed-pair-response)
turns that phase into a covariance visible in occupation data. Uniform
control of indirect effects and the inverse problem require the
additional [many-site estimates](../science/inference.md). The course
supplies the two-level dynamics, leaving the calibration result to the
subsequent analysis.

Continue with the [learning map](README.md).
