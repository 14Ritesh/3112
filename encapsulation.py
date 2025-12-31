# Parent class
class Rbi:

    # Public method
    def publicPolicy(self):
        print("Check the public policy")

    # Private method (name mangling)
    def __privatePolicy(self):
        print("There is some private policy which is not accessible to public")


# Child class
class Sbi(Rbi):

    def __init__(self):
        # super().__init__()   # calling parent class constructor
        Rbi.__init__(self)       # calling parent class constructor

    # Child class public method
    def callingPublicMethod(self):
        print("\nInside child class")
        self.publicPolicy()  # calling parent class public method

    # Child class method calling private method (using name mangling)
    def callingPrivateMethod(self):
        self.__privatePolicy()


# Object creation
# obj = Sbi()
# obj.callingPublicMethod()
# obj.callingPrivateMethod()
# obj.publicPolicy()
# obj.__privatePolicy()
obj2 = Rbi()
obj2.publicPolicy()
obj2.__privatePolicy()

