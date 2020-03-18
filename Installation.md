# Installation:
The Makefile contains the instruction to create a virtual Python environment `env`.
All the following instructions and examples use this virtual environment.

```sh
# Compiling the source code, creating a venv and installing fastpli
make install
```

**OR** 
if you want to compile only the code, and install the package by the created setup.py with `make build` and `pip3 install build/.`
```sh
make build
pip3 install .
```

**OR** compile by hand
```sh
mkdir build
cd build
cmake ..
make
cd ..
pip3 install .
```

If you want a venv named *env*:
```sh
python3 -m venv env

# after python setting up the venv you can use 
source env/bin/activate
# or
env/bin/python3
env/bin/pip3
```

## Running tests
```sh
make test
```
