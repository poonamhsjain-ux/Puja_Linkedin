𝐘𝐨𝐮𝐫 𝐭𝐨𝐭𝐚𝐥 𝐞𝐧𝐞𝐫𝐠𝐲 𝐜𝐨𝐧𝐯𝐞𝐫𝐠𝐞𝐝. 𝐘𝐨𝐮𝐫 𝐩𝐫𝐨𝐩𝐞𝐫𝐭𝐲 𝐝𝐢𝐝 𝐧𝐨𝐭.

A common convergence test: increase the k-mesh until the total energy changes by less than 1 meV/atom, then use that mesh for everything. That only tells you the total energy is converged.

Different quantities sample the Brillouin zone in very different ways.

Insulators and semiconductors: the occupied bands are smooth across the zone, so the total energy converges quickly with k-point density.
Metals: occupations jump at the Fermi surface. A coarse mesh misplaces that jump, so energies, forces and stress converge much more slowly. Smearing helps, but it trades one error for another.

What usually needs a denser mesh than the total energy:
Band gaps. In Si the conduction band minimum sits about 85% of the way from Γ to X. A uniform SCF mesh may not contain that point, so the gap read from it can be wrong. Use a band structure path or a fine non-self-consistent grid.
Density of states and Fermi level, especially in metals.
Optical spectra (LOPTICS): the dielectric function needs many more k-points than the SCF.
Magnetic anisotropy: 1 to 2 μeV per atom in bcc Fe, far below a 1 meV/atom energy test.
Stress and elastic constants in metals.

Practical rules:
Converge the quantity you report, not only the total energy.
Compare structures at the same k-point density, not the same mesh. KSPACING does this for you.
Use Γ-centred meshes for hexagonal cells. Even-numbered Monkhorst-Pack meshes break hexagonal symmetry.
For slabs and 2D layers, use one k-point along the vacuum direction.
Choose smearing with the system: ISMEAR = 0 with a small SIGMA for semiconductors, Methfessel-Paxton (ISMEAR = 1) for relaxing metals, tetrahedron (ISMEAR = -5) for accurate DOS and total energies, not for relaxing metals.

A converged total energy is a necessary check, not a sufficient one. Report the mesh, the smearing and what you converged.

🎓 PhD or Masters abroad? Let's talk:
🌐 Website: https://theadmitbuddy.com
💬 WhatsApp: https://wa.me/919352202643
📅 Book a call: https://topmate.io/the_admit_buddy

#ComputationalChemistry #DFT #VASP #MaterialsScience #Convergence
