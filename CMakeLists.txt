cmake_minimum_required (VERSION 3.16)
project (proto)

set(CMAKE_CXX_STANDARD 17)

## Backends
add_subdirectory(cpp)
#add_subdirectory(python)

#find_package(Qt6 REQUIRED COMPONENTS Widgets)
#find_package(Python3 REQUIRED COMPONENTS Interpreter)

#add_executable(proto "/home/vladimir/QtCode/proto/python/main.py")
set(CMAKE_LIBRARY_OUTPUT_DIRECTORY ${CMKE_BINARY_DIR}/python/)

