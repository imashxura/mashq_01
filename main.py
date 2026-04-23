# mashq_01
# 7 - misol

class Animal:
    def __init__ (self , type, sound):
        self.type = type
        self.sound = sound
    def make_sound(self):
        print(f"{self.sound}, {self.type}")


# 8-misol

class Movie:
    def __init__(self, title, genere):
        self.title = title
        self.genere  = genere
    def info(self):
        print(f" Film: {self.title}  Janr: {self.genere} ")
m1 = Movie("Avatar", "Fantasty")
m1.info()

# 9-misol

class Laptop:
    def __init__(self, model, ram):
        self.model = model
        self.ram  = ram
    def show_specs(self):
        print(f"{self.model} {self.ram} RAM")
k1 = Laptop("HP ", "16GB")
k1.show_specs()
