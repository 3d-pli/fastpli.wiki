<!--
________             ___________________________
___  __/_____ _________  /___  __ \__  /____  _/
__  /_ _  __ `/_  ___/  __/_  /_/ /_  /  __  /
_  __/ / /_/ /_(__  )/ /_ _  ____/_  /____/ /
/_/    \__,_/ /____/ \__/ /_/     /_____/___/
-->

# Fiber Architecture Simulation Toolbox for PLI

![fastpli-logo](images/logo.svg)

The [Fiber Architecture Simulation Toolbox for PLI (fastpli)](https://github.com/3d-pli/fastpli) is a toolbox for [polarized light imaging (PLI)](https://www.fz-juelich.de/inm/inm-1/EN/Forschung/Fibre%20Architecture/Fibre%20Architecture_node.html) with three main purposes:

<img align="right" src="images/fiber.png" alt="fiber" width="125">

- [`Sandbox` - designing of nerve fiber models](./NerveFiber):
  The first module allows the user to create different types of nerve fiber bundles and additionally fill them with individual nerve fibers.

  - [Details](./NerveFiber)
  - [Tutorial](./notebooks/notebook-sandbox)

<img align="right" src="images/solver_1_cropped.gif" alt="fiber" width="125">

- [`Solver` - generating collision free models](./Solver):
  The second module takes as input a configuration of nerve fibers and checks them for spatial collisions.
  Since nerve fibers cannot overlap in reality, one must ensure that the models follow the same rules.
  The solver module implements a simple algorithm that checks for collisions and, if it finds any, pushes the colliding segments of the fibers slightly apart.
  This is repeated until all collisions are solved.

  - [Details](./Solver)
  - [Tutorial](./notebooks/notebook-solver)

<img align="right" src="images/optic_chiasm_10_0.png" alt="fiber" width="125">

- [`Simulation` - simulation of 3D-Polarized Light Imaging](./Simulation):
  The simulation module enables the simulation of [3D Polarized Light Imaging (3D-PLI)](https://www.fz-juelich.de/inm/inm-1/EN/Forschung/Fibre%20Architecture/Fibre%20Architecture_node.html).
  This is a microscopic technique that allows the polarization change of light moving through a brain section to be measured.
  Due to the birefringence property of the myelin surrounding the nerve fibers, the polarization state changes.
  This change enables the calculation of the 3d orientation of the nerve fibers in the brain slice.

  - [Details](./Simulation)
  - [Tutorial](./notebooks/notebook-simulation)

## Example

As an example, a simplified model of the optic chiasm is presented.
This structure in the brain allows nerve fibers from the eyes to cross each other and connect to the opposite side of the brain.
In addition, a certain portion remains on the same side of the brain.

- [Tutorial](./notebooks/notebook-optic_chiasm)

![png](notebooks/optic_chiasm_files/optic_chiasm_17_1.png)
![png](notebooks/optic_chiasm_files/optic_chiasm_18_0.png)

## Module lists

[API documentation](https://3d-pli.github.io/fastpli/)

| module                                                                                               | information                                                   |
| ---------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| [`fastpli.analysis` ](https://3d-pli.github.io/fastpli/_autosummary/fastpli.analysis.html)           | analysis of 3D-PLI results                                    |
| [`fastpli.io` ](https://3d-pli.github.io/fastpli/_autosummary/fastpli.io.html)                       | input/output functions, e.g. to read/save fiber_bundles data  |
| [`fastpli.model.sandbox` ](https://3d-pli.github.io/fastpli/_autosummary/fastpli.model.sandbox.html) | building of simple 3d nerve fiber models                      |
| [`fastpli.model.solver` ](https://3d-pli.github.io/fastpli/_autosummary/fastpli.model.solver.html)   | generation of non intersection nerve fiber models             |
| [`fastpli.objects` ](https://3d-pli.github.io/fastpli/_autosummary/fastpli.objects.html)             | manipulation of fastpli objects (e.g. rotation)               |
| [`fastpli.tools` ](https://3d-pli.github.io/fastpli/_autosummary/fastpli.tools.html)                 | mathematical tools and helper function                        |
| [`fastpli.simulation` ](https://3d-pli.github.io/fastpli/_autosummary/fastpli.simulation.html)       | simulation of fiber models inside a virtual 3D-PLI microscope |

---

## Authors

- **Felix Matuschke**

## References

[fastPLI](https://github.com/3d-pli/fastpli) is an open source toolbox for modeling nerve fibers, simulating them in a [3D-PLI](https://dx.doi.org/10.3389%2Ffninf.2011.00034) microscope and the signal processing developed by the [fiber architecture group](https://www.fz-juelich.de/inm/inm-1/EN/Forschung/Fibre%20Architecture/Fibre%20Architecture_node.html) at the [Forschungszentrum Jülich](https://www.fz-juelich.de) - [INM1](https://www.fz-juelich.de/inm/inm-1/EN/Home/home_node.html).
This project has received funding from the European Union’s Horizon 2020 Research and Innovation Programme under Grant Agreement No. 7202070 ([Human Brain Project](https://www.humanbrainproject.eu/en/) SGA2).

|                                                                                                                                                                                  |                                                                                                                                                              |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
|                  [![Forschungszentrum Jülich](https://www.fz-juelich.de/SharedDocs/Bilder/INM/INM-1/EN/FZj_Logo.jpg?__blob=normal)](https://www.fz-juelich.de)                   | [Forschungszentrum Jülich](https://www.fz-juelich.de)                                                                                                        |
| [![FA-INM-1](https://avatars2.githubusercontent.com/u/51479655?s=200&v=4)](https://www.fz-juelich.de/inm/inm-1/EN/Forschung/Fibre%20Architecture/Fibre%20Architecture_node.html) | [Fiber Architecture - INM1 - Forschungszentrum Jülich](https://www.fz-juelich.de/inm/inm-1/EN/Forschung/Fibre%20Architecture/Fibre%20Architecture_node.html) |
|                                 [![HBP](https://sos-ch-dk-2.exo.io/public-website-production/img/HBP.png)](https://www.humanbrainproject.eu/en/)                                 | [Human Brain Project](https://www.humanbrainproject.eu/en/)                                                                                                  |

## License

This project is licensed under the MIT License - see the [LICENSE](https://github.com/3d-pli/fastpli/blob/master/LICENSE) file for details
