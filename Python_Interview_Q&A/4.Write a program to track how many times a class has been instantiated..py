#Method 1: Tracking via a Class Variable
class A:
    count = 0  # Class-level variable

    def __init__(self):
        A.count += 1
        print("Class A is called")

# Instantiating objects
a1 = A()
a2 = A()
print("Total instances:", A.count)
# Output: Total instances: 2

#Method 2: Tracking via a Global Variable
count = 0  # Global variable

class B:
    def __init__(self):
        global count
        count += 1
        print("Class B is called")

b1 = B()
b2 = B()
print("Total instances:", count)
# Output: Total instances: 2