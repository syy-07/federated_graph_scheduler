def compare(a,b):
    return {
        'baseline':a,
        'proposed':b,
        'improvement':(a-b)/max(a,1)
    }
