# Solver:

The `Solver` class main purpase is to check a given fiber model for collisions and iteratively solving these collions by small displacements [^vcs].

[^vcs]: <https://arxiv.org/abs/1901.10284>

The solver takes [`fiber_bundles`](./FiberBundles) as input (see [Objects](./FiberBundles)).

To enable a collision search algorithm, the fibers have to split into segments. These segments are geometrically modeled as cones. All cones can then be check for a collision with neighboring cones. The colliding segments will be coloured red.

## Example

#### curved

Solving collision of fibers inside a fiber bundle:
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
```

The `Solver()` class allows to render the current state with `solver.draw_scene()`. Any fiber segment will be coloured in gray. Collidinig segemts are highlighted in red.

The result looks like:

![](images/solver_0.gif)

#### crossing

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
solver.fiber_bundles = [fiber_bundle_0, fiber_bundle_1]
solver.obj_min_radius = 10
solver.obj_mean_length = 30

# additional parameter, 0 means disabled
# solver.drag = 0
# solver.obj_min_radius = 0
# solver.obj_mean_length = 0
# solver.omp_num_threads = 1

# run solver 
for i in range(1000):
    solved = solver.step()
    if i % 5 == 0:
        solver.draw_scene()
    if solved:
        break

fastpli.io.fiber_bundles.save('fastpli.example.solver.dat',
                              solver.fiber_bundles)
```

![](images/solver_1.gif)

## Additional Parameters/Functions

| parameter                | meaning                                                                  | recommendation                                                                      |
| ------------------------ | ------------------------------------------------------------------------ | ----------------------------------------------------------------------------------- |
| `Solver.obj_min_radius`  | minimal bending radius between two segments                              | ~ 8 * fiber radius                                                                  |
| `Solver.obj_mean_length` | mean segment length of fibers                                            | ~ 4 * fiber radius                                                                  |
| `Solver.omp_num_threads` | Number of maximal threads:                                               | 1, 2, or 8                                                                          |
| `Solver.drag`            | drag value. The speed of each point is multiplied by it after each step. | 0                                                                                   |
| `Solver.col_voi`         | collision volume, in which the collision should be checked               | be careful, not fully optimized and tested yet                                      |
| `Solver.step_num`        | number of current steps                                                  | you can set the value, if you wish to continue from a previous partial solved state |
| `Solver.draw_scene()`    | renders scene steps                                                      |                                                                                     |
| `Solver.save_ppm()`      | saves scene as ppm file                                                  |                                                                                     |
