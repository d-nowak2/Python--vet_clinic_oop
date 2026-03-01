# vet_clinic_oop
Introduction to Object-Oriented Programming with Vet Clinic

Run main.py

Animal.py -- Parent class for all other inherited classes

Children Classes:
    -- cat.py
    -- dog.py
    -- ferret.py
    -- guinea_pig.py


Pay particular attention to the reading of a CSV file using the csv.DictReader() class.

Further, we extracting the pet type from the file, and instantiating concrete child classes for the specific type of pet found in each row of the file. The rows from the file are transformed into animal objects of specific animal types. 

This program then iterates thorugh a collection of animals (all the rows in the file stored as object instances) and prints varying information.