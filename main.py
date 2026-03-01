import csv

from cat import Cat
from dog import Dog
from ferret import Ferret
from guinea_pig import GuineaPig

def create_animal(row):
    animal_type = row['animal_type'].strip().lower()

    '''
    pet_name = row["pet_name"].strip()
    breed = row["breed"].strip()
    color = row["color"].strip()
    owner_name = row["owner_name"].strip()
    owner_email = row["owner_email"].strip()
    '''

    weight = row.get('weight', None)
    weight = float(weight.strip() or 0.0)

    balance = row.get('balance', None)
    balance = float(balance.strip() or 0.0)

    arguments = {
        "pet_name": row["pet_name"].strip(),
        "animal_type": animal_type,
        "breed": row["breed"].strip(),
        "color": row["color"].strip(),
        "weight": weight,
        "owner_name": row["owner_name"].strip(),
        "owner_email": row["owner_email"].strip(),
        "balance": balance
    }

    if animal_type == 'dog':
        return Dog(**arguments) # KWARGS dictionary -- Key/Word dictionary
    
    if animal_type == 'cat':
        return Cat(**arguments)
    
    if animal_type == 'ferret':
        return Ferret(**arguments)
    
    if animal_type == 'guinea pig':
        return GuineaPig(**arguments)

def main():
    animals = []

    with open('pets.csv', 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            animal = create_animal(row)
            animals.append(animal)

    print('----- Vet Clinic: Onwer/pet Summaries -----\n')
    for animal in animals:
        print('-' * 50)
        print(animal)

        animal.current_charges = animal.annual_checkup_cost()
        print(animal.email_balance())

    print("\n----- Today's New Charges -----\n")
    total_new_charges = sum(animal.annual_checkup_cost() for animal in animals)
    print(f'Total new charges added today (annual check up): ${total_new_charges:,.2f}')

    print("\n===== Today's New Charges =====\n")
    total_charges = sum(animal.get_unpaid_balance() for animal in animals)
    print(f'Total outstanding unpaid balances: ${total_charges:,.2f}')

if __name__ == '__main__':
    main()