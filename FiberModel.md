# Nerve fiber models

Nerve fibers connect different nerve cells in the brain.
They consist of an axon that is normally surrounded by myelin, a lipid insulating layer.

To model these _tubic_ structures, fastPLI uses a `(n,4)-np.array`.
The first three components correspond to a point in 3d space.
The last component corresponds to the radius at that point.
This structure is embedded in its own class `fastpli.objects.Fiber`.

- `fiber = fastpli.objects.Fiber([[x0, y0, z0, r0], [x1, y1, z1, r1], ...,]))`

![fiber representation](images/fiber.png)

A `fiber bundle` consisting of multiple nerve fibers moving side by side is constructed as a `list` of `fibers` embedded inside the class `fastpli.objects.FiberBundle`:

- `fiber_bundle = fastpli.objects.FiberBundle([fiber_0, fiber_1, ...])`

The lost structure on top of this is the complete model, i. e. FiberBundles, which is again a list of `FiberBundle`:

- `fiber_bundles = fastpli.objects.FiberBundle([fiber_bundle_0, fiber_bundle_1, ...])`

This structure is used for the [Solver](./Solver) and [Simulation](./Simulation).

For the [simulation](./Simulation), each fiber bundle can be assigned different types of physical properties.

## Operations

Different kinds of operations are available to allow for easy manipulations.
All operations are available for `fiber`, `fiber_bundle` and `fiber_bundles` structures.

All member functions are listed in the [Module documentation](https://3d-pli.github.io/fastpli/).

### indexing

Each class object allows to be indexed down to the numpy array:

```python
type(fiber_bundles[0][0][:])
#                        ^fiber array
#                     ^fiber
#                  ^fiber_bundle
>>> "numpy.ndarray"
```

### scaling

```python
scaled_fiber_bundles = fastpli.objects.fiber_bundles.scale(fiber_bundles, scale, mode='all')
```

The `scale` value defines the factor by which the fiber_bundles will be scaled.
The mode defines which if the `points`, the `radii` or `all` parameters will be scaled.

### rotation

```python
rotated_fiber_bundles = fastpli.objects.fiber_bundles.rotate(fiber_bundles, rot, offset=None)
```

The `rot` argument i a `(3,3)np.array` describing the rotation matrix.
Additionally a `offset` can be passed as an `(3)-np.array` defining the point of rotation.

### translation

```python
translated_fiber_bundles = fastpli.objects.fiber_bundles.translate(fiber_bundles, offset)
```

The `(3)-np.array` `offset` parameter describes how much all points should be translated.
