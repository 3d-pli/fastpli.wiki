## Introduction

[3D Polarized Light Imaging (3D-PLI)](https://dx.doi.org/10.3389%2Ffninf.2011.00034) is a microscopic technique that allows analysis of the 3d orientation of nerve fibers in a thin (~60µm) brain section.

The myelin surrounding the axons of nerve fibers has a property called birefringence.
This property changes the polarization state of light passing through it.
3D-PLI looks at this change and with different tilt levels and can then analyze fiber orientation at a resolution of 1.3µm x 1.3µm x 60µm.

[![3D-PLI](https://www.fz-juelich.de/SharedDocs/Bilder/INM/INM-1/EN/Faserbahnarchitektur/PolarimeterFOV.gif?__blob=normal)](https://www.fz-juelich.de/inm/inm-1/EN/Forschung/Fibre%20Architecture/Microscopy/Microscopy_node.html)

_Copyright: INM-1, Forschungszentrum Jülich GmbH. Left: Schematic PLI-setup with rotating filters. Middle: Varying signal during PLI measurement. Right: Color-coded map of determined fiber orientations._

## Optical setup

![3D-PLI-setup](./images/setup.svg)

## Tilting

Tilting allows the signal to be measured at a slightly different angle of view.
This allows an improved inclination analysis called [Robust Orientation Fitting via Least Squares (ROFL)](https://doi.org/10.3389/fnana.2018.00075) of the fibers inside the section.

Due to the movement of the specimen, the view is distorted and must be corrected.

| side view                                                  | perspective view                                                  |
| ---------------------------------------------------------- | ----------------------------------------------------------------- |
| <img src="images/tilt__0.svg" alt="side view" width="400"> | <img src="images/tilt__1.svg" alt="perspective view" width="400"> |

## Further literature

- [3D Polarized Light Imaging](https://dx.doi.org/10.3389%2Ffninf.2011.00034)
- [tilting analysis](https://doi.org/10.3389/fnana.2018.00075)
- [dense fiber modeling](https://arxiv.org/abs/1901.10284) and [MEDUSA](https://doi.org/10.1016/j.neuroimage.2019.02.055)
- [simulation algorithm](https://doi.org/10.1016/j.neuroimage.2015.02.020)
