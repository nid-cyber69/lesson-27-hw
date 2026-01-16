class Dog:
    # class variable
    species = "Dog"

    def __init__(self, breed, age):
        # instance variables
        self.breed = breed
        self.age = age

    def display_details(self):
        print("Species:", Dog.species)
        print("Breed:", self.breed)
        print("Age:", self.age)
        print()

# creating objects of two different breeds
dog1 = Dog("Labrador", 3)
dog2 = Dog("German Shepherd", 5)

# displaying details
dog1.display_details()
dog2.display_details()

