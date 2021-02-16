<!--
________             ___________________________
___  __/_____ _________  /___  __ \__  /____  _/
__  /_ _  __ `/_  ___/  __/_  /_/ /_  /  __  /
_  __/ / /_/ /_(__  )/ /_ _  ____/_  /____/ /
/_/    \__,_/ /____/ \__/ /_/     /_____/___/
-->

# Fiber Architecture Simulation Toolbox for PLI

![fastpli-logo](images/logo.svg)

[fastPLI](https://github.com/3d-pli/fastpli) is an open source toolbox for modeling nerve fibers, simulating them in a [3D-PLI](https://dx.doi.org/10.3389%2Ffninf.2011.00034) microscope and the signal processing developed by the [fiber architecture group](https://www.fz-juelich.de/inm/inm-1/EN/Forschung/Fibre%20Architecture/Fibre%20Architecture_node.html) at the [Forschungszentrum Jülich](https://www.fz-juelich.de) - [INM1](https://www.fz-juelich.de/inm/inm-1/EN/Home/home_node.html).

It consists of three consecutive parts:

- [Sandbox](./Sandbox): building nerve fiber models.
- [Solver](./Solver): solve collisions of nerve fiber models
- [Simulation](./Simulation): 3D-PLI simulations of nerve fiber models

In addition, other modules exist to support io and analysis.

| module                                                                                               | information                                                   |
| ---------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| [`fastpli.analysis` ](https://3d-pli.github.io/fastpli/_autosummary/fastpli.analysis.html)           | analysis of 3D-PLI results                                    |
| [`fastpli.io` ](https://3d-pli.github.io/fastpli/_autosummary/fastpli.io.html)                       | input/output functions, e.g. to read/save fiber_bundles data  |
| [`fastpli.model.sandbox` ](https://3d-pli.github.io/fastpli/_autosummary/fastpli.model.sandbox.html) | building of simple 3d nerve fiber models                      |
| [`fastpli.model.solver` ](https://3d-pli.github.io/fastpli/_autosummary/fastpli.model.solver.html)   | generation of non intersection nerve fiber models             |
| [`fastpli.objects` ](https://3d-pli.github.io/fastpli/_autosummary/fastpli.objects.html)             | manipulation of fastpli objects (e.g. rotation)               |
| [`fastpli.tools` ](https://3d-pli.github.io/fastpli/_autosummary/fastpli.tools.html)                 | mathematical tools and helper function                        |
| [`fastpli.simulation` ](https://3d-pli.github.io/fastpli/_autosummary/fastpli.simulation.html)       | simulation of fiber models inside a virtual 3D-PLI microscope |

## Tutorials

- [Sandbox](./notebooks/sandbox)
- [Solver](./notebooks/solver)
- [Simulation](./notebooks/simulation)
- [Optic Chiasm](./notebooks/optic_chiasm)

---

## Authors

- **Felix Matuschke**

## References

|                                                                                                                                                                                  |                                                                                                                                                              |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------: | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
|                  [![Forschungszentrum Jülich](https://www.fz-juelich.de/SharedDocs/Bilder/INM/INM-1/EN/FZj_Logo.jpg?__blob=normal)](https://www.fz-juelich.de)                   | [Forschungszentrum Jülich](https://www.fz-juelich.de)                                                                                                        |
| [![FA-INM-1](https://avatars2.githubusercontent.com/u/51479655?s=200&v=4)](https://www.fz-juelich.de/inm/inm-1/EN/Forschung/Fibre%20Architecture/Fibre%20Architecture_node.html) | [Fiber Architecture - INM1 - Forschungszentrum Jülich](https://www.fz-juelich.de/inm/inm-1/EN/Forschung/Fibre%20Architecture/Fibre%20Architecture_node.html) |
|                                 [![HBP](https://sos-ch-dk-2.exo.io/public-website-production/img/HBP.png)](https://www.humanbrainproject.eu/en/)                                 | [Human Brain Project](https://www.humanbrainproject.eu/en/)                                                                                                  |

## License

This project is licensed under the MIT License - see the [LICENSE](https://github.com/3d-pli/fastpli/blob/master/LICENSE) file for details
