import numpy as np
import networkx as nx

def generate_clusters(n=4):
    clusters=[]
    for c in range(n):
        g=nx.DiGraph()
        for i in range(20):
            g.add_node(i,cost=np.random.rand()*10)
        clusters.append({
            'id':c,
            'graph':g,
            'failure':np.random.rand()*0.15,
            'capacity':1+np.random.rand()*2
        })
    return clusters
