
# Simpli

<!-- sed 's/<img src="/![](/g; s/" *alt[^/]*>/)/g' Simulation.md > Simulation.md_ -->

## Definition of fiber layers  <a name="fiberlayer"></a>

Multiple layers can be defined per [`fiber_bundle`](./FiberBundles).  Each [`fiber_bundle`](./FiberBundles) gets the following arguments:

```python
simpli.fiber_bundles_properties = [[(0.6, -0.004, 10, 'p'),(1.0, -0.004, 10, 'p')]] # one fiber bundles with two layers

simpli.fiber_bundles_properties = [[(1.0, -0.004, 10, 'p')], [(1.0, -0.004, 10, 'p')]] # two fiber bundles with a single layer

(_0, _1, _2, _3)
_0: layer_scale times radius
_1: strength of birefringence
_2: absorption coefficient I = I*exp(-mu*x)
_3: model: 'p'-parallel, 'r'-radial or 'b'-background
```

This is useful for e.g. multiple myelin layers.

| single layer $r_0$                                                              | two layers $r_0$ and $r_1$                                                     | multiple layers $r_0$ to $r_5$                                                      |
| ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------- |
| <img src="images/fiber_layer_0.svg" alt="outer layer" width="150" height="150"> | <img src="images/fiber_layer_1.svg" alt="two layers" width="150" height="150"> | <img src="images/fiber_layer_2.svg" alt="multiple layers" width="150" height="150"> |
| [[(1.0, _1, _2, _3)]]                                                           | [[(0.6, ...),(1.0, ...)]]                                                      | [[(0.6, ...),(0.7, ...),(0.8, ...),(0.85, ...),(0.95, ...),(1.0, ...)]]             |

## 3D-PLI setup

