# 739-b - working notes

First result (folder 1175, submission eeam0i): consistent failure at (aleph_2, aleph_1) with CH. This folder: positive side.

## Route
1. Aim: failure with GCH, by an iteration with conditions of size < lambda. Gap: no control of chi(G) > kappa when the supports of the conditions grow.
2. Reason for the gap, seen from Shelah's proof of Sh:347 Theorem 4.1: if F is Cohen generic over a model that contains G, and chi(G_F) < n, one can choose the values of F against the colouring of G_F and then G itself has few colours. So adding Cohen subsets works for the positive answer.
3. Version with tau generic functions at once and blocks closed under supports: Theorem 1. No guessing sequence, no condition on small subgraphs, any number of vertices up to 2^tau, singular sizes included.

## Tried and not used
- Graphs of every size (more than 2^tau vertices). For G in the ground model the argument works for any size if enough coordinates are added; for G in the extension the edges at v may depend on all coordinates of v. Not solved.
- Sh:347 Section 5 (a model from a supercompact cardinal in which chi > aleph_n reflects to subgraphs with fewer than aleph_omega vertices), combined with collapses, might give all sizes for n < aleph_omega. Not carried out; it would need a full Prikry-type construction.
- The variant for lambda regular when all smaller subgraphs have chi <= tau (a forcing analogue of Theorem 4.1). True by the same idea with a decreasing sequence of length lambda, but not needed.

## Sources opened
- Shelah Sh:347 (scan, all pages). Review of Komjáth 1988 on the MaRDI portal (Q1117946). Source of the paper of submission 96a4h8, sections 1 and 2, with a text search of the rest for "Cohen" (no occurrence). Page of Problem 739 and our review eeam0i on erdosproblemaday.com.
- Komjáth 2002 (author's copy), his 2013 survey chapter and arXiv 2410.14359 (Corollary 74) were opened during the review.
- Not opened: Komjáth 1988, Foreman-Laver 1988, Foreman 1998, Baumgartner 1984, Galvin 1973. zbMATH's robots.txt excludes our crawler and Springer Link answered 503, so neither was used.
- Shelah's introduction says that Komjáth showed the (aleph_2, aleph_1) question "in fact independent"; the review of that paper mentions only the negative model. If the paper contains a positive model as well, it should be compared with Corollary 3.

## Searches (27 and 28 December 2026)
- ops/status.py 739: open. ops/mm.py 739: open for partials, 1 counted (ours).
- ops/ghprior.sh 739: palmentropyc/erdos-739 (ours), Javilop/erdos-739-chromatic-interpolation (only branch main), Javilop/erdos-739-lean-full (branches main and wpd-cut: Lean work on the forcing half of 96a4h8). Code search "Galvin chromatic Cohen subsets", "erdos_739 Cohen", "chromatic number exactly aleph_1 subgraph Cohen": nothing.
- SerafimBatzoglou/supercompact-galvin: another "Galvin property" (measures on P_kappa(lambda)), unrelated.
- ops/ghtree.py 739: Lean files for the countable and induced variants, nothing on Cohen extensions.
- ops/ztitle.py 739 and ops/zfile.py 739: Yi Yu 24733674, 24733751, 24803116 (GCH with n singular, shift graphs, disjoint subgraphs); nothing close.
- ops/dcs.py "chromatic number AND subgraph AND (Cohen OR forcing)" (8), "Galvin AND chromatic" (8): nothing close.
- ops/prior.py, 6 queries: DataCite nothing for four, a time-out for two, which were repeated in other words with ops/dcs.py ("Erdős Problem 739": 6 records, all by Yi Yu among those shown; "subgraphs AND infinite chromatic number": 8, nothing close). OpenAlex answered HTTP 429 to every query, so that part is NOT completed.
- arXiv API, 5 queries: closest 2312.01828 (Hajnal-Máté graphs and Cohen reals), about finite subgraphs. Web search, 3 queries: nothing.

## Doubts
- Simplicity: the proof is short, so a set theorist may know it. We found no trace.
- The proof was reread once from the start by its author after writing; two wording changes, no gap found. The independent reading is described at the end of this file.
- Point to attack first: Fact B together with (*). The models V[C|A][K] and W coincide when A omits one coordinate, so the independence must be read on names, as written there.

## Review before publication
A second Claude agent (Opus 5.6) rederived the proof by hand, without the author's conclusions. Verdict: Theorem 1 and Corollaries 2-4 correct. What it changed:
1. Fact B needed the hypothesis that the condition p forces that n is a cardinal. Added there, and in the choice of p_0 in Step 1.
2. Corollary 4 was described as newer than it is. Section 2 now says which part follows from Shelah's Theorem 4.1 under V = L.
3. Credits added: Komjáth 2002 (page 1), Foreman 1998, Eskew-Hayut Corollary 74, de Bruijn-Erdős for n = aleph_0.
4. On "in fact independent" in Shelah's introduction: the reader understands it as "the failure is consistent"; the positive side there is V = L. Komjáth's papers of 2002, 2011 and 2013 cite the 1988 paper only for the negative model.
5. No conflict with the negative models: there the colourings of the subgraphs are forced by an iteration whose later steps depend on earlier generic objects, while Theorem 1 needs a product R x Q with Q in the ground model.
Its own program tested the last step of the proof (Step 3) on 123,053 random finite instances without a failure; two controls with a hypothesis removed fail.
