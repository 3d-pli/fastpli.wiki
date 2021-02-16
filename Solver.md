# Solver

## Tutorial

- [Solver](./notebooks/solver)
- [Jupyter notebook](https://github.com/3d-pli/fastpli/blob/master/examples/solver.ipynb)

## Non colliding fiber models

An important component of nerve fibers is that they are 3d objects.
Therefore, they should not overlap each other.
To achieve this, an [algorithm](https://arxiv.org/abs/1901.10284) was developed based on collision checking of conical objects, i.e. two contiguous points of a fiber.

The class `solver` checks a given fiber model for collisions and resolves these collisions iteratively by small displacements.

To account for the flexibility of fibers, they are continuously divided into segments. These segments are modeled geometrically as cones.

A parallel implementation of an octree is used to run the collision detection algorithm between these cones.

## Examples

### Curved bundle

Preparing Models and defining bounding conditions
The fiber bundles are prepared as shown in the [sandbox](./Sandbox) explained. Additionally each fiber will get a random radius.

The solver algorithm splits each fiber into almost equal fiber segments allowing to separate the model more naturally.
The mean length of this segments is controlled via `solver.obj_mean_length`.
Since the fiber segments will move in each step of the algorithm, the curvature of the fibers can increase quite fast.
To limit this a maximal curvature radii of the fibers can be set via solver.obj_min_radius.
This means that a "circle" of point `p_i-1`, `p_i` and `p_i+1` is limited by a lower value.
Is the value exceeded, the involved fiber segments are corrected slightly.

If all conditions are fulfilled, the output is marked as solved and the model can be used for further processing.

```python
import fastpli.model.solver
import fastpli.model.sandbox
import fastpli.io
import numpy as np

phi = np.linspace(0, 1 / 2 * np.pi, 16)
fiber_bundle_trj = 200 * np.array([np.cos(phi), np.sin(phi), 0 * phi]).T
population = fastpli.model.sandbox.seeds.triangular_circle(20, 5)
fiber_radii = np.random.uniform(2.0, 10.0, population.shape[0])
fiber_bundle = fastpli.model.sandbox.build.bundle(fiber_bundle_trj,
                                                population, fiber_radii)

solver = fastpli.model.solver.Solver()
solver.fiber_bundles = [fiber_bundle]

# run solver
for i in range(1000):
    solved = solver.step()
    solver.draw_scene()
    if solved:
        break

solver.close_scene()
```

The `Solver` class allows to render the current state with `solver.draw_scene()`. Any fiber segment will be coloured in gray. Colliding fiber segments are highlighted in red.

The result looks like:

![solver curved example](images/solver_0_cropped.gif)

The resulting configuration can be save in a .dat file or .h5 (HDF5) file wich is supported via this toolbox.

```python
fastpli.io.fiber_bundles.save('curved.dat',
                              solver.fiber_bundles)
```

### Crossing Bundle

```python
import fastpli.model.solver
import fastpli.model.sandbox
import fastpli.io
import numpy as np

fiber_bundle_trj_0 = [[-150, 0, 0], [150, 0, 0]]
fiber_bundle_trj_1 = [[0, -150, 0], [0, 150, 0]]

population = fastpli.model.sandbox.seeds.triangular_circle(20, 5)

fiber_radii = np.random.uniform(2.0, 10.0, population.shape[0])
fiber_bundle_0 = fastpli.model.sandbox.build.bundle(
    fiber_bundle_trj_0, population, fiber_radii)

fiber_radii = np.random.uniform(2.0, 10.0, population.shape[0])
fiber_bundle_1 = fastpli.model.sandbox.build.bundle(
    fiber_bundle_trj_1, population, fiber_radii)

solver = fastpli.model.solver.Solver()
solver.omp_num_threads = 2
solver.fiber_bundles = [fiber_bundle_0, fiber_bundle_1]
solver.obj_min_radius = 10
solver.obj_mean_length = 30

# run solver
for i in range(1000):
    solved = solver.step()
    if i % 5 == 0:
        solver.draw_scene()
    if solved:
        break

solver.close_scene()

fastpli.io.fiber_bundles.save('crossing.dat',
                              solver.fiber_bundles)
```

![solver crossing example](images/solver_1_cropped.gif)

## Additional Parameters/Functions

| parameter                | meaning                                                               | recommendation                                                                      |
| ------------------------ | --------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| `Solver.obj_min_radius`  | minimal bending radius between two segments                           | ~ 8 \* fiber radius                                                                 |
| `Solver.obj_mean_length` | mean segment length of fibers                                         | ~ 4 \* fiber radius                                                                 |
| `Solver.omp_num_threads` | Number of maximal threads:                                            | 1, 2, or 8                                                                          |
| `Solver.drag`            | drag value. The speed of each point is multiplied by after each step. | 0                                                                                   |
| `Solver.col_voi`         | collision volume, in which the collision should be checked            | be careful, not fully optimized and tested yet                                      |
| `Solver.num_steps`       | number of current steps                                               | you can set the value, if you wish to continue from a previous partial solved state |
| `Solver.draw_scene()`    | renders scene steps                                                   |                                                                                     |
| `Solver.save_ppm()`      | saves scene as ppm file                                               |                                                                                     |
