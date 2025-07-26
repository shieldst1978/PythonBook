number = input("please input a number ")
number = int(number)
divided = number % 10
if divided == 0:
    print (f"{number} is divisible by 10")
else:
    print (f"{number} isn't divisible by 10")