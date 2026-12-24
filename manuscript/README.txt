Counting Hamiltonian paths avoiding finite pattern lists on ordered graphs of bounded vertex separation. Extending He's solution to Nadler's bounded-jump counting question

Haobo Ma and Wenlin Zhang, 24 December 2026. CC BY 4.0.
https://creativecommons.org/licenses/by/4.0/

Build with Tectonic 0.17.0 using tectonic note.tex, or run pdflatex note.tex
twice. The bibliography is part of the source. For a fixed PDF date set
SOURCE_DATE_EPOCH=1798070400 before compiling with Tectonic.

Run with Python 3.10 or later, standard library only.

python3 verify.py
    210 exact word-set comparisons for ten forbidden lists, 0 <= m <= 2
    and 0 <= n <= 6. See PATTERN_LISTS for the lists.
python3 check_graph.py
    650 word-set comparisons using all ordered edge subsets for 0 <= n <= 4
    at these three bandwidth bounds and the same ten lists.
python3 check_product.py
    650 ordered matrix products compared with direct path enumeration
    on those same graphs. Each layer uses prefixes of the allowed words
    before edge filtering. An unpaired matrix carries over unchanged.
    These finite tries depend on n. The uniform automaton is proved in §2.
python3 check_slots.py
    760 avoidance comparisons on all 76 ordered simple graphs on [n]
    for 0 <= n <= 4, over all 4,166 assignments of the three edge marks.
    The first free slot is used after releases. A second test checks
    reconstruction of the 97 fans with 4 <= n <= 100 using two slots.
    The program checks finite encodings and directed path predicates.

https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/Combinatorics/Nadler/NadlerFiniteState.lean#L695
The Lean declarations cover the successor words, uniform automaton,
exact permutation counts and suffix counter width. Sections 3 through 5
give the bit complexity, graph argument and corollaries.
