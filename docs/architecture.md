# Architecture

---

## Simulation and Visualization
The simulation works independently from the visuals so that benchmarks and tets can run more specified only on the
engine.

## ParticleState
A class for storing the current state of all particles inlcuding their properties.

## Simulation
### World
The world has a fixed size of `world_size` with wrapping borders. Each particle has an `interaction_radius` in which other particles are effected by their forces. Only particles within a distance of $0 < r_{ij} < r_{max}$ are effected.

### Forces
For a consistent energy system certain limits as to how forces work have to be set. First and foremost to prevent the system from gaining unlimited energy (velocity) each particles velocity is reduced by friction. This is achieved through the formula $v_{new} = v_{old} \cdot \mu + F$, with $\mu$ being the friction coefficient.

Another constriction is the effect of interactions being parted into 2 different sections. As one particle approaches another both would collapse into each other if there is no repelling involved. If the particles normalized distance is closer than some threshold $\beta$, it is repelled stronger the closer it gets, up to a maximum of $1$.
If the particle is in the range $\beta < r_{ij} < r_{max}$ the attraction is expressed as scaled triangle function. The force function as a whole can be written as:

$$f(q) = \begin{cases}
\dfrac{q}{\beta} - 1, & \text{if } 0 < q < \beta\\
a \cdot \left(1- \dfrac{|2q - 1 - \beta|}{1 - \beta}\right), & \text{if } \beta \le q < 1 \\
0, & \text{if } q \le 0 \space\text{or } q \ge 1
\end{cases}$$

![Force function](docs/png/force_function.png)

## Sinmulationconfig
Class for storing simulation parameters. Additionally loads in presets from configs.

### List of all parameters
* `world_size`: determines the size of the world
* `num_particles`: the number of particles
* `num_types`: the number of different particle types
* `seed`: the seed for all random based functions, for reproducibility
* `interaction_radius`: radius size in world units
* `interaction_matrix`: matrix that stores the attraction of different particle types

---

![Architecture](docs/png/architecture.png)