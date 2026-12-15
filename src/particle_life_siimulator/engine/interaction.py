import numpy as np

from .config import SimulationConfig
from .particles import ParticleState

CONFIG = SimulationConfig()


def simulation_step(particles: ParticleState, threshold: float = 0.4) -> None:
    pos = particles.position
    vel = particles.velocity
    difference = pos[None, :, :] - pos[:, None, :]
    difference = difference - CONFIG.world_size * np.round(
        difference / CONFIG.world_size
    )
    distance = np.linalg.norm(difference, axis=2)
    distance_norm = distance / CONFIG.interaction_radius

    attraction = CONFIG.interaction_matrix[
        particles.type[:, None], particles.type[None, :]
    ]

    valid = (0.0 < distance) & (distance_norm < 1.0)
    near_mask = valid & (distance_norm < threshold)
    far_mask = valid & (~near_mask)

    forces = np.zeros_like(distance_norm, dtype=np.float32)

    # Linear negative Attraction for particles in threshold
    forces[near_mask] = (distance_norm[near_mask] / threshold) - 1.0

    # Triangle Function attraction for particles in threshold zone and interaction radius
    forces[far_mask] = attraction[far_mask] * (
        1.0
        - np.abs(2.0 * distance_norm[far_mask] - 1.0 - threshold) / (1.0 - threshold)
    )

    inverse_distance = np.zeros_like(distance)
    inverse_distance[valid] = 1.0 / distance[valid]

    pairwise_forces = difference * (forces * inverse_distance)[:, :, None]
    total_forces = np.sum(pairwise_forces, axis=1)

    vel[:] = vel * CONFIG.frictions_coefficient + total_forces
    pos[:] = (pos + vel) % CONFIG.world_size
