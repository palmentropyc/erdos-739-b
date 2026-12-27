# Erdős 739: a positive answer for all graphs with at most 2^tau vertices, after adding Cohen subsets of tau

Second partial result on Galvin's question (must a graph with chromatic number m have subgraphs of every infinite chromatic number n < m?), proved by hand in `PROOF.md`.
Let tau < lambda be infinite regular cardinals. After adding lambda Cohen subsets of tau to a model of GCH, 2^tau = lambda and every graph with at most 2^tau vertices and chromatic number greater than tau has a subgraph of chromatic number
exactly n, for every infinite n <= tau. No large cardinal is used. For tau = aleph_1 this gives the pairs (m, aleph_1) for all graphs with at most 2^{aleph_1} vertices, with CH and 2^{aleph_1} as large as one likes, and also with 2^{aleph_0} = 2^{aleph_1} = 2^{aleph_2} = aleph_3.

A failure at (aleph_2, aleph_1) is consistent with the same values of 2^{aleph_0}, 2^{aleph_1}, 2^{aleph_2} (Komjáth 1988; our first submission for the case with CH), so these values do not decide that pair.
The question for graphs of every size, and whether GCH implies a positive answer, are not settled here.

Files: `PROOF.md` (statement, sources, proof, limits), `body.md` (short text), `src/` (two sanity checks of the finite combinatorial step; they are not part of the proof), `run_all.sh` (runs both, about 3 seconds, standard library only), `NOTES.md`, `logs/`.

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of Daniel Seijo. No human mathematician has checked it. It is not formalized.
