from animal import Animal

class Dog(Animal):
    def __init__(self, pet_name, animal_type, breed, color, weight, owner_name, owner_email, balance):
        super().__init__(pet_name, animal_type, breed, color, weight, owner_name, owner_email, balance)

    def annual_checkup_cost(self):
        return 95.00