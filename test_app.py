from main import Pet

example_pet = Pet('Sophie', 'dog')

def test_grade():
    assert example_pet.sound() == 'woof!'



def test_get_class_info():
    assert Pet.get_class_info() == "This is the Pet Class!"

def test_file_creation():
    with open('animal_details_Sophie.txt', 'r') as f:
        content = f.read()
        assert content != ""