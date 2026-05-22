# CMakeList.txt : CMake project for py_cpp_template, include source and define
# project specific logic here.

cmake_minimum_required(VERSION 3.16)

set(CMAKE_AUTOMOC ON)
set(CMAKE_AUTOUIC ON)
set(CMAKE_AUTORCC ON)

if(POLICY CMP0148)
  cmake_policy(SET CMP0148 OLD)
endif()


set(pybind11_DIR "C:/Users/vladimir/AppData/Roaming/Python/Python314/site-packages/pybind11/share/cmake/pybind11")
find_package(pybind11 REQUIRED)
find_package(Python COMPONENTS Interpreter Development REQUIRED)
find_package(Python3 COMPONENTS Interpreter Development REQUIRED)

pybind11_add_module(mycpp module.cpp)
target_link_libraries(mycpp PRIVATE Python3::Python)
