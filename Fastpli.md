# fastPLI

The [Fiber Architecture Simulation Toolbox for 3D-PLI (fastPLI)](https://github.com/3d-pli/fastpli) is an open source toolbox for modeling nerve fibers, simulating them in a [3D-PLI](https://dx.doi.org/10.3389%2Ffninf.2011.00034) microscope and the signal processing developed by the [fiber architecture group](https://www.fz-juelich.de/inm/inm-1/EN/Forschung/Fibre%20Architecture/Fibre%20Architecture_node.html) at the [Forschungszentrum Jülich](https://www.fz-juelich.de) - [INM1](https://www.fz-juelich.de/inm/inm-1/EN/Home/home_node.html).

It consists of three consecutive parts:

- [Sandbox](./Sandbox): building nerve fiber models.
- [Solver](./Solver): solve collisions of nerve fiber models
- [Simulation](./Simulation): 3D-PLI simulations of nerve fiber models

In addition, other modules exist to support io and analysis.

## Content

| module                  | information                                                   |
| ----------------------- | ------------------------------------------------------------- |
| `fastpli.analysis`      | analysis of 3D-PLI results                                    |
| `fastpli.io`            | input/output functions, e.g. to read/save fiber_bundles data  |
| `fastpli.model.sandbox` | building of simple 3d nerve fiber models                      |
| `fastpli.model.solver`  | generation of non intersection nerve fiber models             |
| `fastpli.objects`       | manipulation of fastpli objects (e.g. rotation)               |
| `fastpli.tools`         | mathematical tools and helper function                        |
| `fastpli.simulation`    | simulation of fiber models inside a virtual 3D-PLI microscope |
