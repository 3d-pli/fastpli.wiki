# MPI execution

The PLI simulation library simPLI supports mpi.

note: the mpi pipeline is currently only recommended for multi node systems like on the infrustruce on supercomputers.
it is currently in an experimental stage.
The parallel algorithms of this toolbox were developed on the Jülich supercomputer [JURECA](https://www.fz-juelich.de/ias/jsc/EN/Expertise/Supercomputers/JURECA/JURECA_node.html).

## Volume generation

The generated volume will be split corresponding to the mpi processes. Each mpi process calculates the label_field and vector_field volume separately.

## PLI simulation

Each mpi process simulates the light-tissue interaction on its volume. When a light beam needs to change to a neighbored volume, it is transmitted via mpi communication.

## Parallel HDF5io

To be able to save the separated data into a single hdf5 file, a parallel implementation of h5py is needed. However, a parallel installation of h5py is required. However, h5py can only be installed either serially or in parallel:

```sh
# dependencies
sudo apt install libhdf5-openmpi-dev
```

```sh
# serial:
make h5py-serial

# parallel:
# Ubuntu: export HDF5_DIR=/usr/lib/x86_64-linux-gnu/hdf5/openmpi
make h5py-mpi

# clean:
make h5py-clean
```

```sh
# simpli supports mpi
pip3 install mpi4py
mpirun -n 2 python3 -m mpi4py examples/simpli_mpi.py
# however simpli.apply_optics can currently only run on 1 rank. Use mp_pool for speedup (see example/simpli.py)
```
