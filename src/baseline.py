def baseline(clusters):
    return sum(len(c['graph']) for c in clusters)
