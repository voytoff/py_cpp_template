// py_cpp_template.cpp : Defines the entry point for the application.
//

#include "module.h"
#include <pybind11/pybind11.h>

namespace py = pybind11;

int add(int a, int b) {
  return a + b;
}

PYBIND11_MODULE(mycpp, m) {
  m.def("add", &add, "Add two numbers");
}