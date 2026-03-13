# 1 - import the random module 
import random

# 2- Create Subjects 
subjects =[
    "Shhrukh Khan","Virat Kholi",
    "Nirmala Sitaraman","A Mumbai Cat",
    "A Group of Monkeys","Prime Minister Modi",
    "Auto Rickshaw Driver From Delhi"
]
actions =[
    "launches"," cancels","dances with","eats",
    "declares war on","orders","celebrates"
]
place_or_things =[
    "at Red fort","in Mumbai Local Train","a plate of samosa",
    "inside parliament","during IPL Match","at India Gate"
]
# 3 start the headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(place_or_things)

    headline = f"Breaking News : {subject} {action} {place_or_thing}"
    print("\n" + headline)

    user_input = input("\nDo you want another headline ? (yes/no)\n").strip().lower()
    if user_input =="no":
        break

# print goodbye message
print("\nThanks for using the Fake News Headline Generator")    
