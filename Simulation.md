# Simpli

## Overview

- [Tissue Generation](./Simulation/#tissue-generation)
- [Light Simulation](#simulation)
- [Pipeline](./Simulation/#pipeline)

### Tutorial

- [Solver](./notebooks/simulation)
- [Jupyter notebook](https://github.com/3d-pli/fastpli/blob/master/examples/simulation.ipynb)

## Introduction

[Simpli](https://doi.org/10.1016/j.neuroimage.2015.02.020) is an algorithm developed by our institute allowing simulations of PLI measurments.
This toolbox developed the algorithm further to be more efficient, scalable and parallel.

Simpli is split in two consecutive parts. The first part generates a discretised representation of the fiber model inside the to be analysed tissue section. The second parts uses this dataset to calculate the light tissue interaction and therefore the resulting images.

[![Simulation Methods](https://www.fz-juelich.de/SharedDocs/Bilder/INM/INM-1/EN/Faserbahnarchitektur/Fig1.png?__blob=poster)](https://www.fz-juelich.de/inm/inm-1/DE/Forschung/Faserbahnarchitektur/Theorie%20und%20Simulation/Theorie%20&%20Simulation_node.html)
_Copyright: Adapted from Menzel et al., Lecture Notes in Computer Science 10087, 73-85 (2016).\_left: modelling. center: discreticed 3d grid of tissue model. right: electrodynamic simulation (not included in fastpli, see [here](https://www.fz-juelich.de/inm/inm-1/DE/Forschung/Faserbahnarchitektur/Theorie%20und%20Simulation/Theorie%20&%20Simulation_node.html))_

## Tissue generation

To allow a fiber model to be simulated for 3D-PLI, a virtual discretized volume `tissue` and `optical_axis` has to be generated.

The `tissue` is a 3d array, which consist of individual labels, pointing to the corresponding `tissue_properties`. Each `fiber_bundle` will be represented along the background (0) with a index (1, 2, ..., n) \* `max_fiber_layer`. A fiber can consist out of multiple [layers](./Simulation/#definition-of-fiber-layers), which gets their own indices.

The `optical_axis` is a 4d array, representing the 3d optical axis of the birefringence inside each voxel. The optical axis can be generated as a negative parallel (macroscopic model) or positive axial (microscopic) model.

## Simulation

The simulation is run on the discreticed tissue grid.
Each voxel at the bottom of the tissue (for a non tilting view) emmits a light ray.
Each light ray interactes with the tissue with respect to the birefringece model.
The interaction is calculated after the model of linear optics and the Müller-Matrix-Calculus.
Finally the image is save inside an image array.

This image array however has as many entries as the voxel size defines.
To .. to a simulated measurements, the optical resampling process of the CDD-pixel and the noise has to be modeled.

Tilting views can be defined by an tilting angle theta and phi.

This simulated measurements can finally be analysed for the resulting so called direction, inclination and t_rel values.

## Pipeline

Everything above mentioned is built into a pipeline. Only the parameters has to be handlet.
One could also use the different methods seperatly allowing for more control.
See tutorial for further informations.

```python
import numpy as np
import h5py

import fastpli.simulation
import fastpli.io

# Setup Simpli for Tissue Generation
simpli = fastpli.simulation.Simpli()
simpli.omp_num_threads = 2

# define model
simpli.voxel_size = 2.0  # in µm meter
simpli.set_voi([-100, -100, -25], [2350, 550, 25])  # in µm meter
simpli.fiber_bundles = fastpli.io.fiber_bundles.load('fastpli.dat'))
simpli.fiber_bundles.layers = [[(1.0, -0.001, 10, 'p')]]

# define pli setup
simpli.filter_rotations = np.deg2rad([0, 30, 60, 90, 120, 150])  # in deg
simpli.light_intensity = 26000  # a.u.
simpli.interpolate = True
simpli.wavelength = 525  # in nm
simpli.pixel_size = 10  # in µm meter
simpli.tilts = np.deg2rad(
    np.array([(0, 0), (5.5, 0), (5.5, 90), (5.5, 180), (5.5, 270)]))
simpli.noise_model = lambda x: np.random.negative_binomial(
        x / (3 - 1), 1 / 3) # applied after image resampling
simpli.optical_sigma = 0.71  # in voxel size

with h5py.File('fastpli.example.h5', 'w') as h5f:
    _, _, _, fom = simpli.run_pipeline(h5f=h5f,
                                       save=['all'],
                                       crop_tilt=True)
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

This order means, that most image fewer transpose the data, because they expect image data in `y,x` order. Also most image viewer flip the y-axis because on the computer screen the coordinate system begins in the top left corner.

The [hdf5](https://www.h5py.org/) output file contains all simulated generated data as Numpy-Array. This data can be visualized e.g. with [fiji](https://imagej.net/Welcome) and the [hdf5-plugin](https://imagej.net/HDF5_Vibez). The internal data structure looks like:

```sh
h5dump -n fastpli.example.simulation_pipeline.py.h5

HDF5 'fastpli.example.simulation_pipeline.py.h5' {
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
simpli.set_voi([-100, -100, -25], [2350, 550, 25])
    # in mµ meter, from [x_min, y_min, z_min] to [x_max, y_max, z_max]

simpli.fiber_bundles = fastpli.io.fiber_bundles.load('examples/fastpli.dat')

# define layers (e.g. axon, myelin) inside fibers of each fiber_bundle fiber_bundle
simpli.fiber_bundles.layers = [[(1, -0.001, 10, 'p')]]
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
simpli.filter_rotations = np.deg2rad(np.linspace(0, 180, 9)) # in deg
simpli.light_intensity = 1  # a.u.
simpli.interpolate = True # between optical axis
simpli.wavelength = 525  # in nm
simpli.pixel_size = 10  # in µm meter
simpli.noise_model = lambda x: np.random.negative_binomial(
        x / (3 - 1), 1 / 3) # noise model applied after image resampling
simpli.optical_sigma = 0.71  # radial gaussian convolution in voxel size
simpli.tilts = np.deg2rad([(0, 0), (5.5, 0), (5.5, 90), (5.5, 180),
                           (5.5, 270)]) # in deg

# simulate tilt positions
tilting_stack = [None] * 5
for t, (theta, phi) in enumerate(simpli.tilts):
    print(f"step: {t}")
    images = simpli.run_simulation(tissue, optical_axis,
                                    tissue_properties, theta, phi)
    # apply optic to simulation
    _, images = simpli.apply_optic(images)
    tilting_stack[t] = images

# analyse
transmittance, direction, retardation = simpli.apply_epa(tilting_stack[0])
direction, incl, t_rel, _ = simpli.apply_rofl(tilting_stack)
img = fastpli.analysis.images.fom_hsv_black(direction, incl)
```
