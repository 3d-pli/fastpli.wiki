# Additional notes

## Pybind11

[Pybind11](https://github.com/pybind/pybind11) allows to write an python <-> C++ interface.
It is similar to cython, but on C++ side instead of python.

I tried to write the interface in such a way, that almost no data is copied.
This is possible with C-contiguous numpy arrays as they are used for the `tissue` and `optical_axis` array, which have the most memory consumption.

I used [Pybind11](https://github.com/pybind/pybind11) to allow easy access to the libary.
On top of the [Pybind11](https://github.com/pybind/pybind11) implementation, I build another pure Python rutines, solver.py and simpli.py.
These classes are designed in such a way that most user error will be recognized, such as not supported datatype or conflicts in parameters.

## MPI

[MPI](https://en.wikipedia.org/wiki/Message_Passing_Interface) is only used inside the simulation part (see [here](.ParallelExecution)).
It is desined to allow to distribute the memory consumption on multiple note systems.

## Simulation

All results in this Simulations are tested quite long.
However, of course I cannot granite for a error free implementation.
Hopefully in the near future my public available dissertation will have a detailed description and analysis of this software and its capabilities.

## Help

Please don't hesitate to ask for help.
Also any ideas are appreciated.
