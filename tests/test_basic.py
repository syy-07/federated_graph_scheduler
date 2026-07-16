from src.data_generator import generate_clusters

def test_basic():
    assert len(generate_clusters())>0
