Counterexamples to the infinite-zero criterion for cyclotomicity suggested by Ciolan, García-Sánchez, Herrera-Poyatos and Moree

Build with Tectonic 0.17.0 by running "tectonic note.tex".
Alternatively run "pdflatex note.tex" twice. The bibliography is embedded.

Run "python3 check.py" with assertions enabled. The script computes
semigroup membership by addition of generators. It forms P, expands
-x P'/P and subtracts contributions from smaller divisors. The comparison
uses the power sums of the roots of z^3-z^2+1 and equation (3).
The program uses exact integers and the Python standard library.

Expected output
26 semigroups and the base cubic, indices 1 through 2048: all identities passed.
Zero indices for the base cubic in this range: [2, 6, 7, 11, 12, 15, 16, 20, 29]

The calculation covers the base cubic and the parameters 2 through 40
coprime to 3. Proposition 4 proves the result for every admissible k.
Section 4 identifies the Lean declarations for the counterexample.
The growth, periodicity and exact density arguments are written proofs.

Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.
