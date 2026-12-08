import textwrap
def main():
    print("Black Rose\n\n")
    story_baseline = """It is a cold night in Chicago; the sun has stopped showing its rays of sunlight through the rooftops of the busy city. Snow is trickling down your face as you close-up shop. It is a bit hard to do, since you are carrying your sister’s birthday bouquet. It almost glistens as its dark almost black hues look so rich and shiny. Nevertheless, you need to hurry and go home, as her surprise birthday party is tomorrow evening. While fidgeting with the lock, you sense something nearby. Hearing a loud crack behind you. You quickly turn around to see who or what was there, but no one is there. The street is eerily silent and still, unwavering any light, just the dim streetlight you have complained for over 2 years to get fixed. With your waivered and scared state of mind, you walk briskly to your car, hoping to quickly get home. As you walk the quiet street, you reach for your car handle, and suddenly your legs seem to buckle under your, roughing and scuffing up your knees, A slight sting and warm sensation on the back of your head and before you know it, you cant seem to keep your eyes open. The last thing you can see is black rubber boots, as your eyes no longer blink open...\n\n\n """
    format = textwrap.fill(story_baseline.strip(), width=160)
    print (format)
    input("\n[Press Enter to continue]\n")

    print ("-*a couple hours later*-\n\n")
    input("\n")
    print ("*Ring* *Ring* *Ring*\n")

    while True:
        story_beginning = """You shoot awake at the sound of you very annoying phone rining on and on. “It’s my day off what do they want now?!” You struggle to decide whether or not pick up the phone.\n """
        format_1 = textwrap.fill(story_beginning.strip(), width=160)
        print (format_1)
        print ( " A- You let the phone die off and doze back off to sleep")
        print ( " B- You pick up the phone begrudgingly about to curse out whoever is on the other line.")
        print (" C- You let the phone finish ringing and wait to see if it rings again in a couple minutes.")
    
        print ("You decide to...\n")
        option1 = input("You decide to... (A, B, or C):")
        if option1 == "A":
         story_end1 = """The day goes by as normal, and you spend your birthday shopping for new clothing and figurines! You go back home to a pleasant surprise party, but everyone seems to be a bit off, you ask, “What’s wrong?” Your friends exclaim that, “Stella isn’t here and hasn't been here for a good while, and she is not a no show, especially for you.” You begin to panic and your mind goes to the worst-case scenario. You all decide to contact the police, and then they file a missing person's case. After that it went cold, sometimes, you wonder if that phone call that morning meant anything at all\n"""
         format_2 = textwrap.fill(story_end1.strip(), width=160)
         print(format_2)
         print("\n BAD ENDING: You missed the call\n")

        retry = input("\n Do you want to restart? (y/n):")
        if retry == "y":
            continue
        else: 
         print("GAME OVER")
        break

















main()