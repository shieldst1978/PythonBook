userNames = ["admin", "shieldst", "shieldsk", "shieldsb", "shieldsc"]
adminUser = "admin"
if userNames:
    for name in userNames:
        if adminUser in userNames:
            print (f"Hello {name}, would you like to hear a status report?")
        else:
            print (f"yo {name}, how goes it?")
else:
    print ("we need some more users!")