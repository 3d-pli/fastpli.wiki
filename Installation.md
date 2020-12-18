# Installation

## Dependencies

### Requirements

* C++17
* Make
* CMake
* Python3
* MPI
* OpenGL

### Submodules

* pybind11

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
git clone https://github.com/3d-pli/fastpli.git
cd fastpli
```

### Compilation and Installation

```sh
make fastpli
pip3 install .
```

### Run Tests

```sh
python3 tests/test.py
```

## Tests

```sh
python3 setup.py test
```

## Examples

```sh
# install required modules for examples
pip3 install -r examples/requirements.txt

# run examples
python3 examples/sandbox.py
python3 examples/solver.py
python3 examples/simpli.py
python3 examples/simulation_pipeline.py
```

## Docs

```sh
make docs
open docs/build/html/index.html
```
