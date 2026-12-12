class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
       print("Generic animal sound")
class Dog(Animal):  #Child class of Animal
    def speak1(self):
         print("Woof..!")
class Cat(Animal):
    def speak(self):
        print("Meow!")

#Create Objects
my_dog = Dog('Robert')
my_cat = Cat('Fluffy')
#Both contains Name att. inherited from Class Animal
print(my_dog.name)
print(my_cat.name)
#Both has speak method but different it behaves differently
my_dog.speak1()
my_cat.speak()

# Calling Parent Constructor with super()
class Bird(Animal):
    def __init__(self, name, wingspan):
        super().__init__(name)  # Call Animal's __init__ to set the name
        self.wingspan = wingspan # Add a Bird-specific attribute

my_bird = Bird("Tweety", 10)
print(my_bird.name)      # Output: Tweety (set by Animal's constructor)
print(my_bird.wingspan)  # Output: 10   (set by Bird's constructor)