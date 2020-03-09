# Solver:

The `Solver` class main purpase is to check a given fiber model for collisions and iteratively solving these collions by small displacements [^vcs].

[^vcs]: <https://arxiv.org/abs/1901.10284>

The solver takes [`fiber_bundles`](./FiberBundles) as input (see [Objects](./FiberBundles)).

To enable a collision search algorithm, the fibers have to split into segments. These segments are geometrically modeled as cones. All cones can then be check for a collision with neigboring cones.

Additionally the bending radius can be controlled by `solver`.

### Example:
Solving collision of fibers inside a fiber bundle:
```python
import fastpli.solver
import fastpli.io

# fiber = [[x, y, z, r], [...]]
# fiber_bundle = [fiber, ...]
# fiber_bundles = [fiber_bundle, ...]

solver = fastpli.model.solver.Solver()
solver.fiber_bundles = [fiber_bundle] 

# additional parameter
# solver.obj_min_radius = 0
# solver.obj_mean_length = 0
# solver.omp_num_threads = 1

# run solver 
for i in range(1000):
    solved = solver.step()

    if i % 10 == 0:
        solver.draw_scene()

    if solved:
        break

fastpli.io.fiber_bundles.save('result.dat', solver.fiber_bundles)
```
![](images/solver.gif)

## Additional Parameters

| parameter                | meaning                                                                  | recommendation                                                                      |
| ------------------------ | ------------------------------------------------------------------------ | ----------------------------------------------------------------------------------- |
| `Solver.obj_min_radius`  | minimal bending radius between two segments                              | ~ 8 * fiber radius                                                                  |
| `Solver.obj_mean_length` | mean segment length of fibers                                            | ~ 4 * fiber radius                                                                  |
| `Solver.omp_num_threads` | Number of maximal threads:                                               | 1, 2, or 8                                                                          |
| `Solver.drag`            | drag value. The speed of each point is multiplied by it after each step. | 0                                                                                   |
| `Solver.col_voi`         | collision volume, in which the collision should be checked               | be careful, not fully ooptimized and tested yet                                     |
| `Solver.step_num`        | number of current steps                                                  | you can set the value, if you wish to continue from a previous partial solved state |
