# Refuting Sheffield and Xi’s conjecture on abelian Cayley realizations

Haobo Ma and Wenlin Zhang — CC BY 4.0.

Build `note.tex` with `tectonic note.tex` (Tectonic 0.17.0), or run
`pdflatex note.tex` twice. The bibliography is included in the TeX file.
To reproduce the finite tables, run `python3 verify.py` with Python 3.10 or
newer and compare its output with `witness-counts.txt`.

The finite checks count the neighbors and induced neighborhood edges in the
two explicit twelve-vertex descriptions and verify the displayed bijection
preserves adjacency and nonadjacency. The general statements in Sections 3
and 4 have written proofs. The PDF links the Lean declarations that cover the
two neighborhood counts and the abelian obstruction, and their consequence
for Conjecture 1.
