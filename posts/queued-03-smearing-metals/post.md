𝐒𝐦𝐞𝐚𝐫𝐢𝐧𝐠 𝐢𝐬 𝐧𝐨𝐭 𝐚 𝐟𝐫𝐞𝐞 𝐩𝐚𝐫𝐚𝐦𝐞𝐭𝐞𝐫

Smearing is a numerical trick for metals. Pick it badly and your total energy carries an error that no k-point test will catch.

Why smear at all: in a metal, occupations drop from 1 to 0 at the Fermi surface. On a finite k-mesh that step makes energies and forces converge slowly and jump between meshes. Smearing replaces the step with a smooth function of width σ (SIGMA).

The cost: the energy you minimize is no longer E. It is a free energy F = E - σS, with a fictitious entropy term.

To make this concrete, here is a model 2D tight-binding metal computed with each scheme (graphs in the image):
At SIGMA = 0.22 eV, Gaussian F is off by 7.4 meV/site.
The extrapolated energy(sigma->0) is off by only 0.2 meV/site.
Methfessel-Paxton F is off by 0.17 meV/site.
Fermi-Dirac is worst: it has long tails, so its error grows fastest with SIGMA.

And the trade-off on the k side: in the same model, SIGMA = 0.2 eV reached 0.02 meV/site at a 32 × 32 mesh. SIGMA = 0.05 eV needed 64 × 64 to get there.

Why Methfessel-Paxton does so well: its occupation function overshoots above 1 and dips below 0 near E_F. That cancels the leading smearing error for metals. The same feature makes it wrong for gapped systems.

In VASP:
ISMEAR = 1 (Methfessel-Paxton) for relaxing metals, SIGMA around 0.1 to 0.2 eV
ISMEAR = 0 (Gaussian) with small SIGMA when you do not know if the system is a metal
ISMEAR = -5 (tetrahedron with Blöchl corrections) for accurate DOS and total energies, not for relaxing metals
Never ISMEAR > 0 for semiconductors or insulators

The check that matters: the entropy term T*S in OUTCAR should stay below 1 meV/atom. Report energy(sigma->0) for energies, and remember that forces and stress belong to F.

Converge SIGMA and the k-mesh together. One without the other is half a test.

🎓 PhD or Masters abroad? Let's talk:
🌐 Website: https://theadmitbuddy.com
💬 WhatsApp: https://wa.me/919352202643
📅 Book a call: https://topmate.io/the_admit_buddy

#ComputationalChemistry #DFT #VASP #Metals #MaterialsScience
