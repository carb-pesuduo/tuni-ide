class GWA:
    
    def __init__(self):
        self.subtotal = []
        self.units = []
    
    def gradePerUnit(self):
        subjects = int(input("How subjects will you calculate? "))
        
        while len(self.subtotal) != subjects:
            unit, grade = userInput()
            calculated = unit * grade
            
            self.subtotal.append(calculated)
            self.units.append(unit)
    
    def compute(self):
        total = 0
        totalUnits = 0
        
        for i in self.subtotal:
            total += i
        
        for i in self.units:
            totalUnits += i
        
        return total, totalUnits


def userInput():
    
    while True:
        try:
            unit = int(input("Unit Amount: "))
            grade = float(input("Grade: "))
            return unit, grade
        except ValueError:
            print("Invalid input, try again.")


def main():
    
    gwa = GWA()
    gwa.gradePerUnit()
    
    total, totalUnits = gwa.compute()
    GWA_value = total / totalUnits
    
    print()
    print(f"Total Units  : {totalUnits}")
    print(f"Total Grades : {total}")
    print(f"Your GWA     : {GWA_value}")


main()
