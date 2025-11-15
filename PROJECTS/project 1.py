#THIS IS MY FIRST PROJECT
#PROJECT NAME : FAKE NEWS HEADLINE GENERATER

import random

subjects = [
    "MAHESH PAWAR",
    "MAULI GOBADE",
    "RITESH PATIL",
    "VIKAS DEVKAR"
]

actions = [

    "IPL",
    "ENJOY",
    "PLAYING",
    "EATS",
    "CELEBRATES"
]

places_or_things = [
    "AT BATHROOM",
    "IN THE STADIUM",
    "IN THE PARLIEMENT",
    "IN THE COLLEGE",
    "IN THE SCHOOL"
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    places_or_thing = random.choice(places_or_things)

    headline = f"BREAKING NEWS: {subject} {action} {places_or_thing}"
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (yes/no)").strip().lower()
    if user_input =="no":
        break

print("\nThanks for using fake breaking news headline generator.have a nice day")    

