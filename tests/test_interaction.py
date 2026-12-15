import numpy as np

from particle_life_siimulator.engine.config import load_config


config = load_config()


def test_matrix_shape():
   
    assert config.interaction_matrix.shape == (config.num_types, config.num_types)


def test_matrix_not_symmetric():
   
    m = config.interaction_matrix
    assert not np.allclose(m, m.T)


def test_matrix_depends_on_both_types():
   
    m = config.interaction_matrix
    assert m[1, 0] == -0.7
    assert m[0, 1] == -0.3

