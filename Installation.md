# Installation:

## Dependencies

### Requirements:
 - C++17
 - Make
 - CMake
 - Python3
 - MPI
 - OpenGL

### Submodules:

 - pybind11

### Operating systems

#### Debian based

```sh
sudo apt install gcc g++ cmake make git 
sudo apt install python3-dev python3-venv
sudo apt install libopenmpi-dev freeglut3-dev
```
<!-- libhdf5-openmpi-dev -->

#### macOS

Tested by installing all necessary requirements with `homebrew`

#### Windows

Testes inside Windows `WSL` (Windows Subsystem for Linux). Then use the Ubuntu instructions.

## Install instructions

### Clone repository

```sh
git clone <fastPLI-repository>
cd fastpli
```

### Compilation and Installation

```sh
make fastpli
pip3 install .
```

### Run Tests 
```sh
python3 setup.py test
```
