# MPI execution

Currently only the simulation class `Simpli` supports MPI.

### Note

> the mpi pipeline is currently only recommended for multi-node systems such as on the infrustruce on supercomputers.
> it is currently in an experimental stage.
> The parallel algorithms of this toolbox were developed on the Jülich supercomputer [JURECA](https://www.fz-juelich.de/ias/jsc/EN/Expertise/Supercomputers/JURECA/JURECA_node.html).

## Volume generation

The generated volume is divided according to the mpi processes. Each mpi process calculates the label_field and vector_field volume separately.

## PLI simulation

Each mpi process simulates the light-tissue interaction on its volume. When a light beam needs to change to a neighboring volume, it is transmitted via mpi communication.

### Note

> Optical simulation requires the full image to perform convolution on the image.
> Currently this is not supported for multi-node systems.
> At the moment it is recommended to save the images in a h5 file and then read the content on a single note, which can then be processed in parallel with the Python module 'multiprocessing'.
> The same applies to the analysis.

## Parallel HDF5io

To be able to store the separated data into a single hdf5 file, a parallel implementation of h5py is needed.

### Note

> h5py can only be installed either serially or in parallel. For more information, see <https://docs.h5py.org/en/stable/mpi.html>:

```sh
# dependencies
sudo apt install libhdf5-openmpi-dev
pip3 install mpi4py
```

```sh
# serial:
make h5py-serial

# parallel:
# export HDF5_DIR=/usr/lib/x86_64-linux-gnu/hdf5/openmpi
make h5py-mpi

# clean:
make h5py-clean
```

```sh
mpirun -n 2 python3 -m mpi4py examples/simpli_mpi.py
```
