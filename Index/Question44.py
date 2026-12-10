class Library:

    def read(self):
        self.acc_no = input("Enter Acc Number: ")
        self.title = input("Enter Title: ")
        self.author = input("Enter Author: ")
        self.publisher = input("Enter Publisher: ")

    def compute(self):
        days = int(input("Enter late days: "))
        fine = days * 5
        print("Fine: Rs.", fine)

    def display(self):
        print("Acc Number:", self.acc_no)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Publisher:", self.publisher)


obj = Library()

obj.read()
obj.compute()
obj.display()