#Now this is an alternate version of the exercise, now the user only has three chances you see

import random 
def guessing_game():
    n = 0
    print(f"""We are gonna generate a number between 1 and 10, lets see whether you can guess it.
    You only have 3 attempts okay""")
    number = random.randint(1,10)
    while n < 3:
        user_number = int(input())
        if user_number < number:
            n = n+1
            print(f"Attemtpt number{n}, too small")
            
        elif user_number > number:
            n = n+1
            print(f"Attempt number{n}, too big")
            
        else:
            print(f"Yeah that is the correct answer, the number is actually {number}")
            print(f"Do you wanna play again? Y or N")
            answer = input()
            if answer == 'y':
                guessing_game()
            elif answer == 'n':
                break    
        


#guessing_game()
#Just kidding, we weren't done with guessing just yet. 

#Okay now for the last one
animals = [
    "lion", "bee", "otter", "cat", "wolf",
    "emu", "shark", "ant", "panda", "fox",
    "duck", "yak", "owl", "snake", "rat",
    "deer", "frog", "orca", "bat", "goat",
    "seal", "mole", "horse", "toad", "ape",
    "swan", "pig", "crab", "hawk", "elk",
    "mouse", "pony", "worm", "kiwi", "ram",
    "dove", "lynx", "hen", "newt", "fish",
    "slug", "hare", "moth", "ibis", "cow"
]
animals = sorted(animals)
f_animals = list(filter(lambda animal: len(animal)<= 5, animals))
print(f_animals)


def guessing_game():
    print(f"Alright, let's play a little game you see. I'm gonna seleect a random animals and you are gonna tryand guess it, below are teh aniamls")
    print(f"{sorted(animals)}")
    random_beast = random.choice(f_animals)
    print(f"\nHere is you random beast: {random_beast}")
    print(f"You can press q to quit anytime okay")
    while True:
        user_animal = input()
        if user_animal == 'q':
            break
        else:
            if user_animal == random_beast:
                print(f"Congratulations, the animal was actually a {random_beast}")
                break
            elif user_animal < random_beast:
                print(f"Yeah not quite right, choose an earlier beast") 
            elif user_animal > random_beast:
                print(f"Not quite right, choose a later beast")



guessing_game()