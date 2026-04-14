import math

import numpy

print("It's math! It has type {}".format(type(math)))
print("\n")

print(dir(math))
print("\n")

print(math.log10(1000))
print("\n")

print("pi to 4 significant digits = {:.4}".format(math.pi))
print("\n")

print("numpy.random is a", type(numpy.random))
print("it contains names such as...",
      dir(numpy.random)[-15:]
     )

print("\n")
