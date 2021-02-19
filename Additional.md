# Additional notes

## Pybind11

[Pybind11](https://github.com/pybind/pybind11) allows you to write a Python <-> C++ interface.
It is similar to Cython, but on the C++ side instead of Python.

I have tried to write the interface so that almost no data is copied.
This is possible with C contiguous numpy arrays, since these are used for the `tissue` and `optical_axis` arrays, which have the most memory usage.

I used [Pybind11](https://github.com/pybind/pybind11) to provide easy access to the libary.
In addition to the [Pybind11](https://github.com/pybind/pybind11) implementation, I created other pure Python routines, solver.py and simpli.py.
These classes are designed to detect most user errors, such as unsupported data types or conflicts in parameters.

## MPI

[MPI](https://en.wikipedia.org/wiki/Message_Passing_Interface) is only used within the simulation part (see [here](.ParallelExecution)).
It is designed in such a way that the memory consumption can be distributed over several staves.

## Simulation

All results in these simulations have been tested for quite a long time.
Nevertheless, I can of course not guarantee a flawless implementation.

## Need help?

Please do not hesitate to ask for help.
Any idea is also welcome.
