prompt = "Say something or type 'quit' to quit\n"
message = ""
active = True
while active:
    message = input(prompt)
    if message != "quit":
        print (message)
    else:
        active = False