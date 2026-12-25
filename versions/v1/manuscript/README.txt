Total nonnegativity for duals of UMEL-shellable posets — An answer to the question of Coron, Ferroni and Li
Haobo Ma and Wenlin Zhang

Build note.pdf in this directory with Tectonic 0.17.0
    tectonic note.tex
Alternatively run pdflatex note.tex twice. The bibliography is in note.tex.
Theorem 1 and its Lean sources concern all finite bounded graded
UMEL-shellable posets. Corollary 2, the greedy test in Section 3 and
Theorem 3 on polynomial minors have written proofs in the note.

Optional finite checks for Section 3 use Python 3.9 or later
    python3 check.py
The script enumerates admissible index sequences, evaluates determinants
over the integers, and compares their signs with the greedy test. It uses
all orders of minors, including order zero. It checks all monotone descent
arrays for ranks 0 through 3 with one to three labels at every nonterminal
rank and none at the last. For zero-based label x at rank r, the width is
1 + ((r + x) mod 3). These are abstract networks. They need not arise from
posets. Of 113120 minors in 1664 networks, 63858 are positive.

For Boolean lattices of ranks 0 through 6, label a cover by the element
added, in natural order. With k labels remaining, choosing index i leaves
i-1 smaller labels, each of width one. At starting rank a in rank n,
the number of supersets of rank b is binomial(n-a, b-a) for b at least a.
The script also compares each such entry with this count.

There are 4706 Boolean minors, of which 2054 are positive.

Optional polynomial checks for Section 4 use the same Python version
    python3 support.py
Keep check.py in the same directory. Run both programs with assertions
enabled. In ranks 0 through 3 take one or two labels in each nonterminal
column, height zero at the end, and every weakly increasing landing map.
For all choices of equal-size row and column sets, support.py expands
the determinant as a signed polynomial by enumerating crossing words.
It compares this expansion with integer arrays satisfying (2) and (3),
checks the greedy test and verifies all coefficients in the support are
one. For dilation q it enumerates all blocks with coordinates in [0,q]
and sum q times the number of sources minus sinks up to that cut. These
bounds follow from capacity and from summing the conservation equations.
It compares feasible arrays against all q-fold sums of exponent vectors
and checks the explicit rounded decomposition, for q = 1, 2, 3.

Expected totals across 123 networks and 7714 minors are 6167 monomials.
The integer point counts for q = 1, 2, 3 are 6167, 8724, 11853.

Copyright 2026 Haobo Ma and Wenlin Zhang. CC BY 4.0.
https://creativecommons.org/licenses/by/4.0/
