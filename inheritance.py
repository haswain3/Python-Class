class Animal:

    def sound(self):
        print("Animal is making a sound")


class Cat(Animal):
    hasfur = True
    color = "white"

    def sleep(self):
        print("Cat is sleeping")


class Duck(Animal):
    def swim(self):
        print("The duck is swimming")


a = Animal()
c = Cat()
d = Duck()












