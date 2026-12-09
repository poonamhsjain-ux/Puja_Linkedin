𝐖𝐡𝐚𝐭 𝐝𝐨𝐞𝐬 𝐇𝐒𝐄𝟎𝟔 𝐚𝐜𝐭𝐮𝐚𝐥𝐥𝐲 𝐟𝐢𝐱?

Switching from PBE to HSE06 is often treated as a band gap fix you turn on with one tag. It is a different exchange functional, with its own errors and a much higher cost.

What changes is the exchange term. HSE06 splits the Coulomb interaction at a screening length set by ω and mixes in exact (Hartree-Fock) exchange only at short range:

E_xc(HSE) = ¼ E_x(HF, SR) + ¾ E_x(PBE, SR) + E_x(PBE, LR) + E_c(PBE)

with ω = 0.2 Å⁻¹. Correlation stays pure PBE.

Why this opens the gap: a fraction of exact exchange partly cancels the self-interaction error of PBE, which delocalizes electrons and pushes occupied and empty states together.

What it does to real gaps:
Si: PBE about 0.6 eV, HSE06 about 1.2 eV, experiment 1.17 eV at 0 K.
Black phosphorus: PBE gives a metal, HSE06 opens about 0.3 eV.
MgO: PBE about 4.5 eV, HSE06 about 6.5 eV, experiment 7.8 eV.

That last line is the pattern. HSE06 works best for small and mid-gap semiconductors and still underestimates wide-gap insulators. PBE0, with unscreened 25% exchange at all ranges, tends to overshoot instead.

In VASP:
LHFCALC = .TRUE. switches on exact exchange
HFSCREEN = 0.2 makes it HSE06 (leave it out and you get PBE0)
AEXX = 0.25 is the default mixing fraction
ALGO = Damped with TIME = 0.4, restarting from a converged PBE WAVECAR, helps convergence

Three things to keep in mind:
The Fock term scales with the square of the k-point count. Expect one to two orders of magnitude more compute than PBE. NKRED can coarsen the exchange grid.
Tuning AEXX until the gap matches experiment makes the method empirical. If you do it, report the value.
A hybrid is not a cure for strong correlation or for excited states. Those still need DFT+U, GW or BSE.

HSE06 is a better approximation, not an exact one. Report the functional, the mixing fraction and the screening length every time.

#ComputationalChemistry #DFT #HybridFunctionals #BandGap #MaterialsScience
