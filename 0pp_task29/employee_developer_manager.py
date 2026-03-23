class Employee:
    def work(self):
        print("Employee works")

class Developer(Employee):
    def work(self):
        print("Developer writes code")

class Manager(Employee):
    def work(self):
        print("Manager manages team")

Developer().work()
Manager().work()