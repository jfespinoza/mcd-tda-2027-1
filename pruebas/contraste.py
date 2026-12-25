"""Contraste independiente del motor del navegador con Ripser, GUDHI y Persim."""
import json
import subprocess
from pathlib import Path

import gudhi as gd
import numpy as np
from persim import bottleneck
from ripser import ripser

root = Path(__file__).resolve().parents[1]
rng = np.random.default_rng(20271)
pts = [
    rng.normal(size=(n, 2)).tolist()
    for n in range(3, 20)
    for _ in range(3)
]
pts += [rng.integers(0, 5, size=(12, 2)).tolist() for _ in range(12)]
grids = [rng.integers(0, 5, size=(8, 9)).tolist() for _ in range(30)]
diags = [[np.sort(rng.uniform(0, 8, (k, 2)), axis=1).tolist() for k in rng.integers(1, 9, 2)]
         for _ in range(50)]
js = """
const T=require('./docs/assets/js/topologia.js');
const {pts,grids,diags}=JSON.parse(require("fs").readFileSync(0,"utf8"));
const bars=p=>T.rips(p).bars.map(a=>[a.dim,a.b,a.d]);
const bd=A=>A.map(([b,d])=>({b,d}));
const out={pts:pts.map(bars),grids:grids.map(g=>[0,1,2,3,4].map(t=>T.cubical(g,t))),
diags:diags.map(([A,B])=>T.bottleneck(bd(A),bd(B)).distance)};
console.log(JSON.stringify(out));
"""
res = json.loads(subprocess.check_output(
    ["node", "-e", js], text=True, cwd=root,
    input=json.dumps(dict(pts=pts, grids=grids, diags=diags)),
))
for p, bars in zip(pts, res["pts"]):
    dgms = ripser(np.array(p), maxdim=1)["dgms"]
    for dim in range(2):
        ref = sorted(map(tuple, dgms[dim]))
        other = sorted((b, d if d is not None else np.inf) for k, b, d in bars if k == dim)
        np.testing.assert_allclose(other, ref, rtol=2e-6, atol=2e-7)
for grid, outcomes in zip(grids, res["grids"]):
    c = gd.CubicalComplex(top_dimensional_cells=np.array(grid, float))
    c.compute_persistence(homology_coeff_field=2)
    for t, row in enumerate(outcomes):
        assert c.persistent_betti_numbers(t, t)[:2] == [row["b0"], row["b1"]]
for (A, B), value in zip(diags, res["diags"]):
    np.testing.assert_allclose(bottleneck(np.array(A), np.array(B)), value)
print(f"{len(pts)} nubes, {len(grids)*5} cortes cúbicos y {len(diags)} pares de diagramas verificados.")
