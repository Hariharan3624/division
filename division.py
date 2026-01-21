variable = print("please type in a numbers which you wanted to be divided by :")
variable1 = int(input("type in number one:"))
variable2 = int(input("type in number two:"))
if variable1%variable2==0:
    print(variable1,"is divisible by",variable2)
else:
    print(variable1,"is not divisible by",variable2)