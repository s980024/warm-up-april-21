class Pet():
    @classmethod
    def get_class_info(cls):
        return "This is the Pet Class!"
    
    def __init__(self, name, pet_type):
        self.name = name
        self.pet_type = pet_type

    def write_animal_details(self):
        with open(f'animal_details_{self.name}.txt', 'w') as f:
            f.write(f'Name: {self.name}\n')
            f.write(f'Type: {self.pet_type}\n')
    
    def sound(self):
        if self.pet_type == "dog":
            return "woof!"
        elif self.pet_type == "cat":
            return "meow"
        else:
            return "roar"
        

x = Pet('Sophie', 'dog')
x.write_animal_details()
# print(x.school)