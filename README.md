## Requirements
- Python 3.x
- CMake 3.20+
- C++ compiler
- pybind11
- PySide6

## Install deps
pip install pybind11 PySide6

## Build
mkdir build
cd build
cmake ..
cmake --build .

## Run
Make sure Python can find the compiled module:

On Linux/macOS:
export PYTHONPATH=./build/cpp

On Windows:
set PYTHONPATH=./build/cpp

Then run:
python python/main.py

## Notes
- Compiled module will be named something like: mycpp*.so / .pyd
- You can extend module.cpp with more C++ logic

## в терминале
```bash
sudo apt-get install python3-pybind11

python3 -m venv .venv
source .venv/bin/activate
pip install pybind11
pip install pyinstaller
pyinstaller app.spec

```
