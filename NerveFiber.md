# Nerve fiber models

Nerve fibers connect different nerve cells in the brain.
They consist of an axon, which is typically surrounded by myelin, a lipid insulating layer.

<img src="images/NerveFiberStructure.png" alt="NerveFiberStructure" width="800">

_a) Nerve cell with myelinated axon, b) cross section of axon with myelin layers, c) lipid structure of myelin_

<img align=right src="images/fiber.png" alt="fiber" width="300">

To model these _tube structures_, fastPLI uses a `(n,4)-np.array`.
The first three components correspond to a point in 3d space.
The last component corresponds to the radius at that point.
This structure is embedded in its own class `fastpli.objects.Fiber`.

- `fiber = fastpli.objects.Fiber([[x0, y0, z0, r0], [x1, y1, z1, r1], ...,]))`

A fiber bundle consisting of multiple nerve fibers moving side by side is constructed as a `list` of `Fiber` embedded in the class `fastpli.objects.FiberBundle`:

- `fiber_bundle = fastpli.objects.FiberBundle([fiber_0, fiber_1, ...])`

The last structure on top of it is the complete model, i.e. fiber bundles, which in itself is a list of `FiberBundle`:

- `fiber_bundles = fastpli.objects.FiberBundle([fiber_bundle_0, fiber_bundle_1, ...])`

This structure is used for the [Solver](./Solver) and [Simulation](./Simulation).

## Fiber layers and properties

For the [Simulation](./Simulation), each fiber bundle can be assigned different types of physical properties for a layer.

A layer is defined by its property 'scale'.
It describes the factor by which the radii are multiplied.
Thus, the layer changes along the fiber with its radii times the scaling factor.

The second parameter describes the birefringence strength.

The third parameter describes the absorption coefficient.

The last parameter describes the optical axis model, either 'b' for background, 'p' for parallel or 'r' for radial to the fiber. Background means there is no birefringence.

```python
fiber_bundles.layers =
    [[(1.0, -0.004, 10, 'p')]]
    # one fiber bundles with two layers

fiber_bundles.layers =
    [[(0.6, -0.004, 10, 'b'),(1.0, -0.004, 10, 'p')]]
    # one fiber bundles with two layers

fiber_bundles.layers =
    [[(0.6, -0.004, 10, 'b'),(1.0, -0.004, 10, 'p')], [(1.0, -0.004, 10, 'p')]]
    # two fiber bundles, the first contains two layers, the second only one

# (_0, _1, _2, _3)
# _0: layer_scale times radius
# _1: birefringence strength
# _2: absorption coefficient I = I*exp(-mu*x)
# _3: model: 'p'-parallel, 'r'-radial or 'b'-background
```

This is useful, for example, in the case of modelling multiple myelin layers.

| single layer $r_0$                                                              | two layers $r_0$ and $r_1$                                                     | multiple layers $r_0$ to $r_5$                                                      |
| ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------- |
| <img src="images/fiber_layer_0.svg" alt="outer layer" width="150" height="150"> | <img src="images/fiber_layer_1.svg" alt="two layers" width="150" height="150"> | <img src="images/fiber_layer_2.svg" alt="multiple layers" width="150" height="150"> |
| `[[(1.0, ...)]]`                                                                | `[[(0.6, ...),(1.0, ...)]]`                                                    | `[[(0.6, ...),(0.7, ...),(0.8, ...),(0.85, ...),(0.95, ...),(1.0, ...)]]`           |

![](images/fiber_layer_tissue.png)

_Left: mean image along the z-axis of the tissue. Right: middle section of the tissue. 4 layers are visible._

## Methods

Different types of operations are available to allow easy modifications.
All operations are available for the `Fiber`, `FiberBundle` and `FiberBundles` classes.

`[]`: indexing, `.scale()`, `.rotate()` and `.translate()` are documented in the [API](https://3d-pli.github.io/fastpli/_autosummary/fastpli.objects.fibers.html#module-fastpli.objects.fibers).

## Dataformat

`fastpli.io.fiber_bundle` provides a `save` and a `load` routine.
Both routines allow loading/reading `.h5` files ([HDF5](https://www.hdfgroup.org/)) or `.dat` files (text files).

### `.h5`

[HDF5](https://www.hdfgroup.org/) is a container file format that allows to arrange different types of data as inside an order path structure.
The Python library [`h5py`](https://www.h5py.org/) is used for this purpose.
The structure of a `FiberBundles` inside the hdf5 container is as following:

```python
h5f[f'/{fiber_bundle_id}/{fiber_id}'] = (nx4)-np.ndarray
```

The `fiber_bundle_id` corresponds to the list items within the `FiberBundles` class.
The `fiber_id` corresponds to the `fiber` item inside the `FiberBundle` class.

### `.dat`

The file `.dat` is essentially a text file containing the positions and radii as ascii characters with spaces in between.
Each line corresponds to another point and radius.
One empty line indicates the beginning of a new fiber
Two empty lines indicate the beginning of a fiber bundle.
Empty fiber bundles are not supported, therefore the information is missing when saving and reloading.

```shell
x0 y0 z0 r0
x1 y1 z1 r1
...
xi-1 yi-1 zi-1 ri-1
                    <--- single blank line indicates next fiber
x0 y0 z0 r0
x1 y1 z1 r1
...
xj-1 yj-1 zj-1 rj-1

                    <--- two blank lines indicate the next fiber bundle
x0 y0 z0 r0
x1 y1 z1 r1
...
xk-1 yk-1 zk-1 rk-1
```
