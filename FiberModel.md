# Nerve fiber models

Nerve fibers connect different nerve cells in the brain.
They consist of an axon that is normally surrounded by myelin, a lipid insulating layer.

To model these _tubic_ structures, fastPLI uses a `(n,4)-np.array`.
The first three components correspond to a point in 3d space.
The last component corresponds to the radius at that point.

- `fiber = np.array([[x0, y0, z0, r0], [x1, y1, z1, r1], ...,])`

![fiber representation](images/fiber.png)

A `fiber bundle` consisting of multiple nerve fibers moving side by side is constructed as a `list` of `fibers`:

- `fiber_bundle = [fiber_0, fiber_1, ...]`

The complete model for the [Solve](./Solver) and [Simulation](./Simulation) part consists of a `list` of `fiber bundles`:

- `fiber_bundles = [fiber_bundle_0, fiber_bundle_1, ...]`

In the [simulation](./simulation) part, each fiber bundle can be assigned different types of physical properties.
In addition, the myelin layer can be divided into different layers, each with specific properties, such as lipid and intracellular fluid.

## Operations

three different kinds of operations are available to allow for easy manipulations.
All operations are available for `fiber`, `fiber_bundle` and `fiber_bundles` structures

### scaling

```python
scaled_fiber_bundles = fastpli.objects.fiber_bundles.rescale(fiber_bundles, scale, mode='all')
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
