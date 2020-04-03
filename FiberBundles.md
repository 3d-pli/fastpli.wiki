# Fiber Objects:

The Sandbox modules provides methods, to construct 3d paths of fibers or fiber bundles.

All classes uses ```fiber_bundles``` as objects. These are structured in the following way:

```python
fiber = np.array([[x0, y0, z0, r0], [x1, y1, z1, r1], ...,])
fiber_bundle = [fiber_0, fiber_1, ...]
fiber_bundles = [fiber_bundle_0, fiber_bundle_1, ...]
```

![fiber representation](images/fiber.png)
