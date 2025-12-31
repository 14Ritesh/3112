# from abc import ABC, abstractmethod
# class Irctc(ABC):

#     @abstractmethod
#     def bookTicket(self):
#         pass

# class makeMyTrip(Irctc):

#     def bookTicket(self):
#         print("  =======================================================================  ")
#         print("      Welcome to makemytrip.com       ")
#         source = input("enter a source station name")
#         destination = input("enter a destination name")
#         date = input("enter date")
#         print("  =======================================================================  ")


# class GoIbibo(Irctc):

#     def bookTicket(self):
#         print("      Welcome to GoIbibo.com       ")
#         source = input("enter a source station name")
#         destination = input("enter a destination name")
#         date = input("enter date")
#         print("  =======================================================================  ")



# class Yatra(Irctc):
    
#     def bookTicket(self):
#         print("      Welcome to Yatra.com       ")
#         source = input("enter a source station name")
#         destination = input("enter a destination name")
#         date = input("enter date")
#         print("  =======================================================================  ")



# m = makeMyTrip()
# m.bookTicket()

# g = GoIbibo()
# g.bookTicket()

# y = Yatra()
# y.bookTicket()











#==============================================================================Encapsulation=================================================================================
#===========================================private and protected data member============================================================================================


# Parent class
class Base:
    def __init__(self):
        print("Parent class constructor called")
        self.a = "Prashant"     # public data member
        self.__c = "Ashish"     # private data member (double underscore)


# Child class
class Derived(Base):
    def __init__(self):
        # Calling constructor of Base class
        Base.__init__(self)

        # print("Calling members of base class:")
        # print("Public member:", self.a)
        # print("Protected member:", self.__c)


# Object creation
obj1 = Derived()
print(obj1.a)
print(obj1.__c)

# obj2 = Base()
# print(obj2.a)
# print("Accessing protected member from outside class:", obj2.__c)


