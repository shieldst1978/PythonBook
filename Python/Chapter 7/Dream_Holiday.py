Holidays = {}
keep_going = True
while keep_going:
    name = input("what is your name?")
    place = input("Where would you like to go?")
    Holidays[name] = place
    exit_condition = input("would you like to quit? yes or no")
    if exit_condition == "yes":
        keep_going = False

for name, place in Holidays.items():
    print (f"{name} would like to go to {place}")