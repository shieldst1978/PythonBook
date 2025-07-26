seating_group = input("How many people are in your group? ")
seating_group = int(seating_group)
if seating_group > 8:
    print (f"I'm afraid we don't currently have a table for {seating_group}, you will have to wait a bit")
else:
    print (f"your table for {seating_group} is ready, come over here")
