class Patient():
    def __init__(self,bill_amount):
        self.set_bill(bill_amount)

    def set_bill(self, bill_amount):
        self.__bill_amount = bill_amount

    def get_bill(self):
        return self.__bill_amount

    def calculate_bill(self):
        return self.__bill_amount

class SeniorPatient(Patient):
    def __init__(self, bill_amount):
        super().__init__(bill_amount)

    def calculate_bill(self):
        return self.get_bill() * 0.8 

class PhilHealthPatient(Patient):
    def __init__(self, bill_amount):
        super().__init__(bill_amount)

    def calculate_bill(self):
        return self.get_bill() * 0.85


aa = SeniorPatient(1000)
print("Senior Patient Bill: ", aa.calculate_bill())
a = PhilHealthPatient(1000)
print("PhilHealth Patient Bill: ", a.calculate_bill())