𝐖𝐡𝐲 𝐝𝐨𝐞𝐬 𝐃𝐅𝐓 𝐦𝐢𝐬𝐬 𝐯𝐚𝐧 𝐝𝐞𝐫 𝐖𝐚𝐚𝐥𝐬 𝐛𝐢𝐧𝐝𝐢𝐧𝐠?

Run PBE on graphite and the layers barely stick together. The binding is about 1 meV/atom and the interlayer spacing drifts to roughly 4.4 Å. Experiment says 3.35 Å.

This is not a convergence problem. It is built into the functional.

Dispersion comes from correlated, instantaneous charge fluctuations on two separated fragments. At long range it scales as E_disp ≈ -C₆/R⁶.

A semilocal functional evaluates E_xc = ∫ f(ρ(r), ∇ρ(r)) dr. The energy at point r knows only the density and its gradient at r. When two fragments have no density overlap, the functional sees no interaction at all. The tail decays exponentially with overlap instead of as R⁻⁶.

LDA looks better for graphite: about 24 meV/atom and 3.33 Å. That is error cancellation from LDA exchange overbinding, not physics. RPA, which captures nonlocal correlation, gives about 48 meV/atom at 3.34 Å.

The standard fixes, with their VASP tags:
DFT-D3(BJ): damped pairwise C₆/R⁶ terms, IVDW = 12
Tkatchenko-Scheffler: C₆ from the Hirshfeld-partitioned density, IVDW = 20
MBD: many-body screening beyond pairwise sums, IVDW = 202
vdW-DF and rVV10: a nonlocal correlation kernel inside the functional, LUSE_VDW = .TRUE.

Three pitfalls I see often:
D3 parameters are fitted per functional. D3 for PBE is not D3 for SCAN.
Never stack D3 on top of a nonlocal vdW functional. That double counts dispersion.
In 2D heterostructures, a wrong interlayer spacing shifts band offsets, charge transfer and adsorption energies. Every downstream number inherits the error.

If your system is layered, adsorbed or molecular, the dispersion choice is part of the method, not an afterthought.

#ComputationalChemistry #DFT #vanderWaals #2DMaterials #MaterialsScience
