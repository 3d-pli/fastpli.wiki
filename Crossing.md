
# Fiber Crossing

## Sandbox - Building fiber bundles

```python
import numpy as np
import fastpli.model.sandbox

fiber_bundle_trj_0 = [[-2000, 0, 0], [2000, 0, 0]]
fiber_bundle_trj_1 = [[0, -2000, 0], [0, 2000, 0]]

population = fastpli.model.sandbox.seeds.triangular_circle(750, 30)
population = fastpli.model.sandbox.seeds.crop_rectangle([-50, -10000],
                                                        [50, 10000], population)

fiber_radii = np.random.uniform(10.0, 30.0, population.shape[0])
fiber_bundle_0 = fastpli.model.sandbox.build.bundle(fiber_bundle_trj_0,
                                                    population, fiber_radii)

population[:, [0, 1]] = population[:, [1, 0]]
fiber_radii = np.random.uniform(10.0, 30.0, population.shape[0])
fiber_bundle_1 = fastpli.model.sandbox.build.bundle(fiber_bundle_trj_1,
                                                    population, fiber_radii)
```

## Solver - Remove colliding parts

```python
import fastpli.model.solver

solver = fastpli.model.solver.Solver()
solver.fiber_bundles = [fiber_bundle_0, fiber_bundle_1]
solver.obj_min_radius = 8 * 20
solver.obj_mean_length = 4 * 20
solver.omp_num_threads = 4

# run solver
solver.draw_scene()
for i in range(10000):
    solved = solver.step()

    # calculate current overlap ratio
    overlap = solver.overlap / solver.num_col_obj if solver.num_col_obj else 0
    if i % 50 == 0:
        print(
            f'step: {i}, {solver.num_obj}/{solver.num_col_obj} {round(overlap * 100)}%'
        )
        solver.draw_scene()

    if i == 20:
        # Apply random variations to position and radii along **fibers**
        fun = lambda p: p + np.random.uniform(-10, 10, p.shape)
        solver.fiber_bundles = fastpli.objects.fiber_bundles.ApplyFunToPosition(
            solver.fiber_bundles, fun)
        fun = lambda r: r * np.random.lognormal(0, 0.1, r.shape)
        solver.fiber_bundles = fastpli.objects.fiber_bundles.ApplyFunToRadii(
            solver.fiber_bundles, fun)

    if solved:
        print(f'solved: {i}, {solver.num_obj}/{solver.num_col_obj}')
        solver.draw_scene()
        break

fastpli.io.fiber_bundles.save('crossing.dat',
                              solver.fiber_bundles,
                              mode='w')
```

![simpli_rofl_fom](images/crossing.gif)

## Simulation - Pipeline

```python
simpli = fastpli.simulation.Simpli()
simpli.omp_num_threads = 2

# define model
simpli.voxel_size = 5  # in µm meter
simpli.set_voi([-2000, -2000, -30], [2000, 2000, 30])  # in µm meter
simpli.fiber_bundles = fastpli.io.fiber_bundles.load(
    os.path.join(FILE_PATH, 'crossing.dat'))

# define layers (e.g. axon, myelin) inside fibers of each fiber_bundle fiber_bundle
simpli.fiber_bundles_properties = [[(1.0, -0.004, 10, 'p')], [(1.0, -0.004, 10, 'p')]]
# (_0, _1, _2, _3)
# _0: layer_scale times radius
# _1: strength of birefringence
# _2: absorption coefficient I = I*exp(-mu*x)
# _3: model: 'p'-parallel, 'r'-radial or 'b'-background

# define pli setup
simpli.filter_rotations = np.deg2rad(np.linspace(0, 180, 18,
                                                endpoint=False))  # in deg
simpli.light_intensity = 26000  # a.u.
simpli.interpolate = True
simpli.wavelength = 525  # in nm
simpli.pixel_size = 20  # in µm meter
simpli.sensor_gain = 3
simpli.optical_sigma = 0.71  # in voxel size
simpli.tilts = np.deg2rad([(0, 0), (5.5, 0), (5.5, 90), (5.5, 180),
                           (5.5, 270)])
simpli.verbose = True

with h5py.File('crossing.h5', 'w') as h5f:
    with open(os.path.abspath(__file__), 'r') as script:
        tissue_data, simulation, anaylsis, fom = simpli.run_pipeline(
                                           h5f=h5f,
                                           script=script.read(),
                                           save=['all'],
                                           crop_tilt=True,
                                           mp_pool=pool)

    # tissue_data = (tissue, optical_axis, tissue_properties)
    # simulation = tilting_stack -> (n_tils, x, y, filter_rotation)
    # anaylsis = (rofl_direction, rofl_incl, rofl_t_rel)
    # fom = Fiber Orientation Map

    imageio.imwrite(
        os.path.join(FILE_PATH, 'crossing.fom.png'),
        np.swapaxes(fom, 0, 1))

pool.close()
```

### Tissue sample from simulation

![simpli_rofl_fom](images/crossing.py.h5.tissue.gif)

### Simulation Signal

![simpli_rofl_fom](images/crossing.py.h5.0.gif)

### PLI modalities

| transmittance                                                      | direction                                                  | retardation                                                    |
| ------------------------------------------------------------------ | ---------------------------------------------------------- | -------------------------------------------------------------- |
| ![simpli_transmittance](images/crossing.py.h5.0.transmittance.png) | ![simpli_direction](images/crossing.py.h5.0.direction.png) | ![simpli_retardation](images/crossing.py.h5.0.retardation.png) |

### Tilting analysis

| rofl direction                                                  | rofl inclination                                                    | rofl trel                                             | rofl fom                                          |
| --------------------------------------------------------------- | ------------------------------------------------------------------- | ----------------------------------------------------- | ------------------------------------------------- |
| ![simpli_rofl_direction](images/crossing.py.h5.r.direction.png) | ![simpli_rofl_inclination](images/crossing.py.h5.r.inclination.png) | ![simpli_rofl_trel](images/crossing.py.h5.r.trel.png) | ![simpli_rofl_fom](images/crossing.py.h5.fom.png) |

## Plot input/output orientations

```python
fig, axs = plt.subplots(1, 2, subplot_kw=dict(projection="polar"))
fbs_phi, fbs_theta = fastpli.analysis.orientation.fiber_bundles(
    solver.fiber_bundles)

_, _, _, pc = fastpli.analysis.orientation.histogram(fbs_phi,
                                            fbs_theta,
                                            axs[0],
                                            fun=lambda x: np.log(x + 1))
plt.colorbar(pc, ax=axs[0])

_, _, _, pc = fastpli.analysis.orientation.histogram(rofl_direction,
                                            np.pi / 2 - rofl_incl,
                                            axs[1],
                                            fun=lambda x: np.log(x + 1))
plt.colorbar(pc, ax=axs[1])

for ax in axs:
    ax.set_rmax(90)
    ax.set_rticks(range(0, 90, 10))
    ax.set_rlabel_position(22.5)
    ax.set_yticklabels([])
    ax.grid(True)
plt.show()
```

### Orientation plots

![orientation_plot](images/orientation_plot.png)
