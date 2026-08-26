# find the difference between

import math

print(math.pow(10,0.5))
print(10**0.5)

# why to use math.pow and 10**0.5
#  is there any difference in speed between pow and 10**0.5
# check this out : https://stackoverflow.com/questions/20969773/exponentials-in-python-xy-vs-math-powx-y

#The big difference of math.pow to both the builtin pow and the power operator ** is that it always uses float semantics.
#So if you, for some reason, want to make sure you get a float as a result back, then math.pow will ensure this property.