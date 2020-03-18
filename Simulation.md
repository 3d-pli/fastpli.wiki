
# Simpli

## Parameters:

[](./Modules.md)
[fastpli.simulation.simpli](./Modules/#fastpli.simulation.simpli)

## Example

#### 
```python
import fastpli.simulation
import fastpli.io
import numpy as np

# Setup Simpli for Tissue Generation
simpli = fastpli.simulation.Simpli()
simpli.omp_num_threads = 2
simpli.voxel_size = 1  # in mu meter
simpli.set_voi([-100, -100, -25], [2350, 550, 25])  # in mu meter

simpli.fiber_bundles = fastpli.io.fiber_bundles.load('fastpli.dat')

# define layers (e.g. axon, myelin) inside fibers of each fiber_bundle fiber_bundle 
simpli.fiber_bundles_properties = [[(1, -0.001, 10, 'p')]]
# (_0, _1, _2, _3)
# _0: layer_scale times radius
# _1: strength of birefringence
# _2: absorption coefficient I = I*exp(-mu*x)
# _3: model: 'p'-parallel, 'r'-radial or 'b'-background

# generate discretized tissue
label_field, vec_field, tissue_properties = simpli.generate_tissue()

# Simulate PLI Measurement
simpli.filter_rotations = np.deg2rad(np.linspace(0, 180, 18 * 1)) # in deg
simpli.light_intensity = 1  # a.u.
simpli.interpolate = True
simpli.wavelength = 525  # in nm
simpli.resolution = 10  # in mu meter
simpli.sensor_gain = 3
simpli.optical_sigma = 0.71  # in voxel size
simpli.tilts = np.deg2rad([(0, 0), (5.5, 0), (5.5, 90), (5.5, 180),
                           (5.5, 270)])

tilting_stack = [None] * 5
for t, (theta, phi) in enumerate(simpli.tilts):
   images = simpli.run_simulation(label_field, vec_field,
                                 tissue_properties, theta, phi)

   # apply optic to simulation
   images = simpli.apply_optic(images)
   tilting_stack[t] = images

   # calculate modalities
   transmittance, direction, retardation = simpli.apply_epa(images)

# analyse tilting measurements
direction, incl, t_rel, _ = simpli.apply_rofl(tilting_stack)

# generate FOM
img = fastpli.analysis.images.fom_hsv_black(rofl_direction, rofl_incl)
```

#### simulation of PLI measurement
![](images/simpli.gif)

| transmittance                        | direction                        | retardation                        |
| ------------------------------------ | -------------------------------- | ---------------------------------- |
| ![](images/simpli_transmittance.png) | ![](images/simpli_direction.png) | ![](images/simpli_retardation.png) |

| rofl direction                        | rofl inclination                        | rofl trel                        |
| ------------------------------------- | --------------------------------------- | -------------------------------- |
| ![](images/simpli_rofl_direction.png) | ![](images/simpli_rofl_inclination.png) | ![](images/simpli_rofl_trel.png) |

#### resulting fiber orientation map
![](images/simpli_fom.png)

# Pipeline
