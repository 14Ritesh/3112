#==========================RECURSION  FACTORIAL SOLN===================================================
# def factorial(num):
#     if num <= 1:
#         return 1
#     return num * factorial(num-1)
# print(factorial(4))








#===============================capitalizeFirst solution===================================================
# def capitalizeFirst(arr):
#     result = []
#     if len(arr) == 0:
#         return result
#     result.append(arr[0][0].upper() + arr[0][1:])
#     return result + capitalizeFirst(arr[1:])

# print(capitalizeFirst(['car', 'taco', 'banana']))












#====================================power=======================================================================
# def power(base, exponent):
#     if exponent == 0:
#         return 1
#     return base * power(base, exponent-1)
# print(power(2,5))











#==========================fibonacci series==========================================
# def fib(num):
#     if num<2:
#         return num
#     return fib(num-1) + fib(num-2)

# print(fib(10))










#==============================================palindrome==========================================
def palindrome(strng):
    if len(strng) <= 1:
        return True
    if strng[0] != strng[len(strng)-1]:
        return False
    return palindrome(strng[1:-1])
    
print(palindrome('awesome'))
print(palindrome('foobar'))
print(palindrome('tacocat'))
print(palindrome('amanaplanacanalpanama'))
print(palindrome('naman'))



