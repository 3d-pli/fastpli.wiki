# Installation

## Dependencies

### Requirements

* C++17
* Make
* CMake
* Python3.6 >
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

#### macOS

Future implementation.

#### Windows

Testes inside Windows `WSL` (Windows Subsystem for Linux). Then use the Ubuntu instructions.

## Install instructions

### Clone repository

```sh
git clone https://github.com/3d-pli/fastpli.git
cd fastpli
```

### Compilation and Installation

Activate your favorite environment.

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
