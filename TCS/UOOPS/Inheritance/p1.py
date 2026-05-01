class Parent:
    def show(self):
        print("This is PArent class")
    def det(self):
        print('This parent method')
class Child(Parent):
    s=0
c=Child()
c.show()
c.det()