from datetime import date

class Person:

    def __init__(self, name, country, dob):
        self.name = name
        self.country = country
        self.dob = dob

    def age(self):
        today = date.today()

        years = today.year - self.dob.year

        if (today.month, today.day) < (self.dob.month, self.dob.day):
            years = years - 1

        return years

p = Person("Snehal", "India", date(2004, 5, 10))

print("Name:", p.name)
print("Country:", p.country)
print("Age:", p.age())