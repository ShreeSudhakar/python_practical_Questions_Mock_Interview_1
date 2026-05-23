class A:
    def demo(self):
        print("In Class A")

class B(A):
    def demo(self):
        print("In Class B")

class C(A):
    def demo(self):
        print("In Class C")

# D inherits from both B and C
class D(B, C):
    pass

test = D()
test.demo()
# Output: "In Class B"
# Reason: Python resolves inheritance from left to right using Method Resolution Order (MRO). Because B is specified before C in class D(B, C), it checks B first.