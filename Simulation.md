# Simpli

## Overview

- [Tissue Generation](./Simulation/#tissue-generation)
- [Light Simulation](#simulation)
- [Pipeline](./Simulation/#pipeline)

### Tutorial

- [Solver](./notebooks/notebook-simulation)
- [Jupyter notebook](https://github.com/3d-pli/fastpli/blob/master/examples/simulation.ipynb)

## Introduction

[Simpli](https://doi.org/10.1016/j.neuroimage.2015.02.020) is an algorithm developed by our institute that allows simulations of 3D PLI measurements.
This toolbox further developed the algorithm to be more efficient, scalable, and parallel.

Simpli is divided into two successive parts.
The first part generates a discretized representation of the fiber model within the tissue section to be analyzed.
The second part uses this dataset to compute the light-tissue interaction and thus the resulting images.

![Simulation Methods](./images/3D_PLI_simPLI.png)

_Left: 3D PLI setup, center: Nerve fiber model, Right: discretized tissue representation. The green arrow indicates a light vector interacting with the red birefringent optical axis from the myelin. The interaction is calculated by multiplying the light vector by the Mueller matrices M_i describing the tissue at the voxel position._

## Tissue generation

In order for a fiber model to be simulated for 3D PLI, a virtual discretized volume `tissue` and `optical_axis` must be created.

The `tissue` is a 3d array consisting of individual labels pointing to the corresponding `tissue_properties`. Each `fiber_bundle` is represented along the background (0) with an index (1, 2, ..., n) \* `max_fiber_layer`. A fiber may consist of multiple [layers](./simulation/#definition-of-fiber-layers), each of which is given its own indices.

The `optical_axis` is a 4d array representing the 3d optical axis of birefringence within each voxel. The optical axis can be generated as a negative parallel (macroscopic model) `'p'` or positive axial (microscopic) `'r'` model.

## Simulation

The simulation is run on the discretized tissue grid.
Each voxel at the bottom of the tissue (for a non-tilting view) emits a light beam.
Each light beam interacts with the tissue with respect to the birefringence model.
The interaction is calculated according to the linear optics model and the Mueller matrix calculus.
Finally, the image is stored in an image array.

However, this image array has as many entries as the voxel size dictates.
To obtain a simulated measurement, the optical resampling process of the CDD pixel and the noise must be modeled.

Additional tilted views can be defined by a tilt angle theta and phi.

## Analysis

These simulated measurements can finally be evaluated with two different methods.
The first method `.apply_epa` calculates the three modalities `transmittance`, `direction` and `delay`.

The second method `.apply_rofl` evaluates the tilted views using the [ROFL algorithm](https://doi.org/10.3389/fnana.2018.00075).
The results are the values `direction`, `tilt` and `t_rel` (effective birefringent thickness).

With these results the fiber orientation map (FOM) can be calculated.
These can for example be visualized in the hsv-black space (see example below or [tutorial](./notebooks/notebook-simulation.md).

## Pipeline

All of the above is built into a pipeline.
This automatically takes care of the whole process and returns all the desired analysis and intermediate results.
You can also use the different methods separately for more control.
See [tutorial](./notebooks/notebook-simulation.md) for more information.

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

### Note

> It is recommended to read the following literatur:
>
> - 3D-PLI <https://dx.doi.org/10.3389%2Ffninf.2011.00034>
> - simulation <https://doi.org/10.1016/j.neuroimage.2015.02.020>
> - tilting analysis <https://doi.org/10.3389/fnana.2018.00075>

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

All data are arranged in the order `x,y,z`. This means for the discretized `tissue` `x,y,z`, for its `optical_axis` `x,y,z,t` with `t` from 0 to 2 for the `x,y,z` component of the vector and for the simulation image stack `x,y,rho` with `rho` for the filter rotations.

### Note

> This order means that most image viewers need the data transposed because they expect the image data in the order `y,x`.
> Also, most image viewers flip the y-axis because on the computer screen the coordinate system starts in the upper left corner.

The output file [hdf5](https://www.h5py.org/) contains all simulated generated data as a numpy array. This data can be visualized with e.g. [fiji](https://imagej.net/Welcome) and the [hdf5-plugin](https://imagej.net/HDF5_Vibez). The internal data structure looks like this:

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
