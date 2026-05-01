class Branch:
    def __init__(self,name,cs,ppc,nep):
        self.name=name
        self.cs=cs
        self.ppc=ppc
        self.nep=nep
    def display(self):
        print(f"branchName {self.name}")
        print(f"cupsSold {self.cs}")
        print(f"pricePerCup {self.ppc}")
        print(f"numberOfEmployees {self.nep}")


class ChaiShop:
    name=None
    age=None

br=ChaiShop()
br.name='vignesh'
br.age=30
print(br.name)
print(br.age)