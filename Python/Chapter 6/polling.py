favourite_languages = {
    "dave":"c",
    "martin":"c#",
    "tim":"python",
    "bogdan":"python",
    "shazeen":"go"
}
poll_people = ["dave", "tim", "andy"]

for name in poll_people:
    if name in sorted(favourite_languages.keys()):
        print (f"{name.title()} thankyou for taking the poll")
    else:
        print (f"{name.title()} you still need to take the poll")