import random
def check_quit(check):
    if check == "Q"or check == "q":
        exit()
def story_print(listname):
    story = random.choice(listname)
    print(story)

print("""
      Welcome to Mad Libs Game
 If you wanna quit anywhere write (Q)

      🎮 MAD LIBS GAME RULES

1. Enter a name.
2. Choose the gender of the character: Male or Female.
3. Enter the name of the character's wife or husband.
4. Enter any funny or random action.
5. The game will randomly choose a story and use your answers to complete it.
6. Read the final story and enjoy the result! 😂
7. After the story ends, choose whether you want to play again.

Have fun and create hilarious stories! 😄
"""
      
      )
while True:
     
    name = input("Enter a name: ")
    check_quit(name)
    while True:
         
        gender = input((f"What's the Gender of {name} (Male/Female): ")).lower()
        check_quit(gender)
        if gender == "male":
            wife = input("Enter a Female name (wife😂): ")
            check_quit(wife)
            action = input("Enter an action: ")
            check_quit(action)
            male_story = [
                f"One morning, {name} woke up and saw his wife {wife} {action}. He was so confused that he went back to sleep. 😂",
                f"{name} came home after a long day and found his wife {wife} {action}. He stood at the door wondering what was happening. 😆",
                f"One day, {name} was looking for his phone when he suddenly saw his wife {wife} {action}. He completely forgot about his phone. 😂",
                f"{name} was enjoying a peaceful afternoon until he noticed his wife {wife} {action}. That peaceful afternoon ended immediately. 🤣",
                f"Late at night, {name} heard a strange noise. When he went to check, he found his wife {wife} {action}. He quietly walked back to his room. 😁"

            ]
            story_print(male_story)
            break

        elif gender == "female":
            husband = input("Enter a male name (husband😂): ")
            check_quit(husband)
            action = input("Enter an action: ")
            check_quit(action)
            female_story = [
                f"One morning, {name} woke up and saw her husband {husband} {action}. She was so confused that she decided to go back to sleep. 😂",
                f"{name} came home after a long day and found her husband {husband} {action}. She stood at the door wondering what was happening. 😆",
                f"One day, {name} was looking for her phone when she suddenly saw her husband {husband} {action}. She completely forgot about her phone. 😂",
                f"{name} was enjoying a peaceful afternoon until she noticed her husband {husband} {action}. That peaceful afternoon ended immediately. 🤣",
                f"Late at night, {name} heard a strange noise. When she went to check, she found her husband {husband} {action}. She quietly walked back to her room. 😁"
            ]
            story_print(female_story)
            break
        else:
            print("please choose (Male or Female)")
            continue

    while True:

            user = input("DO YOU WANNA PLAY AGAIN (Y/N): ").lower()
            if user == "n":
                print("Thanks for playing our game..")
                exit()
            elif user == "y":
                break
            else:
                print("your press wrong key")
                continue






