# Nerve fiber models

<img align=right src="images/fiber.png" alt="fiber" width="300">

Nerve fibers connect different nerve cells in the brain.
They consist of an axon that is normally surrounded by myelin, a lipid insulating layer.

To model these _tubic_ structures, fastPLI uses a `(n,4)-np.array`.
The first three components correspond to a point in 3d space.
The last component corresponds to the radius at that point.
This structure is embedded in its own class `fastpli.objects.Fiber`.

- `fiber = fastpli.objects.Fiber([[x0, y0, z0, r0], [x1, y1, z1, r1], ...,]))`

A `fiber bundle` consisting of multiple nerve fibers moving side by side is constructed as a `list` of `fibers` embedded inside the class `fastpli.objects.FiberBundle`:

- `fiber_bundle = fastpli.objects.FiberBundle([fiber_0, fiber_1, ...])`

The lost structure on top of this is the complete model, i. e. FiberBundles, which is again a list of `FiberBundle`:

- `fiber_bundles = fastpli.objects.FiberBundle([fiber_bundle_0, fiber_bundle_1, ...])`

This structure is used for the [Solver](./Solver) and [Simulation](./Simulation).

## Fiber layers and properties

For the [simulation](./Simulation), each fiber bundle can be assigned different types of physical properties to a layer.

A layer is defined by its `scale` property.
It describes the factor, by which the radii is multiplied.
Therefore the layer changes along the fiber with its radii times the scale factor.

The second paramerter desribes the birefingence strength.

The third parameter describes the absorption coefficient.

The last parameter describes the optical axis model, either '`b`' for background, '`p`' for parallel or '`r`' for radial to the fiber. Background means, there is no birefringence.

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

This is useful for e.g. multiple myelin layers.

| single layer $r_0$                                                              | two layers $r_0$ and $r_1$                                                     | multiple layers $r_0$ to $r_5$                                                      |
| ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------- |
| <img src="images/fiber_layer_0.svg" alt="outer layer" width="150" height="150"> | <img src="images/fiber_layer_1.svg" alt="two layers" width="150" height="150"> | <img src="images/fiber_layer_2.svg" alt="multiple layers" width="150" height="150"> |
| `[[(1.0, ...)]]`                                                                | `[[(0.6, ...),(1.0, ...)]]`                                                    | `[[(0.6, ...),(0.7, ...),(0.8, ...),(0.85, ...),(0.95, ...),(1.0, ...)]]`           |

![](images/fiber_layer_tissue.png)

_Left: mean image along z-axis of tissue. Right: middle section of tissue. 4 layers are visible._

## Class operations

Different kinds of operations are available to allow for easy manipulations.
All operations are available for `fiber`, `fiber_bundle` and `fiber_bundles` structures.

All member functions are listed in the [Module documentation](https://3d-pli.github.io/fastpli/).

### indexing

Each class object allows to be indexed down to the numpy array:

```python
fiber_bundles[0][0][:]
#                   ^fiber array
#                ^fiber
#             ^fiber_bundle
```

### scaling

```python
scaled_fiber_bundles = fastpli.objects.fiber_bundles.scale(fiber_bundles, scale, mode='all')
```

The `scale` value defines the factor by which the fiber_bundles will be scaled.
The mode defines which if the `points`, the `radii` or `all` parameters will be scaled.

### rotation

```python
rotated_fiber_bundles = fastpli.objects.fiber_bundles.rotate(fiber_bundles, rot, offset)
```

The `rot` argument i a `(3,3)np.array` describing the rotation matrix.
Additionally a `offset` can be passed as an `(3)-np.array` defining the point of rotation.

### translation

```python
translated_fiber_bundles = fastpli.objects.fiber_bundles.translate(fiber_bundles, offset)
```

The `(3)-np.array` `offset` parameter describes how much all points should be translated.
