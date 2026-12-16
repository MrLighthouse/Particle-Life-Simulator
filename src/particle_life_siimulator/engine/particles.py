import numpy as np

from .config import SimulationConfig


class ParticleState:
    def __init__(self, config: SimulationConfig):
        rng = np.random.default_rng(config.seed)
        n = config.num_particles
        self.position = rng.random(size=(n, 2), dtype=np.float32) * config.world_size
        self.velocity = np.zeros(shape=(n, 2), dtype=np.float32)
        self.type = rng.integers(0, config.num_types, size=n)