The [PLI setup](https://dx.doi.org/10.3389%2Ffninf.2011.00034) consist of a single wavelength LED panel, a polarizer and quarter wave plate, a tiltable specimen stage, a analysator and a ccd sensor. The two polarizer and quater wave plate rotate (`filter_rotations`) together.

<img src="images/setup.svg" alt="pli setup" height="250">

## Tissue generation

To allow a fiber model to be simulated for 3D-PLI, a virtual discretized volume `tissue` and `optical_axis` has to be generated.

The `tissue` is a 3d array, which consist of individual labels, pointing to the corresponding `tissue_properties`. Each `fiber_bundle` will be represented along the background (0) with a index (1, 2, ..., n) * `max_fiber_layer`. A fiber can consist out of multiple [layers](#fiberlayer), which gets their own indices.

The `optical_axis` is a 4d array, representing the 3d optical axis of the birefringence inside each voxel. The optical axis can be generated as a negative parallel (macroscopic model) or positive axial (microscopic) model.

![tissue discretization](images/discretization.svg)

## Tilting view

The specimen stage can be tilted. The tilting view can be defined with the tilting angle (theta, phi). They are the angles from the z-ais to the normal vector in the tilting specimen.

| normal                                                                         | tilted                                                                        | top view                                                                                         |
| ------------------------------------------------------------------------------ | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| <img src="images/tilt_0.svg"  alt="normal side view" width="250" height="250"> | <img src="images/tilt_1.svg" alt="tilted side view" width="250" height="250"> | <img src="images/tilt_2.svg" alt="top view" width="250" height="250">                            |
|                                                                                |                                                                               | dashed line represents the normal view, blue, green, red the bottom, middle and top tissue plane |

## Simpli - pipeline

```python
import numpy as np
import h5py
import os

import imageio

import fastpli.simulation
import fastpli.io

# Setup Simpli for Tissue Generation
simpli = fastpli.simulation.Simpli()
simpli.omp_num_threads = 2

# define model
simpli.voxel_size = 2.0  # in µm meter
simpli.set_voi([-100, -100, -25], [2350, 550, 25])  # in µm meter
simpli.fiber_bundles = fastpli.io.fiber_bundles.load(
    os.path.join(FILE_PATH, 'fastpli.dat'))

# define layers (e.g. axon, myelin) inside fibers of each fiber_bundle fiber_bundle
simpli.fiber_bundles_properties = [[(1.0, -0.001, 10, 'p')]]
# (_0, _1, _2, _3)
# _0: layer_scale times radius
# _1: strength of birefringence
# _2: absorption coefficient I = I*exp(-mu*x)
# _3: model: 'p'-parallel, 'r'-radial or 'b'-background

# define pli setup
simpli.filter_rotations = np.deg2rad([0, 30, 60, 90, 120, 150])  # in deg
simpli.light_intensity = 26000  # a.u.
simpli.interpolate = True
simpli.wavelength = 525  # in nm
simpli.pixel_size = 10  # in µm meter
simpli.tilts = np.deg2rad(
    np.array([(0, 0), (5.5, 0), (5.5, 90), (5.5, 180), (5.5, 270)]))  # in deg
simpli.sensor_gain = 3
simpli.optical_sigma = 0.71  # in voxel size
simpli.verbose = True

file_name = 'fastpli.example.' + FILE_BASE + '.h5'
print(f"creating file: {file_name}")

with h5py.File('data.h5', 'w') as h5f:
    _, _, _, fom = simpli.run_pipeline(h5f=h5f,
                                       save=["all"],
                                       crop_tilt=True)

imageio.imwrite('fom.png', np.swapaxes(fom, 0, 1))

```

## Parameter

Please read the published literature to the PLI [setup](https://dx.doi.org/10.3389%2Ffninf.2011.00034), [simulation](https://doi.org/10.1016/j.neuroimage.2015.02.020) and [tilting analysis](https://doi.org/10.3389/fnana.2018.00075) first.

| parameter        | explanation                                                                                                                    |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| voxel_size       | size of discrete voxel inside tissue [µm]                                                                                      |
| voi              | volume of interest. Cube-sized volume aligned on the Cartesian axis to be considered for simulation (p_min, p_max) [µm]        |
| filter_rotations | rotation angle positions of polarization filter [rad]                                                                          |
| light_intensity  | initial intensity value of light [a.u.]                                                                                        |
| interpolate      | trilinear interpolation of discrete tissue [bool]                                                                              |
| wavelength       | wavelength of light [nm]                                                                                                       |
| pixel_size       | resulting ccd-camera pixel size [µm]                                                                                           |
| tilts            | [(theta, phi)], list of tilting angles values to be simulated [rad]                                                            |
| sensor_gain      | sensor gain value [a.u.], determine noise value: image[mask] = np.random.negative_binomial(image[mask] / (gain - 1), 1 / gain) |
| optical_sigma    | value of applied optical convolution [ccd pixels length]                                                                       |
| verbose          | verbose output                                                                                                                 |

## Output

### Simulation of 3D-PLI measurement

#### Intensity signal

![simpli_intensities](images/simpli.gif)

#### Modalities

| transmittance                                            | direction                                        | retardation                                          |
| -------------------------------------------------------- | ------------------------------------------------ | ---------------------------------------------------- |
| ![simpli_transmittance](images/simpli_transmittance.png) | ![simpli_direction](images/simpli_direction.png) | ![simpli_retardation](images/simpli_retardation.png) |

#### Tilting analysis

| rofl direction                                             | rofl inclination                                               | rofl trel                                        |
| ---------------------------------------------------------- | -------------------------------------------------------------- | ------------------------------------------------ |
| ![simpli_rofl_direction](images/simpli_rofl_direction.png) | ![simpli_rofl_inclination](images/simpli_rofl_inclination.png) | ![simpli_rofl_trel](images/simpli_rofl_trel.png) |

#### Fiber orientation map

![simpli_fom](images/simpli_fom.png)

### Data structure

All data are arrange in `x,y,z` order. This means for the discreticiesed `tissue` `x,y,z`, for it's `optical_axis` `x,y,z,t` with `t` from 0 to 2 for `x,y,z` component of the vector and for the simulation image stack `x,y,rho` with `rho` for the filter rotations.

This order means, that most image fewer transpose the data, because they  expect image data in `y,x` order. Also most image viewer flip the y-axis because on the computer screen the coordinate system begins in the top left corner.

The integrated hdf5 output have the following data structure:

```sh
h5dump -n fastpli.example.simulation_pipeline.py.h5

HDF5 "fastpli.example.simulation_pipeline.py.h5" {
FILE_CONTENTS {
 group      /
 group      /analysis
group      /analysis/epa                       # contains std modalities
 group      /analysis/epa/0
 dataset    /analysis/epa/0/direction
 dataset    /analysis/epa/0/retardation
 dataset    /analysis/epa/0/transmittance
 group      /analysis/epa/1
 dataset    /analysis/epa/1/direction
 dataset    /analysis/epa/1/retardation
 dataset    /analysis/epa/1/transmittance
 group      /analysis/epa/2
 dataset    /analysis/epa/2/direction
 dataset    /analysis/epa/2/retardation
 dataset    /analysis/epa/2/transmittance
 group      /analysis/epa/3
 dataset    /analysis/epa/3/direction
 dataset    /analysis/epa/3/retardation
 dataset    /analysis/epa/3/transmittance
 group      /analysis/epa/4
 dataset    /analysis/epa/4/direction
 dataset    /analysis/epa/4/retardation
 dataset    /analysis/epa/4/transmittance
 group      /analysis/rofl                      # tilting analysis
 dataset    /analysis/rofl/direction
 dataset    /analysis/rofl/direction_conf
 dataset    /analysis/rofl/func
 dataset    /analysis/rofl/inclination
 dataset    /analysis/rofl/inclination_conf
 dataset    /analysis/rofl/n_iter
 dataset    /analysis/rofl/t_rel
 dataset    /analysis/rofl/t_rel_conf
 group      /simulation
 group      /simulation/data                    # contains raw data
 dataset    /simulation/data/0
 dataset    /simulation/data/1
 dataset    /simulation/data/2
 dataset    /simulation/data/3
 dataset    /simulation/data/4
 group      /simulation/optic                   # contains sensor images
 dataset    /simulation/optic/0
 dataset    /simulation/optic/1
 dataset    /simulation/optic/2
 dataset    /simulation/optic/3
 dataset    /simulation/optic/4
 dataset    /simulation/optic/mask
 group      /tissue                             # discrete tissue volume
 dataset    /tissue/optical_axis
 dataset    /tissue/properties
 dataset    /tissue/tissue
 }
}
```

## Simpli - step by step

### Init

```python
import fastpli.simulation
import fastpli.io
import numpy as np

# Setup Simpli for Tissue Generation
simpli = fastpli.simulation.Simpli()
```

### Tissue generation

```python
simpli.omp_num_threads = 2 # number of cpu threads
simpli.voxel_size = 1  # in µm meter, of volume voxels
simpli.set_voi([-100, -100, -25], [2350, 550, 25])  # in mµ meter, from [x_min, y_min, z_min] to [x_max, y_max, z_max]

simpli.fiber_bundles = fastpli.io.fiber_bundles.load('examples/fastpli.dat')

# define layers (e.g. axon, myelin) inside fibers of each fiber_bundle fiber_bundle
simpli.fiber_bundles_properties = [[(1, -0.001, 10, 'p')]]
# (_0, _1, _2, _3) per layer per fiber_bundle
# _0: layer_scale times radius
# _1: strength of birefringence
# _2: absorption coefficient I = I*exp(-mu*x)
# _3: optical-axis model: 'p'-parallel, 'r'-radial or 'b'-background

# generate discrete tissue
tissue, optical_axis, tissue_properties = simpli.generate_tissue()
```

### Simulation

```python
simpli.filter_rotations = np.deg2rad(np.linspace(0, 180, 18 * 1)) # in deg
simpli.light_intensity = 1  # a.u.
simpli.interpolate = True # between optical axis
simpli.wavelength = 525  # in nm
simpli.pixel_size = 10  # in µm meter
simpli.sensor_gain = 3 # gain value of ccd sensor, determents noise level
simpli.optical_sigma = 0.71  # radial gaussian convolution in voxel size
simpli.tilts = np.deg2rad([(0, 0), (5.5, 0), (5.5, 90), (5.5, 180),
                           (5.5, 270)]) # in deg

# simulate tilt positions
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

## Additional parameters

[](./Modules)
[fastpli.simulation.simpli](./Modules/#fastpli.simulation.simpli)
