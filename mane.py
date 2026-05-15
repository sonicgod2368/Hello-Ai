print("hello! i am an Ai bot whats your name? : ")



name = input()


print(f"hello nice to meet you, {name}")


print("how are you feeling today, {name}? : (happy/sad") 
mood= input().lower()


if mood == "happy":
    print("thats great to hear! keep smiling :)")
elif mood == "sad":
    print("im sorry to hear that, if you want to talk about it im here for you")
else:    print("i didnt understand that, but i hope you have a good day anyway!")



print(f"it was nice talking to you, {name}! have a great day!  ")