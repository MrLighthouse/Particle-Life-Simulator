from particle_life_siimulator.engine.config import load_config
from particle_life_siimulator.engine.interaction import simulation_step
from particle_life_siimulator.engine.particles import ParticleState


def velocity_after_one_step(x0, x1):
    """Puts two particles on a line and returns the x-velocity of the first."""
    config = load_config()
    config.num_particles = 2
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
