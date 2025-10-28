class Person():
    name = " "
    age = " "
    fav_colour = " "
    living = " "
    fav_hobby = " "

    def __init__(self):
        print("New person is created")

    def info(self):
        name = input("ENTER YOUR NAME:  ")
        age = int(input("ENTER YOUR AGE:  "))
        fav_colour = input("ENTER YOUR FAVOURITE COLOUR:  ")
        living = input("ENTER WHERE YOU LIVE:  ")
        fav_hobby = input("ENTER YOUR FAVOURITE HOBBY:  ")

    def show_info(self):
        print(self.name)
        print(self.age)
        print(self.fav_colour)
        print(self.living)
        print(self.fav_hobby)


siya = Person()
siya.info()
siya.show_info()