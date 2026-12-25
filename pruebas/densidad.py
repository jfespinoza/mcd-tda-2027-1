"""Contrasta las barras de los cortes en el navegador con GUDHI y con un cálculo puntual."""
from itertools import combinations
import json
import subprocess
from pathlib import Path
import numpy as np
from scipy.spatial.distance import pdist,squareform
import gudhi as gd

ROOT=Path(__file__).resolve().parents[1]
JS="""const {calculate}=require('./docs/assets/js/densidad.js'), out=[];
for(const kind of ["empty","single","burst"]) for(let k=1;k<=5;k++) {
  const score=calculate(kind,k,2,"all").score;
  for(const mode of ["all","degree","cut"]) {
    const tests=mode!=="cut"?[.85]:[...new Set([0,.85,1,2,...score,...score.map(x=>x-.00001)])];
    for(const t of tests) {
      const {bars,ids,ordered}=calculate(kind,k,t,mode);
      out.push([kind,k,t,mode,ids,ordered.length,bars.map(v=>[v.b,v.d])]);
    }
  }
}
console.log(JSON.stringify(out));"""


def reference(sample,k,t,mode):
    ring=np.array([[np.cos(i*np.pi/4),np.sin(i*np.pi/4)] for i in range(8)])
    if sample=='single':
        z=np.vstack([ring,[0,0]])
    elif sample=='burst':
        z=np.vstack([ring,[[.04,0],[-.02,.02*np.sqrt(3)],[-.02,-.02*np.sqrt(3)]]])
    else:
        z=ring
    D=np.round(squareform(pdist(z)),10)
    dist=np.sort(D,axis=1)[:,k]
    ids=[i for i in range(len(z)) if mode!="cut" or dist[i]<=t]
    st=gd.SimplexTree()
    for i in ids:
        st.insert([i],dist[i] if mode=="degree" else 0)
    for i,j in combinations(ids,2):
        st.insert([i,j],max(D[i,j],st.filtration([i]),st.filtration([j])))
    st.expansion(2)
    if ids:
        st.compute_persistence(homology_coeff_field=2,persistence_dim_max=True)
        ref=st.persistence_intervals_in_dimension(1)
    else:
        ref=[]
    return sorted(map(tuple,ref)),ids,st.num_simplices(),D


def main():
    data=json.loads(subprocess.check_output(["node","-e",JS],cwd=ROOT))
    checked=0
    for case,k,t,mode,ids,faces,bars in data:
        ref,J,n,D=reference(case,k,t,mode)
        assert ids==J and faces==n
        np.testing.assert_allclose(sorted(bars),ref,rtol=0,atol=2e-10)
        if mode!="degree":
            continue
        for s in sorted(set(D.flatten())|{.85,1.15,2.0}):
            # Cuenta vecinos en la nube sin filtrar y reconstruye desde cero.
            idx=np.flatnonzero((D<=s).sum(axis=1)-1>=k)
            val=0
            if len(idx)>=3:
                tree=gd.RipsComplex(distance_matrix=D[np.ix_(idx,idx)],max_edge_length=s).create_simplex_tree(max_dimension=2)
                tree.compute_persistence(homology_coeff_field=2,persistence_dim_max=True)
                val=sum(b<=s<d for b,d in tree.persistence_intervals_in_dimension(1))
            assert val==sum(b<=s<d for b,d in bars)
            checked+=1
    print(len(data),"cortes contra GUDHI y",checked,"comprobaciones puntuales por grado")


if __name__=="__main__":
    main()
