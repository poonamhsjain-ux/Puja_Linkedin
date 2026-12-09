𝐃𝐅𝐓+𝐔 𝐢𝐬 𝐧𝐨𝐭 𝐚 𝐟𝐫𝐞𝐞 𝐩𝐚𝐫𝐚𝐦𝐞𝐭𝐞𝐫

Most DFT+U papers report one line: "U = 5 eV was used." Change that number and you change the answer.

Why semilocal DFT needs help here: self-interaction error spreads localized d and f electrons over too many sites. Partly filled d bands sit too close together, so gaps collapse and magnetic moments shrink.

NiO is the textbook case. PBE gives a gap below 1 eV. Experiment gives 3.7 to 4.3 eV.

What +U does, in the Dudarev form with U_eff = U - J:
E = E_DFT + (U_eff/2) Σ_σ Tr[n^σ - n^σ n^σ]

The penalty is zero when an orbital is fully occupied or empty and largest when it is half filled. It pushes occupied d states down and empty ones up, which opens the gap.

How much U moves the result in NiO (PBE+U):
U = 0: gap about 1.0 eV
U = 4 eV: gap about 3.0 eV
The Ni magnetic moment and the lattice constant shift too.

So where should U come from?
Linear response: compute U for your own system from first principles.
Calibrated values: the Materials Project fits U to experimental oxide formation enthalpies. Ni 6.2, Fe 5.3, Co 3.32, Mn 3.9, V 3.25 eV.
Fitting U to a single experimental gap is possible, but then say so.

Two rules that save a lot of grief:
Never compare total energies computed with different U values without a correction scheme.
Set ISPIN and initial MAGMOM deliberately. +U can stabilize a wrong magnetic state.

In VASP:
LDAU = .TRUE., LDAUTYPE = 2 (Dudarev)
LDAUL = 2 for d states, -1 to switch off
LDAUU = U_eff, LDAUJ = 0
LMAXMIX = 4 for d, 6 for f

U is a modeling choice, not a constant of nature. Report U, J, the method and where the value came from.

🎓 PhD or Masters abroad? Let's talk:
🌐 Website: https://theadmitbuddy.com
💬 WhatsApp: https://wa.me/919352202643
📅 Book a call: https://topmate.io/the_admit_buddy

#ComputationalChemistry #DFT #DFTplusU #TransitionMetalOxides #MaterialsScience
