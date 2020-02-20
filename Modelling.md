
# Solver:

solving collision of fibers inside a fiber bundle:
```python
import fastpli.solver
import fastpli.io

# setup solver
solver = fastpli.model.solver.Solver()
solver.fiber_bundles = [fiber_bundle]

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
