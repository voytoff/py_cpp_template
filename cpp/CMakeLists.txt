# CMakeList.txt : CMake project for py_cpp_template, include source and define
# project specific logic here.

cmake_minimum_required(VERSION 3.16)

set(pybind11_DIR "C:/Users/vladimir/AppData/Roaming/Python/Python314/site-packages/pybind11/share/cmake/pybind11")
find_package(pybind11 REQUIRED)
find_package(Python3 COMPONENTS Interpreter Development REQUIRED)

pybind11_add_module(mycpp module.cpp)
target_link_libraries(mycpp PRIVATE Python3::Python)
