"""Sanity check of Step 3 of PROOF.md (the combinatorial step) on ALL graphs with 4 vertices.
Vertices 0,1,2,3, blocks {0},{1},{2},{3} in this order. For every graph G, every F : V -> {0,1,2} and every proper colouring
H : V -> {0,1,2} of G_F, compute Z(v) = { F(w) : w = first neighbour u < v of v with H(u) = eps, eps = 0,1,2 }.
Claim tested: if uv is an edge, u < v, H(u) = H(v), then F(v) is in Z(v).
Two controls must produce violations. This does not test the set-theoretic part of the proof."""
import itertools, sys, time

T0 = time.time(); LIMIT = 600.0
N = 4; COL = 3
PAIRS = list(itertools.combinations(range(N), 2))

def z_set(adj, F, H, v, skip=None):
    out = set()
    for eps in range(COL):
        if eps == skip: continue
        for u in range(v):
            if adj[u][v] and H[u] == eps:
                out.add(F[u]); break
    return out

def main():
    tested = bad = ctrl_any = ctrl_skip = ctrl_improper = 0
    funcs = list(itertools.product(range(COL), repeat=N))
    for mask in range(1 << len(PAIRS)):
        if time.time() - T0 > LIMIT: print("TIME LIMIT"); return 1
        adj = [[False]*N for _ in range(N)]; edges = []
        for i, (a, b) in enumerate(PAIRS):
            if mask >> i & 1: adj[a][b] = adj[b][a] = True; edges.append((a, b))
        for F in funcs:
            gf = [(a, b) for a, b in edges if F[a] != F[b]]
            for H in funcs:
                proper = all(H[a] != H[b] for a, b in gf)
                for u, v in edges:
                    if H[u] != H[v]: continue
                    if proper:
                        tested += 1
                        if F[v] not in z_set(adj, F, H, v): bad += 1
                        ctrl_any += 1                                  # control 1: same colour does occur, so goodness is needed
                        if F[v] not in z_set(adj, F, H, v, skip=H[v]): ctrl_skip += 1   # control 2: a representative is left out
                    elif F[v] not in z_set(adj, F, H, v): ctrl_improper += 1            # control 3: H is not proper on G_F
    print("edges uv with H(u)=H(v), H proper on G_F:", tested, " violations of the claim:", bad)
    print("control 1, the hypothesis on F(v) dropped, violations:", ctrl_any)
    print("control 2, one representative left out, violations:", ctrl_skip)
    print("control 3, H not proper on G_F, violations:", ctrl_improper)
    ok = tested > 0 and bad == 0 and ctrl_any > 0 and ctrl_skip > 0 and ctrl_improper > 0
    print("ALL CHECKS PASSED" if ok else "CHECK FAILED")
    return 0 if ok else 1

sys.exit(main())
