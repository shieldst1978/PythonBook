responses = {}
# set a flag to determine whether polling is active.
polling_active = True
while polling_active:
    name = input("what is your name?")
    response = input("what mountain would you like to climb?")
    #store the responses in the responses dictionary
    responses[name] = response
    repeat = input("would you like to continue? yes/no")
    if repeat == "no":
        polling_active = False
#Polling has completed, print the results
print ("\n----Poll Results----\n")
print (responses)
for name in responses:
    print (f"{name} wants to climb {response}")