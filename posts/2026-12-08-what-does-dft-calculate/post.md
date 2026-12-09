𝐖𝐡𝐚𝐭 𝐝𝐨𝐞𝐬 𝐃𝐅𝐓 𝐚𝐜𝐭𝐮𝐚𝐥𝐥𝐲 𝐜𝐚𝐥𝐜𝐮𝐥𝐚𝐭𝐞?

The most persistent misconception in computational chemistry: DFT computes the wavefunction of your system. It does not.

DFT computes the ground-state electron density ρ(r).
The Hohenberg-Kohn theorem proves that ρ(r) uniquely determines v_ext(r), and hence the full Hamiltonian and all ground-state properties.
The many-body wavefunction Ψ(x₁...xₙ) depends on 4N spin-spatial variables. ρ(r) depends on 3.
Same physical content for ground-state properties.
That reduction is why DFT is tractable.

The Kohn-Sham orbitals φᵢ(r) and eigenvalues εᵢ that come out of your calculation are eigenstates of a fictitious non-interacting reference system with the same density as the real interacting system.
They are auxiliary mathematical objects, not the true quasiparticle wavefunctions and energies.

This is the origin of the band gap problem. The KS gap Eg_KS = ε_CBM - ε_VBM underestimates the true fundamental gap Eg = I - A by the derivative discontinuity Δ_xc of the XC functional. For semilocal functionals, Δ_xc ≈ 0. Silicon: PBE gives 0.6 eV, experiment gives 1.17 eV. NiO: PBE predicts a metal, experiment gives 4.0 eV. This is not a numerical error. It is a formal consequence of the semilocal approximation.

What DFT directly and correctly computes:
total energy E[ρ], forces Fᵢ = -∂E/∂Rᵢ, stress tensor, electrostatic potential, work function Φ = V_vac - E_F, Bader charges, charge density difference Δρ(r) = ρ_AB - ρ_A - ρ_B.

What requires going beyond ground-state DFT: quasiparticle gaps (G0W0), optical spectra (BSE), excited states (TD-DFT), phonons (DFPT), strongly correlated systems (DFT+DMFT).

The density is in your CHGCAR. The wavefunction is not in your OUTCAR. Knowing which quantities DFT computes exactly and which it approximates is the prerequisite for interpreting any result correctly.

#ComputationalChemistry #DFT #KohnSham #ElectronicStructure
