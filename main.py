import os

inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
f = os.listdir(inp)[0]
a = list(map(int, open(os.path.join(inp, f), "rb").read().split()))
n = a[0]
edges = sorted(zip(a[4::3], a[2::3], a[3::3]))
parent = list(range(n))
size = [1] * n
total = 0
taken = 0
need = n - 1
par = parent
sz = size
for w, u, v in edges:
    x = u
    while par[x] != x:
        par[x] = par[par[x]]
        x = par[x]
    y = v
    while par[y] != y:
        par[y] = par[par[y]]
        y = par[y]
    if x != y:
        if sz[x] < sz[y]:
            x, y = y, x
        par[y] = x
        sz[x] += sz[y]
        total += w
        taken += 1
        if taken == need:
            break
ans = total if taken == need else -1
open(os.path.join(out, f[:-3] + ".out"), "w").write(str(ans) + "\n")
