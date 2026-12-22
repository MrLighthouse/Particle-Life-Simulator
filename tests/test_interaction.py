import numpy as np

from particle_life_siimulator.engine.config import load_config
from particle_life_siimulator.engine.interaction import simulation_step
from particle_life_siimulator.engine.particles import ParticleState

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


def velocity_after_one_step(x0, x1):
    """Puts two particles on a line and returns the x-velocity of the first."""
    config = load_config()
    config.num_particles = 2
    config.world_size = 100  # fixed values: the test must not depend on the TOML
    config.interaction_radius = 15.0
    state = ParticleState(config)

    state.type[:] = 0
    state.position[0] = [x0, 50]
    state.position[1] = [x1, 50]

    simulation_step(state, config)
    return state.velocity[0, 0]


def test_ttraction():
    assert velocity_after_one_step(50, 60) > 0


def test_repulsion():
    assert velocity_after_one_step(50, 53) < 0


def test_out_of_range():
    assert velocity_after_one_step(50, 70) == 0


def test_wrap_around():
    assert velocity_after_one_step(2, 92) < 0
