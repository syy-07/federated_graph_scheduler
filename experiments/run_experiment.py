from src.data_generator import generate_clusters
from src.federated import local_embedding,aggregate
from src.baseline import baseline
from src.scheduler import scheduler
from src.evaluation import compare

if __name__=='__main__':
    clusters=generate_clusters()
    b=baseline(clusters)
    g=aggregate([local_embedding(c) for c in clusters])
    p=scheduler(g)
    print(compare(b,p))
