import tomllib
from pathlib import Path

import numpy as np

DEFAULT_CONFIG_PATH = (
    Path(__file__).resolve().parents[2] / "configs" / "default_config.toml"
)


class SimulationConfig:
    """
    Stores constants for the simulation
    """

    def __init__(
        self,
        num_particles,
        num_types,
        seed,
        world_size,
        interaction_matrix,
        interaction_radius,
        frictions_coefficient,
    ):

        self.num_particles = num_particles
        self.seed = seed
        self.num_types = num_types
        self.world_size = world_size
        self.interaction_matrix = np.array(interaction_matrix)
        self.interaction_radius = interaction_radius
        self.frictions_coefficient = frictions_coefficient


def load_config(self, path=DEFAULT_CONFIG_PATH):
    """
    Loads configuration from configs
    """

    with path.open("rb") as f:
        config = tomllib.load(f)

        return SimulationConfig(**config["Simulation"], **config["Interaction"])
