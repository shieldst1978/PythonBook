ACTIVE = True
while ACTIVE:
    age = input("how old are you?  If you need to ditch this system, type exit")
    if age == "exit":
        ACTIVE = False
    elif int(age) < 3:
        print ("your ticket is free, gratis!")
    elif int(age) < 12:
        print ("your ticket is £10")
    else:
        print ("your ticket is going to set you back a whole £15, enough for 2 London pints!")