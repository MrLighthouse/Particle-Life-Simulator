import numpy as np
import pytest

from particle_life_siimulator.engine.interaction import simulation_step
from particle_life_siimulator.engine.particles import ParticleState
from particle_life_siimulator.engine.config import SimulationConfig

CONFIG = SimulationConfig()


def test_no_interaction_outside_radius():
