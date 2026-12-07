import pkg
from pkg import talking
from pkg.calc import sub_positive as sp

print("Hello world!")
print(talking.greetings("Tom"))
print(talking.farewell("Andrea"))

print(sp(8, 10))

print(pkg.__path__)
