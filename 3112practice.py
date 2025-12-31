# def exponentiation(base, exponent):
#     a = base**exponent
#     return a
# print(exponentiation(2, 5))









# def count_substring(main_string, sub_string):
#     count = 0
#     main_len = len(main_string)
#     sub_len = len(sub_string)
 
#     for i in range(main_len - sub_len + 1):
#         if main_string[i:i + sub_len] == sub_string:
#             count += 1
 
#     return count
 
# result = count_substring("abababab","ab")
# print(result)










# def calculate_ERG(ERP):
#     if (ERP >=30 and ERP<=50):
#         return "D"
#     elif (ERP >=51 and ERP<=60):
#         return "C"
#     elif (ERP >=61 and ERP<=80):
#         return "B"
#     elif (ERP >=81 and ERP<=100):
#         return "A"
# ERP = int(input())
# print(calculate_ERG(ERP))














# def lucky_customers(productTypes, numK, prices):
#     count = 0
 
#     for i in range(productTypes):
#         for j in range(i + 1, productTypes):
#             if abs(prices[i] - prices[j]) == numK:
#                 count += 1
#     return count
 
# productTypes = 6
# numK = 13
# prices = [10, 15, 23, 14, 2, 15]
 
# result = lucky_customers(productTypes, numK, prices)
# print("Total lucky customers:", lucky_customers(productTypes, numK, prices))










# import datetime
# #datetime formatting
# date = datetime.datetime.now()
# print("It's now: {:%d/%m/%Y  %H:%M:%S}".format(date))











def discount(num):
    even_sum = 0
    odd_sum = 0

    for digit in str(num):
        d = int(digit)
        if d % 2 == 0:
            even_sum += d
        else:
            odd_sum += d

    return even_sum * odd_sum

n = int(input("Enter a number: "))
result = discount(n)
print("total discount is:", result)


    
