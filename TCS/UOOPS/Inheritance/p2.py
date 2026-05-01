class Grand:
    def __init__(self):
        print('Grand class')
    def f(self):
        print('Grand Method')
class Parent(Grand):
    def ddfI():
        print('Parent Class Constructor')
class Child(Parent):
    def __init__(self):
        super().__init__()
        print('Child Constructor')

c=Child()
c.f()