# Creation of a fiber bundle

## seed points

`fastpli.model.sandbox.seeds`

`seed_points` are used for construction of [`fiber_bundle`](./FiberBundles). Depending on the resulting object, `seed_points`  are used to be drag along a trajectory. Their individual path are then interpret as individual fibers inside a fiber bundle and returned as such.

```python
import numpy as np
import fastpli.model.sandbox as sandbox

# define seed points for fibers inside a fiber bundle
seeds = sandbox.seeds.triangular_grid(a=42, b=42, spacing=4, center=True)

# crop seed points into a circular shape
circ_seeds = sandbox.seeds.crop_circle(radius=21, seeds=seeds)
```

![seed_point explanation](images/sandbox_0.png)

## configuration of fiber bundels

`fastpli.model.sandbox.build`

### bundle

```python
# Fiber Structure:
# fiber = [[x, y, z, r], [...]]
# fiber_bundle = [fiber, ...]
# fiber_bundles = [fiber_bundle, ...]


# define a fiber bundle trajectory
t = np.linspace(0, 2 * np.pi, 50, True)
traj = np.array((20 * t, np.cos(t), np.zeros(t.size))).T

# fill fiber bundle from seed points with variable radii and scaling
fiber_bundle = sandbox.build.bundle(traj=traj,
                                    seeds=circ_seeds,
                                    radii=np.random.uniform(
                                        0.5, 0.8, circ_seeds.shape[0]),
                                    scale=2 + 0.5 * np.sin(t))
```

![build.bundle](images/sandbox_1.png)

### cylindric shapes

```python
import numpy as np
import fastpli.model.sandbox as sandbox

seeds = sandbox.seeds.triangular_grid(a=200, b=200, spacing=5, center=True)
fiber_bundle = sandbox.build.cylinder(
    p=(0, 80, 50),
    q=(40, 80, 100),
    r_in=20,
    r_out=40,
    seeds=seeds,
    radii=1,
    alpha=np.deg2rad(20),
    beta=np.deg2rad(160),
    mode='radial'  # 'circular', 'parallel'
)
```

| radial                                           | circular                                           | parallel                                           |
| ------------------------------------------------ | -------------------------------------------------- | -------------------------------------------------- |
| ![build.cylinder.radial](images/sandbox_2_1.png) | ![build.cylinder.circular](images/sandbox_2_2.png) | ![build.cylinder.parallel](images/sandbox_2_3.png) |

### cubic shapes

```python
import numpy as np
import fastpli.model.sandbox as sandbox

# define a cube by two 3d points p and q
p = np.array([0, 80, 50])
q = np.array([40, 180, 100])

# create seed points which will fill the cube
d = np.max(np.abs(p - q)) * np.sqrt(3)
seeds = sandbox.seeds.triangular_grid(a=d, b=d, spacing=5, center=True)

# fill a cube with (theta, phi) directed fibers
fiber_bundle = sandbox.build.cuboid(p=p,
                                    q=q,
                                    phi=np.deg2rad(45),
                                    theta=np.deg2rad(90),
                                    seeds=seeds,
                                    radii=1)
```

![build.cuboid](images/sandbox_3.png)
