# Installation

Note:

> The current version of `fastpli` can only be run under Linux as operating system due to dependencies.
> If you want to use `fastpli` under Windows, please use the Windows subsystem for Linux.
> To enable graphical output, you must install an X server.
> For more information, see <https://wiki.ubuntu.com/WSL>.
> Support for macOS is planned for the future.

## Dependencies

### Requirements

- C++17
- Make
- CMake
- Python3
- MPI
- OpenGL (optional, recommended)

### Submodules

- pybind11

## Install instructions

### Packages

Install all necessary packages.

For Ubuntu:

```sh
sudo apt install gcc g++ cmake make git
sudo apt install python3-dev python3-venv
sudo apt install libopenmpi-dev freeglut3-dev
```

### Clone repository

```sh
git clone https://github.com/3d-pli/fastpli.git
cd fastpli
```

### Compilation

Use zour favorite environment e. g. `python3 -m venv env` and `source env/bin/activate`

```sh
make fastpli
pip3 install .
```
