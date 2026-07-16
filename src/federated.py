def local_embedding(cluster):
    return [
        len(cluster['graph'].nodes()),
        len(cluster['graph'].edges()),
        cluster['failure']
    ]

def aggregate(values):
    return [
        sum(v[i] for v in values)/len(values)
        for i in range(len(values[0]))
    ]
