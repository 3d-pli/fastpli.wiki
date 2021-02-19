# Collision free nerve fiber models

## Introduction

<img align="right" src="images/solver_0_cropped.gif" alt="fiber" width="250">

An important component of nerve fibers is that they are 3d objects.
Therefore, they should not overlap each other.
To achieve this, an [algorithm](https://arxiv.org/abs/1901.10284) was developed based on collision checking of conical objects, i.e. two connected points of a fiber.

The class `fastpli.model.Solver` checks a given fiber model for collisions and resolves these collisions iteratively by small displacements.
To account for the flexibility of fibers, they are continuously divided into segments. These segments are modeled geometrically as cones.
The average length of these segments is controlled by `solver.obj_mean_length`.
As the fiber segments move in each step of the algorithm, the curvature of the fibers can increase quite rapidly.
To limit this, a maximum radius of curvature of the fibers can be set via solver.obj_min_radius.
This means that a radius of the circle defined by the points `p_i-1`, `p_i` and `p_i+1` is limited by a lower value.
If the value is exceeded, the involved fiber segments are slightly corrected.
If all conditions are met, the output is marked as solved and the model can be used for further processing.

<img src="./images/algorithem.png" alt="algorithem" width="800">

_a) fibers, b) 3D representation, c) calculate minimum distance between segments, d) in case of collisions, move segments apart considering the minimum distance vector, e) combine/split fiber segments that are too small/long, f) check curvature of models._

A parallel CPU implementation of an octree is used to run the collision detection algorithm between these cones.

## Visualization

The `fastpli.model.Solver` class provides the method `.draw_scene()` that allows simple 3d rendering.
It is written in C++ and OpenGL 2.

### Note

> The visualization toolbox only becomes accessible if the OpenGL library is found during the compile process.
> The visualization should not be used in a Jupyter notebook because there are unresolved issues for the reinitialization process with _GLUT_.

As an example, let's look at the following code which provides two perpendicular crossing fiber bundles.
Colliding fiber segments are visualized in red.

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
        solver.draw_scene()   # <----- render scene each 5 steps
    if solved:
        break

solver.close_scene() # <----- close window
```

![solver crossing example](images/solver_1_cropped.gif)

## Parameters

| parameter                | meaning                                                               | recommendation                                                                      |
| ------------------------ | --------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| `Solver.obj_min_radius`  | minimal bending radius between two segments                           | ~ 8 \* fiber radius                                                                 |
| `Solver.obj_mean_length` | mean segment length of fibers                                         | ~ 4 \* fiber radius                                                                 |
| `Solver.omp_num_threads` | number of maximal threads:                                            | 1, 2, or 8                                                                          |
| `Solver.drag`            | drag value. The speed of each point is multiplied by after each step. | 0                                                                                   |
| `Solver.col_voi`         | collision volume, in which the collision should be checked            | be careful, not fully optimized and tested yet                                      |
| `Solver.num_steps`       | number of current steps                                               | you can set the value, if you wish to continue from a previous partial solved state |
| `Solver.draw_scene()`    | renders scene steps                                                   |                                                                                     |
| `Solver.save_ppm()`      | saves scene as ppm file                                               |                                                                                     |
