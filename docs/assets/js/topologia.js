/* Algoritmos didácticos para ejemplos pequeños. Sin dependencias de red.
 * Los símplices se ordenan por valor, dimensión y orden lexicográfico.
 * H_0 y H_1 sobre F_2. Las matrices se almacenan por columnas dispersas.
 */
(function (root) {
  "use strict";
  const dist = (p, q) => Math.hypot(...p.map((x, i) => x - q[i]));
  const lex = (a,b) => {
    for (let k=0;k<a.length;k++) if (a[k] !== b[k]) return a[k]-b[k];
    return 0;
  };

  function xor(a,b) {
    // Diferencia simétrica de listas crecientes de índices.
    const c=[];
    let i=0,j=0;
    while (i<a.length || j<b.length) {
      if (j===b.length || a[i]<b[j]) c.push(a[i++]);
      else if (i===a.length || b[j]<a[i]) c.push(b[j++]);
      else { i++; j++; }
    }
    return c;
  }
  function reduceComplex(faces, trace=false) {
    const ordered=faces.map(([v,t]) => ({v:[...v].sort((a,b)=>a-b),t,dim:v.length-1}))
        .sort((a,b) => a.t-b.t || a.dim-b.dim || lex(a.v,b.v));
    const index=new Map(), pivots=new Map(), bases=[], reduced=[], pairs=[], events=[];
    const births=new Set();
    for (let j=0;j<ordered.length;j++) {
      const {v,t,dim}=ordered[j];
      if (!v.length || new Set(v).size!==v.length || index.has(v.join()) || !Number.isFinite(t))
        throw new Error("Se requiere una filtración finita sin símplices repetidos.");
      let col=[];
      if (dim) col=v.map((_,i) => index.get(v.filter((x,k)=> k!==i).join()));
      if (col.some(i=>i===undefined)) throw new Error("Falta una cara o aparece después de su coface.");
      col.sort((a,b)=>a-b);
      index.set(v.join(),j);
      let basis=(dim<2 || trace) ? [j] : [];
      const original=col, adds=[];
      while (col.length && pivots.has(col.at(-1))) {
        const k=pivots.get(col.at(-1));
        col=xor(col,reduced[k]);
        if (basis.length) basis=xor(basis,bases[k]);
        if (trace) adds.push(k);
      }
      if (!col.length) births.add(j);
      else {
        const i=col.at(-1);
        pivots.set(i,j);
        births.delete(i);
        pairs.push({dim:ordered[i].dim,b:ordered[i].t,d:t,i,j,rep:col});
      }
      reduced.push(col);
      bases.push(basis);
      if (trace) events.push({original,adds,col,pivot:col.at(-1)});
    }
    for (const i of births) {
      const f=ordered[i];
      pairs.push({dim:f.dim,b:f.t,d:Infinity,i,j:null,rep:bases[i]});
    }
    const bars=pairs.filter(a=>a.dim<=1 && a.b<a.d)
        .sort((a,b)=>a.dim-b.dim || (b.d-b.b)-(a.d-a.b) || a.i-b.i);
    return {ordered,pairs,bars,events};
  }

  function rips(points,{metric=dist,triangles=true,trace=false}={}) {
    const n=points.length;
    if (n>48) throw new Error("La versión didáctica admite hasta 48 puntos.");
    const D=points.map(a=>points.map(b=>metric(a,b)));
    const faces=points.map((_,i)=>[[i],0]);
    for (let i=0;i<n;i++) for (let j=i+1;j<n;j++) {
      faces.push([[i,j],D[i][j]]);
      if (triangles) for (let k=j+1;k<n;k++)
        faces.push([[i,j,k],Math.max(D[i][j],D[j][k],D[i][k])]);
    }
    return {...reduceComplex(faces,trace),D};
  }

  const alive=(a,t)=>a.b<=t && t<a.d;
  const betti=(bars,t,k)=>bars.filter(a=>a.dim===k && alive(a,t)).length;
  const tent=(a,t)=>Math.max(0,Math.min(t-a.b,a.d-t));
  const landscape=(bars,t)=>bars.map(a=>tent(a,t)).sort((a,b)=>b-a);

  // Emparejamiento bipartito aumentado con copias de la diagonal.
  function bottleneck(A,B) {
    const n=A.length,m=B.length,N=m+n;
    if (!N) return {distance:0,pairs:[]};
    if ([...A,...B].some(p=>!Number.isFinite(p.d)||p.d<p.b))
      throw new Error("Esta rutina sólo compara intervalos finitos.");
    const toDiag=p=>(p.d-p.b)/2;
    const M=Array.from({length:N},(_,i)=>Array.from({length:N},(_,j)=>
      i<n && j<m ? Math.max(Math.abs(A[i].b-B[j].b),Math.abs(A[i].d-B[j].d))
      : i<n ? toDiag(A[i]) : j<m ? toDiag(B[j]) : 0));
    function match(r) {
      const col=Array(N).fill(-1);
      function visit(i,seen) {
        for (let j=0;j<N;j++) if (M[i][j]<=r && !seen[j]) {
          seen[j]=true;
          if (col[j]===-1 || visit(col[j],seen)) {col[j]=i;return true;}
        }
        return false;
      }
      for (let i=0;i<N;i++) if (!visit(i,[])) return null;
      return col;
    }
    const costs=[...new Set(M.flat())].sort((a,b)=>a-b);
    let lo=0,hi=costs.length-1;
    while (lo<hi) {
      const mid=(lo+hi)>>1;
      if (match(costs[mid])) hi=mid;
      else lo=mid+1;
    }
    const distance=costs[lo];
    const pairs=match(distance).map((i,j)=>({a:i<n?i:null,b:j<m?j:null,cost:M[i][j]}))
      .filter(z=>z.a!==null || z.b!==null);
    return {distance,pairs};
  }

  function unionFind(n) {
    const p=Array.from({length:n},(_,i)=>i);
    function find(x) {while (p[x]!==x) {p[x]=p[p[x]]; x=p[x];} return x;}
    function join(x,y) {
      const a=find(x),b=find(y);
      if (a===b) return false;
      p[b]=a;
      return true;
    }
    return {find,join};
  }
  function mst(points,metric=dist) {
    const n=points.length,edges=[],result=[],uf=unionFind(n);
    for (let i=0;i<n;i++) for (let j=0;j<i;j++) edges.push([metric(points[i],points[j]),i,j]);
    edges.sort((a,b)=>a[0]-b[0]);
    for (const [w,i,j] of edges) if (uf.join(i,j)) result.push({w,i,j});
    return result;
  }
  // Unión de píxeles CERRADOS en el plano. Los contactos en las esquinas cuentan.
  function cubical(grid,t) {
    const w=grid[0].length+1, uf=unionFind(w*(grid.length+1)),verts=new Set(),edges=new Set();
    let F=0;
    grid.forEach((row,y)=>row.forEach((value,x)=>{
      if (value>t) return;
      F++;
      const a=y*w+x;
      for (const [i,j] of [[a,a+1],[a,a+w],[a+1,a+1+w],[a+w,a+1+w]]) {
        verts.add(i); verts.add(j); edges.add(i+','+j); uf.join(i,j);
      }
    }));
    const V=verts.size,E=edges.size,b0=new Set([...verts].map(uf.find)).size;
    return {V,E,F,b0,b1:b0-V+E-F,chi:V-E+F};
  }
  function mapper(points,lens,count,overlap,tol) {
    const values=points.map(lens),a=Math.min(...values),b=Math.max(...values);
    const width=(b-a)/(count-(count-1)*overlap);
    const nodes=[],edges=[],cover=[];
    for (let k=0;k<count;k++) {
      const low=a+k*width*(1-overlap),high=low+width;
      cover.push([low,high]);
      const ids=values.map((v,i)=>i).filter(i=>values[i]>=low-1e-10 && values[i]<=high+1e-10);
      const u=unionFind(points.length);
      for (const i of ids) for (const j of ids) if (i<j && dist(points[i],points[j])<=tol) u.join(i,j);
      const groups=new Map();
      for (const i of ids) {
        if (!groups.has(u.find(i))) groups.set(u.find(i),[]);
        groups.get(u.find(i)).push(i);
      }
      for (const members of groups.values()) {
        nodes.forEach((g,i)=>{if (g.members.some(m=>members.includes(m))) edges.push([i,nodes.length]);});
        nodes.push({members,k});
      }
    }
    return {nodes,edges,cover};
  }

  const api={dist,xor,reduceComplex,rips,alive,betti,tent,landscape,bottleneck,mst,cubical,mapper};
  if (typeof module!=="undefined" && module.exports) module.exports=api;
  else root.TDA=api;
})(globalThis);
