
# MPI execution:

The PLI simulation library simPLI supports mpi.

## Volume generation:

The generated volume will be split corresponding to the mpi processes. Each mpi process calculates the label_field and vector_field volume seperatly.

## PLI simulation:

Each mpi process simulates the light-tissue interaction on its volume. When a light beam needs to change to a neighboured volume, it is transmitted via mpi communication.

## Parallel HDF5io:

To be able to save the seperated data into a single hdf5 file, a paralel implementation of h5py is needed. However, a parallel installation of h5py is required. However, h5py can only be installed either serially or in parallel:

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
mpiexec -n 2 python3 examples/simpli_mpi.py
```
