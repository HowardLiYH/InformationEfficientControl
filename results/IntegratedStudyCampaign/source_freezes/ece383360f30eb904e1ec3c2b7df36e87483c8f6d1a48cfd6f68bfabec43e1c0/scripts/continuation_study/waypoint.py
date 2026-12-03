"""Established graph-waypoint pattern on frozen NGC geometry, NOT SoRB.

No learned directed reachability or new supervision. Nodes/edges retain source
exclusions. The waypoint has a geometric local-radius rule, without a guarantee
that the low-level controller can reach it.
"""
import heapq,json
import numpy as np
import torch
from scipy.spatial.distance import cdist
from scipy.sparse import csr_matrix
from pusht_runtime import ROOT,module

class TargetNGC(torch.nn.Module):
 def __init__(self,ngc,target):
  super().__init__();self.ngc=ngc;self.register_buffer('target',torch.as_tensor(target,dtype=torch.float32).reshape(1,1,-1))
 def forward(self,info):return self.ngc(dict(info,goal_emb=self.target.expand(info['predicted_emb'].shape[0],-1,-1)))

class Waypoints:
 def __init__(self,ngc):
  self.ngc=ngc;nodes=ngc.nodes.numpy().astype(np.float64)
  self.source=module('campaign_source_graph','references/ApplicationBridge/ngc/ngc/graph.py')
  distance=cdist(nodes,nodes);np.fill_diagonal(distance,np.inf)
  linked,bridges=self.source.link_graph(distance,15,'mutual')
  expected=json.loads((ROOT/'results/DAC1/10-source-graph-storage-resumed/graph.json').read_text())['bridges']
  assert [list(x) for x in bridges]==expected
  row,col=np.nonzero(linked);self.edges=csr_matrix((distance[row,col],(row,col)),shape=distance.shape);self.edges.sort_indices();self.trees={};self.bridges=bridges
 def tree(self,target):
  if target in self.trees:return self.trees[target]
  n=self.edges.shape[0];ds=np.full(n,np.inf);parent=np.full(n,-1,int);done=np.zeros(n,bool);ds[target]=0;heap=[(0.,target)]
  while heap:
   cost,i=heapq.heappop(heap)
   if done[i]:continue
   done[i]=True
   for k in range(self.edges.indptr[i],self.edges.indptr[i+1]):
    j=int(self.edges.indices[k]);new=cost+self.edges.data[k]
    if not done[j] and new<ds[j]:ds[j]=new;parent[j]=i;heapq.heappush(heap,(new,j))
  assert done.all();self.trees[target]=(ds,parent);return ds,parent
 def choose(self,current,goal):
  q=torch.as_tensor(current,dtype=torch.float32)[None];g=torch.as_tensor(goal,dtype=torch.float32)[None]
  qi,qd,qr=self.ngc.attach(q);gi,gd,gr=self.ngc.attach(g)
  direct=float(torch.linalg.vector_norm(q-g));radius=float(qr[0])
  if direct<=min(radius,float(gr[0])):return np.asarray(goal),dict(target='goal',direct=True,local_radius=radius,path=[])
  routes=[]
  for i,di in zip(qi[0].tolist(),qd[0].tolist()):
   for j,dj in zip(gi[0].tolist(),gd[0].tolist()):routes.append((di+float(self.ngc.graph_distance[i,j])+dj,i,j))
  cost,i,j=min(routes);dist,parent=self.tree(j);path=[i]
  while path[-1]!=j:
   nxt=int(parent[path[-1]]);assert nxt>=0 and nxt not in path;path.append(nxt)
  actual=torch.linalg.vector_norm(self.ngc.nodes[path]-q,dim=1).numpy()
  outside=[k for k,d in enumerate(actual) if d>radius]
  if not outside:return np.asarray(goal),dict(target='goal',direct=False,local_radius=radius,path=path,qualification='all graph route nodes within local radius')
  target=path[outside[0]]
  return self.ngc.nodes[target].numpy().copy(),dict(target=target,direct=False,local_radius=radius,path=path,route_cost=cost,first_outside_index=outside[0],policy_conditioned_edges=False)
