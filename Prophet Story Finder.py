# Prophet Story Finder

# Dictionary of Prophets and their key stories
prophet_stories = {
    "Adam": "Prophet Adam (AS) was the first human created by Allah.",
    "Nuh": "Prophet Nuh (AS) built an ark and called people to worship Allah.",
    "Ibrahim": "Prophet Ibrahim (AS) showed great faith and trusted Allah.",
    "Musa": "Prophet Musa (AS) was given miracles and helped Bani Israel.",
    "Isa": "Prophet Isa (AS) was given many miracles by Allah.",
    "Muhammad": "Prophet Muhammad (PBUH) is the last Prophet of Allah."
}

print("Assalamu Alaikum!")
print("Welcome to Prophet Story Finder")
print("You can search for: Adam, Nuh, Ibrahim, Musa, Isa, Muhammad")

# Taking input from the user
name = input("Enter the name of a Prophet: ")

# Checking if the name is in the dictionary
if name in prophet_stories:
    print("Story:")
    print(prophet_stories[name])
else:
    print("Sorry, this Prophet name is not in our list.")