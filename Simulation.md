
# Simpli

## Parameters

[](./Modules.md)
[fastpli.simulation.simpli](./Modules/#fastpli.simulation.simpli)

## Definition of fiber layers

Multiple layers can be defined per `fiber_bundle`.  Each `fiber_layer` gets the following arguments:

1. layer_scale times radius
2. strength of birefringence
3. absorption coefficient $I = I \cdot \exp(-\mu \cdot x)$
4. optical_axis model: 'p'-parallel, 'r'-radial or 'b'-background

This is useful for e.g. multiple myelin layers.

| single layer $r_0$                     | two layers $r_0$ and $r_1$              | multiple layers $r_0$ to $r_5$               |
| -------------------------------------- | --------------------------------------- | -------------------------------------------- |
| ![one layer](images/fiber_layer_0.svg) | ![two layers](images/fiber_layer_1.svg) | ![multiple layers](images/fiber_layer_2.svg) |

## Example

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
# (_0, _1, _2, _3) per layer per fiber_bundle
# _0: layer_scale times radius
# _1: strength of birefringence
# _2: absorption coefficient I = I*exp(-mu*x)
# _3: optical-axis model: 'p'-parallel, 'r'-radial or 'b'-background

# generate discrete tissue
tissue, optical_axis, tissue_properties = simpli.generate_tissue()

# Simulate PLI Measurement
simpli.filter_rotations = np.deg2rad(np.linspace(0, 180, 18 * 1)) # in deg
simpli.light_intensity = 1  # a.u.
simpli.interpolate = True # between optical axis
simpli.wavelength = 525  # in nm
simpli.resolution = 10  # in mu meter
simpli.sensor_gain = 3 # gain value of ccd sensor, determents noise level
simpli.optical_sigma = 0.71  # radial gaussian convolution in voxel size
simpli.tilts = np.deg2rad([(0, 0), (5.5, 0), (5.5, 90), (5.5, 180),
                           (5.5, 270)]) # in deg

tilting_stack = [None] * 5
for t, (theta, phi) in enumerate(simpli.tilts):
   images = simpli.run_simulation(tissue, optical_axis,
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

```sh
hdf5 output structure
```

### simulation of PLI measurement

#### intensity signal

![simpli_intensities](images/simpli.gif)

#### modalities

| transmittance                                            | direction                                        | retardation                                          |
| -------------------------------------------------------- | ------------------------------------------------ | ---------------------------------------------------- |
| ![simpli_transmittance](images/simpli_transmittance.png) | ![simpli_direction](images/simpli_direction.png) | ![simpli_retardation](images/simpli_retardation.png) |

#### tilting analysis

| rofl direction                                             | rofl inclination                                               | rofl trel                                        |
| ---------------------------------------------------------- | -------------------------------------------------------------- | ------------------------------------------------ |
| ![simpli_rofl_direction](images/simpli_rofl_direction.png) | ![simpli_rofl_inclination](images/simpli_rofl_inclination.png) | ![simpli_rofl_trel](images/simpli_rofl_trel.png) |

#### fiber orientation map

![simpli_fom](images/simpli_fom.png)
