# import re
# count = 0
# matcher = re.finditer("Hi", "HiHiHiHi")
# #print(matcher)
# for i in matcher:
#     count+=1
#     print(i.start(), "...", i.end(), "...", i.group())
# print("the no. of occurences: ", count)






# import re
# count = 0
# pattern = re.compile("function")
# #print(pattern)
# matcher = pattern.finditer("A function in python is defined by a def statement")
# #print(matcher)
# for i in matcher:
#     count+=1
#     print(i.start(), "...", i.end(), "...", i.group())
# print("the no. of occurences: ", count)













# import re

# obj = input("enter any character")
# objmatch = re.finditer(obj, "a7b @9kz")

# for match in objmatch:
#     print(match.start(), "...", match.end(), "...", match.group())






#===================================match function=================================
# import re
# a = input("enter string to perform match operation")
# mtch = re.match(a, "python is very important language")
# print(mtch)
# if mtch != None:
#     print("match found at beggining level")
#     print(mtch.start(), "  ", mtch.end())
# else:
#     print("there is no matching at beggining level")








# import re
# a = input("enter string to perform match operation")
# mtch = re.match(a, "pythonisvery")
# print(mtch)
# if mtch != None:
#     print("match found at beggining level")
#     print(mtch.start(), "  ", mtch.end())
# else:
#     print("there is no matching at beggining level")










# import re
# a = input("enter string to perform match operation")
# mtch = re.search(a, "python sss dynamic lannn")
# print(mtch)
# if mtch != None:
#     print(mtch.start(), "...", mtch.end(), "...", mtch.group())
# else:
#     print("there is no matching anywhere")







#=======================================================findall() function=====================================================
# import re
# mtch = re.findall('[^a-zA-Z0-9]', "abch3hdh5bk7ZQ$&*")                              # ^---> this means not/except
# print(mtch)








#=======================================================sub() function=====================================================
# import re
# obj = re.sub('[a-z,A-Z]', 'X', '2345 ABCD Fabc deff')
# print(obj)







#=======================================================subn() function=====================================================
# import re
# obj = re.subn('[0-7]', '@', 'ab3gd6nk17')
# print(obj)
# print('the string is= ', obj[0])
# print("the no. of replacement is= ", obj[1])









#========WAP to check the valid mobile no-====================================
# import re
# mo = input("enter the mobile no: ")
# obj = re.fullmatch("[0-5]\d{9}", mo)
# if obj!=None:
#     print("valid mobile no.")
# else:
#     print("invlid mobile no.")












#========WAP to check the valid mail ID-====================================
# import re
# s = input("enter the mail ID: ")
# m = re.fullmatch("\w[a-zA-Z0-9_.]*@gmail[.]com", s)
# if m!=None:
#     print("valid mail ID")
# else:
#     print("invlid mail ID")













import re

pattern = input("Enter pattern to search: ")

with open(r"D:\python-wipro\31-12\sample.txt", "r", encoding="utf-8") as f:
    data = f.read()

# print("----- FILE CONTENT START -----")
# print(data)
# print("----- FILE CONTENT END -----")

matches = re.finditer(pattern, data)

found = False
for match in matches:
    found = True
    print("Start:", match.start())
    print("End:", match.end())
    print("Group:", match.group())

if not found:
    print("No match found")


