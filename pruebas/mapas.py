"""Contraste independiente por enumeración. Las cadenas se codifican como conjuntos."""
import json
import subprocess
from functools import lru_cache
from itertools import combinations, product
from math import log2
from pathlib import Path

import gudhi as gd
import numpy as np
from scipy.sparse.csgraph import shortest_path

ROOT = Path(__file__).resolve().parents[1]
JS = """
const m=require("./docs/assets/js/mapas.js");
const V=[0,1,2,3],E=m.pairs.filter(e=>e[1]<="D");
const graphs=Array.from({length:64},(_,i)=>m.flag(V,E.filter((e,j)=>i&(1<<j))));
const z=[];
for (const X of graphs)for(const Y of graphs)for(const f of [false,true])for(const q of [0,1]){
  const r=m.zigzag(X,Y,q,f);
  z.push([...r.dims,r.a,r.b,r.c,...r.bars.map(t=>t[2])]);
}
const cuts=[],routes=[];
for(const i of [0,1,2,3]){
  const {D,bars}=m.corridor(i&1,i&2);routes.push([D,bars.filter(b=>b.dim).map(b=>[b.b,b.d])]);
  for(const model of [false,true]){
    const P=m.squares(model);
    const a=m.spaces(m.grid(P,i,0),1),b=m.spaces(m.grid(P,i,1),1);
    cuts.push([a.dim,b.dim,m.image(a,b),m.restriction(P,i).bars.map(b=>[b.b,b.d])]);
  }
}
console.log(JSON.stringify({z,routes,cuts}));
"""

EDGES = ["".join(pair) for pair in combinations("ABCD",2)]


def span(rows):
    result = {frozenset()}
    for row in rows:
        result |= {item ^ row for item in result}
    return result


@lru_cache(None)
def chains(x,q):
    E = {e for k,e in enumerate(EDGES) if x & (1<<k)}
    if not q:
        return span([frozenset(v) for v in "ABCD"]),span([frozenset(e) for e in E])
    all_z = span([frozenset([e]) for e in E])
    z = {s for s in all_z if all(sum(a in e for e in s)%2 == 0 for a in "ABCD")}
    B = [frozenset({a+b,a+c,b+c}) for a,b,c in combinations("ABCD",3)]
    return z,span(b for b in B if b<=E)


def dim(R):
    n = round(log2(len(R)))
    assert 2**n == len(R)
    return n


def zz(x,y,fill,q):
    zx,bx = chains(x,q)
    zy,by = chains(y,q)
    zu,bc = chains(x|y,q)
    bu = bc if fill else {r^s for r in bx for s in by}
    p,t,r = dim(zx)-dim(bx),dim(zu)-dim(bu),dim(zy)-dim(by)
    # Las clases son cosets completos, sin elegir una base de homología.
    A = {frozenset(z^b for b in bu) for z in zx}
    B = {frozenset(z^b for b in bu) for z in zy}
    a,b,c = dim(A),dim(B),dim(A&B)
    return [p,t,r,a,b,c,p-a,t-a-b+c,r-b,a-c,b-c,c]


def main():
    out = json.loads(subprocess.check_output(["node","-e",JS],cwd=ROOT))
    for case,row in zip(product(range(64),range(64),range(2),range(2)),out["z"],strict=True):
        assert zz(*case)==row,(case,zz(*case),row)
    print(len(out["z"]),"comparaciones de zigzags en cuatro vértices.")
    for i,(matrix,bars) in enumerate(out["routes"]):
        E = "AB BC CF EF DE".split()
        if i&1:
            E.append("AD")
        if i&2:
            E.append("BE")
        A = np.zeros((6,6))
        for v,w in E:
            A[ord(v)-65,ord(w)-65] = 1
        D = shortest_path(A,directed=False)
        np.testing.assert_array_equal(matrix,D)
        st = gd.RipsComplex(distance_matrix=D,max_edge_length=6.).create_simplex_tree(max_dimension=3)
        st.persistence(homology_coeff_field=2)
        assert bars == st.persistence_intervals_in_dimension(1).tolist()
        assert st.persistence_intervals_in_dimension(2).tolist()==([[2,3]] if i==1 else [])
    for n,(p,q,r,bars) in enumerate(out["cuts"]):
        k,swap = divmod(n,2)
        assert p==q==int(k==2) and r==int(k==2 and not swap)
        expected = [[3,4]] if k<2 else [[2,3]] if k>2 else [[2,3],[3,4]] if swap else [[2,4]]
        assert sorted(bars)==expected
    print("Cuatro configuraciones de puertas y ocho cortes de bifiltraciones verificados.")


if __name__ == "__main__":
    main()
