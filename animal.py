class Animal:
    def __init__(self, pet_name, animal_type, breed, color, weight, owner_name, owner_email, balance):
        self.pet_name = pet_name    # Public variable

        # Private fields (name-mangled)
        self.__animal_type = animal_type
        self.__breed = breed
        self.__color = color
        self.__weight = weight
        self.__owner_name = owner_name
        self.__owner_email = owner_email
        self.__balance = balance
        
        self.__current_charges = 0.0

    @property # Getter
    def current_charges(self):
        return self.__current_charges
    
    @current_charges.setter # Setter
    def current_charges(self, amount):
        if not isinstance(amount, (int, float)):
            raise ValueError('Charge amount must be numeric.')
        if amount < 0:
            raise ValueError('Charge amount cannot be negative.')
        
        self.__current_charges += float(amount)

    ''' Deprecated code in favor of the __str__ method
    def owner_pet_summary(self):
        print(f"Pet Name: {self.pet_name} -- Animal Type: {self.__animal_type}")
        print(f"Breed: {self.__breed}; Color: {self.__color}; Weight: {self.__weight}")
        print(f"Owner: {self.__owner_name}: {self.__owner_email}")
        print(f"\nStarting Balance: ${self.__balance:.2f}")
    '''

    def __str__(self):
        return_string = f'Pet Name: {self.pet_name} -- Animal Type: {self.__animal_type}\n'
        return_string += f'Breed: {self.__breed}; Color: {self.__color}; Weight: {self.__weight}\n'
        return_string += f'Owner: {self.__owner_name}: {self.__owner_email}\n'
        return_string += f'\nStarting Balance: ${self.__balance:.2f}'

        return return_string
    
    def email_balance(self):
        total_due = self.__balance + self.__current_charges
        return f"Email to: {self.__owner_email} | Current Unpaid Balance: ${total_due:.2f}"

    # Meant to be overriden in the child classes.
    def annual_checkup_cost(self):
        return 0.0
    
    def get_unpaid_balance(self):
        return self.__balance + self.__current_charges