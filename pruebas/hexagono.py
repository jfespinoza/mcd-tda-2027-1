from itertools import chain
import numpy as np, gudhi as gd
v=np.array([[1.,0],[.5,np.sqrt(3)/2],[-.5,np.sqrt(3)/2],[-1,0],[-.5,-np.sqrt(3)/2],[.5,-np.sqrt(3)/2]])
rng=np.random.default_rng(20271)
for i,p in enumerate(chain([[0,0],[1,0],[np.sqrt(3)-1,0],[.5,0],[0.9,0],[100,0]],v,rng.uniform(-2,2,(500,2)),rng.uniform(-.62,.62,(500,2)))):
    X=np.vstack([v,p]); R=np.linalg.norm(v-p,axis=1).max()
    st=gd.RipsComplex(points=X,max_edge_length=110).create_simplex_tree(max_dimension=3)
    st.persistence(homology_coeff_field=2,min_persistence=1e-10)
    for j,a,b in [(1,1.,min(R,np.sqrt(3))),(2,np.sqrt(3),min(2.,R))]:
        x=st.persistence_intervals_in_dimension(j)
        y=np.array([[a,b]]) if b>a+1e-10 else np.empty((0,2))
        np.testing.assert_allclose(x,y,rtol=1e-10,atol=1e-12)
print('Verificado en',i+1,'posiciones')
