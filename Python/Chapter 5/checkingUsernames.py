current_users = ["Tim", "Admin", "Kelly", "Bethany", "Charlie", "George"]
new_users = ["Dave", "Tim", "GEORGE", "Phil", "Kevin"]
for user in new_users:
    user = user.title()
    if user in current_users:
        print (f"{user}, I am afraid you will need to change your name by deed poll")
    else:
        print (f"{user}, you are good to go")

print (new_users)