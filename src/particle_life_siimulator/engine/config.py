import tomllib
from pathlib import Path

import numpy as np

DEFAULT_CONFIG_PATH = (
    Path(__file__).resolve().parents[3] / "configs" / "default_config.toml"
)


class SimulationConfig:
    """
    Stores constants for the simulation
    """

    def __init__(
        self,
        num_particles=100,
        seed=45239,
        num_types=4,
        max_distance=100.0,
        interaction_matrix=None,
    ):
        self.num_particles = num_particles
        self.seed = seed
        self.num_types = num_types
        self.max_distance = max_distance
        self.interaction_matrix = np.array(interaction_matrix, dtype=float)


def load_config(path=DEFAULT_CONFIG_PATH):
    with path.open("rb") as f:
        config = tomllib.load(f)

    return SimulationConfig(
        **config["Simulation"],
        interaction_matrix=config["Interaction"]["matrix"],
    )
