sandwiches = ["beef sarnie", "blt", "smoked salmon and cream cheese", "pastrami", "pastrami", "pastrami"]
finished_sandwiches = []
print ("sorry, there is no pastrami")
while "pastrami" in sandwiches:
    sandwiches.remove("pastrami")
while sandwiches:
    for sandwich in sandwiches:
        print (f"I made your {sandwich} order")
        finished = sandwiches.pop()
        finished_sandwiches.append(finished)
print (finished_sandwiches)