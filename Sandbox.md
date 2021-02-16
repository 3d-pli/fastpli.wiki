# Sandbox

The `sandbox` sub-packages provides different methods to build fiber bundle.

It is designed into two consecutive parts: - seeding - building

The first build allows to define seed points onto a 2d plane which is the used inside the building process.
The building process allows to either design a fiber trajectory and "fill" it with individual fibers with the help of the seed points, or to build fiber geometries inside cubic or cylindric shapes.

## Tutorial

- [Sandbox](./notebooks/sandbox)
- [Jupyter notebook](https://github.com/3d-pli/fastpli/blob/master/examples/sandbox.ipynb)

## Seed

seed points are used to initialize the populating process of individual fibers inside the fiber bundle.

Seed points are a list of 3d points.
This toolbox provides two methods to build seed points pattern.

The first one is a 2d triangular grid.
It is defined by a `width`, `height` and an inside `spacing` between the seed point.
Additionally one can actiavte the `center` option so that the seed points are centered around a seed point at `(0,0,0)`.

The second method provides a circular shape instead of a rectangular.
However it can also be achievd by using an additional function `crop_circle` which returns only seed points along the first two dimensions with the defined `radius` around the center.

```python
seeds = sandbox.seeds.triangular_grid(width=42,
                                      height=42,
                                      spacing=6,
                                      center=True)
circ_seeds = sandbox.seeds.crop_circle(radius=21, seeds=seeds)
```

![sandbox seed points](./notebooks/sandbox_files/sandbox_7_0.png)

## Build

## Building a fiber bundle

A [fiber bundle](./FiberModel) consist out of multiple individual nerve fibers.
A fiber bundle is a list of fibers, where fibers are represented as `(n,4)-np.array` inside the [`Fiber`](https://3d-pli.github.io/fastpli/_autosummary/fastpli.objects.fibers.Fiber.html#fastpli.objects.fibers.Fiber) class.

This makes designing individually fiber of any shape possible.
However since nerve fibers are often in nerve fiber bundles, this toolbox allows to fill fiber_bundles from a pattern of fibers.

```python
t = np.linspace(0, 4 * np.pi, 50, True)
traj = np.array((10 * np.cos(t), 10 * np.sin(t), 10 * t)).T

fiber_bundle = sandbox.build.bundle(
    traj=traj,
    seeds=circ_seeds,
    radii=np.random.uniform(0.5, 0.8, circ_seeds.shape[0]),
    scale=0.25 + 0.5 * np.linspace(0, 1, traj.shape[0]))
```

![sandbox bundle](./notebooks/sandbox_files/sandbox_9_0.png)

## Additional macroscopic structures

This toolbox also allows to build parallel cubic shapes as well as different kinds of cylindrical shapes to allow a faster building experience.

### Cylindrical shapes

Radial shaped patterns can be quickly build with the following `cylinder` method.
A hollow cylinder is defined by a inner and outer radii `r_in` and `r_out`, along two points `p` and `q`.
Additionally the cylinder can be also only partial along its radius by defining two angles `alpha` and `beta`.
Again as for the `bundle` method, one needs seed points to defining a pattern.
Filling this cylindrical shape can be performed by three different `mode`s:

- '`radial`'
- '`circular`'
- '`parallel`'

```python
# plotting
seeds = sandbox.seeds.triangular_grid(width=200,
                                      height=200,
                                      spacing=5,
                                      center=True)
fiber_bundle = sandbox.build.cylinder(p=(0, 80, 50),
                                        q=(40, 80, 100),
                                        r_in=20,
                                        r_out=40,
                                        seeds=seeds,
                                        radii=1,
                                        alpha=np.deg2rad(20),
                                        beta=np.deg2rad(160),
                                        mode='radial')
```

![sandbox cylinder](./notebooks/sandbox_files/sandbox_12_0.png)

### Cubic shapes

A cube is defined by two 3d points `p` and `q`.
The direction of the fibers inside the cube is defined by spherical angels `phi` and `theta`.
Seed points again describe the pattern of fibers inside the cube.
The seed points (rotated its xy-plane according to `phi` and `theta`) are places at point `q` and `q`.
From the corresponding seed points are the starting and end point for each fiber.

```python
# define cube by opposite corners
p = np.array([0, 80, 50])
q = np.array([40, 180, 100])

# create seed points which will fill the cube
d = np.max(np.abs(p - q)) * np.sqrt(3)
seeds = sandbox.seeds.triangular_grid(width=d,
                                      height=d,
                                      spacing=10,
                                      center=True)

# fill a cube with (theta, phi) directed fibers
fiber_bundle = sandbox.build.cuboid(p=p,
                                    q=q,
                                    phi=np.deg2rad(45),
                                    theta=np.deg2rad(90),
                                    seeds=seeds,
                                    radii=1)
```

![sandbox cube](./notebooks/sandbox_files/sandbox_14_0.png)
