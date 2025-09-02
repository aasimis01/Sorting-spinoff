# Write code below 💖
print(" Q1) Do you like Dawn or Dusk? ")
ans1 = int(input("Enter your answer (1-2): "))
sorting_hat = {"Gryffindor": 0, "Ravenclaw": 0, "Hufflepuff": 0, "Slytherin": 0}
if ans1 == 1:
    print("1) Dawn")
    sorting_hat["Gryffindor"] += 1
    sorting_hat["Ravenclaw"] += 1
elif ans1 == 2:
    print("2) Dusk")
    sorting_hat["Hufflepuff"] += 1
    sorting_hat["Slytherin"] += 1
else:
    print("Wrong input")
print("""Q2) When I’m dead, I want people to remember me as:
    1) The Good
    2) The Great
    3) The Wise
    4) The Bold""")
ans2 = int(input("Enter your answer (1-4): "))
if ans2 == 1:
    sorting_hat["Hufflepuff"] += 2
elif ans2 == 2:
    sorting_hat["Slytherin"] += 2
elif ans2 == 3:
    sorting_hat["Ravenclaw"] += 2
elif ans2 == 4:
    sorting_hat["Gryffindor"] += 2
else:
    print("Wrong Input")
print("""Q3) Which kind of instrument most pleases your ear?
    1) The violin           
    2) The trumpet
    3) The piano
    4) The drum""")
ans3 = int(input("Enter your answer (1-4): "))
if ans3 == 1:
    sorting_hat["Slytherin"] += 3
elif ans3 == 2:
    sorting_hat["Hufflepuff"] += 3
elif ans3 == 3:
    sorting_hat["Ravenclaw"] += 3
elif ans3 == 4:
    sorting_hat["Gryffindor"] += 3
else:
    print("Wrong Input")
print(max(sorting_hat, key=sorting_hat.get))
print(sorting_hat)
