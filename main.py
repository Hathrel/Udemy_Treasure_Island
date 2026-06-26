import subprocess

# This is sloppy, I know. I wouldn't do this for a larger project, but for this project, I'm adding art as I create outcomes.
from art import * 

print("This is my implementation of the Treasure Island CYOA game found on Udemy's \"100 Days of Code(tm)\" course.")
print("ASCII art couresty of ascii.co.uk/art\n\n")
clear_screen_enabled = input("I have worked in the ability for each new \"scene\" to clear the screen and keep your terminal box clean.\n NOTE: This only works with Bash, Powershell, or a Linux terminal. Would you like to enable screen clearing? Y/N: ")
if clear_screen_enabled.upper() == "Y":
    clear_screen_enabled = True
else:
    clear_screen_enabled = False

def clear_screen():
    if clear_screen_enabled:
        subprocess.run(["clear"])

print(greeting)
while True:
    response1 = input("\n\nYou are on a white sand beach. The ocean's tide roars behind you. A dense, impassable wall of foliage stands before you. Which way do you go? Left/Right ").strip().lower()

    clear_screen()
    
    if response1 == "right":
        print(bee)
        print("\n\nYou wander to the right for a while, keeping between the water and the dense wall of jungle. The ground begins to slope upward steeply. Before long, you're tottering on the rocky edge of a cliff, and the jungle doesn't relent.\n\nSuddenly a bee buzzes out of the wood and heads straight toward you! You try to bat it away, but lose your footing and fall into a hole created by the sheer rock faces. Game Over.")
        clear_screen()
        break
    
    print(tree)
    response2 = input("\n\nYou wander to the left for a while, keeping between the water and the dense wall of jungle. The tide is rising and before long, your way is blocked by deep water. What do you do? Wait/Swim ").strip().lower() 
    
    clear_screen()

    if response2 == "swim":
        print(fish)
        print("\n\nYou strike out into the water and begin to paddle hard for the other side. You can just see the strip of sandy beach ahead and paddle hard toward it. Halfway across the stretch of writhing current, you begin to feel sharp stinging on your skin. As you swim it gets worse and worse until you realize you're being attacked by trout! It doesn't take long for the voracious fish to drag you to the sea. Game over.")
        clear_screen()
        break

    print(hourglass)
    response3 = input("\n\nYou decide to wait it out. It takes a few hours, but in time, the tide slips back and opens a pathway for you to continue. After rounding a long bend on the beach, you find a big rock outcropping jutting up from the sea and what appears to be a cave. You head inside and find yourself facing 3 doors, of three distinct colors. Which color door do you choose? Red/Yellow/Blue ").strip().lower()


    clear_screen()
