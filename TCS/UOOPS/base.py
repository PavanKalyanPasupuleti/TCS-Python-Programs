class Demo:
    def __init__(self,name,cs,ppc,nop):
        self.name=name
        self.cs=cs
        self.ppc=ppc
        self.nop=nop
    def display(self):
        print('branchName',self.name)
        print('cupsSold',self.cs)
        print('pricePerCup',self.ppc)
        print('numberOfEmployees',self.nop)
    def Total_Revenue(self):
        print("Total Amount",self.cs*self.ppc)
branch1=Demo("Animutyam",5,16,7)
branch1.display()
branch1.Total_Revenue()
