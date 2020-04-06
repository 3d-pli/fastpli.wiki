# Fiber objects

`Fiber`s are objects consists out of a collection of `spheres` `(x,y,z,r)`. The Geometrical shape of a fiber is interpreted as a closes hull around this chain of spheres. Therefor the `radii` of the `fiber` can change along the `fiber`.

A `fiber_bundle` is interpreted as a list of `fiber`.
Similar `fiber_bundles` are interpreted as a list of `fiber_bundle`

```python
sphere = [x, y, z, r]
fiber = np.array([[x0, y0, z0, r0], [x1, y1, z1, r1], ...,])
fiber_bundle = [fiber_0, fiber_1, ...]
fiber_bundles = [fiber_bundle_0, fiber_bundle_1, ...]
```

![fiber representation](images/fiber.png)
