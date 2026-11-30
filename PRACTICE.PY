import time
import winsound
import random

print("=== INITIALIZING BOSS MODE IN VS CODE ===")
name = input("Enter the Boss Name (Dad): ")
age = input("Enter your age: ")
mood = input("How are you doing today, King? ")

print("\nCasting a magic spell inside VS Code...")
time.sleep(1.5)

print("\n" + "*" * 50)
print(name.upper() + ", at " + age + ", you are pure royalty! Glad you are " + mood + ".")
print("You are Suhas's sunlight! This Is Magic!")
print("Created by Suhas Krishna Radhe Palli")
print("*" * 50 + "\n")

print("--- Playing the Father Theme Song ---")
time.sleep(1)

print("You are the hero, the shield, and the guide...")
try: winsound.Beep(523, 500)
except: pass
time.sleep(0.5)

print("Walking like a king with Suhas by your side...")
try: winsound.Beep(587, 500)
except: pass
time.sleep(0.5)

print("Legends never age, they just level up high...")
try: winsound.Beep(659, 500)
except: pass
time.sleep(0.5)

print("Shining like the sun across the whole sky!")
try: winsound.Beep(784, 600)
except: pass
time.sleep(0.8)

print("\nMIC DROP!\n")

print("--- ACTIVATING DAD SWAG SCANNER ---")
for percent in range(25, 125, 25):
    print("Scanning Legend Levels... " + str(percent) + "%")
    try: winsound.Beep(400 + (percent * 5), 150)
    except: pass
    time.sleep(0.4)

print("\nSCAN COMPLETE: ERROR 404 - TOO MUCH ATTITUDE TO HANDLE!")
print("Official Title Unlocked: " + name.upper() + " - THE UNSTOPPABLE TITAN\n")

secret = input("Quick Magic! Think of a number (1-10) and type it here: ")
print("Reading your mind through the keyboard...")
time.sleep(1.5)
print("BOOM! Your lucky number is " + secret + "... AND your luck is 1000% because of Suhas!\n")

print("--- LAUNCHING CELEBRATION FIREWORKS ---")
print("      . : .      ")
print("    . : * : .    ")
print("  . : * * * : .  ")
print("    ' : * : '    ")
print("      ' : '      \n")
try: winsound.Beep(900, 300)
except: pass

print("==========================================")
print("BONUS GAME: " + name.upper() + " VS. THE AI SYSTEM")
print("==========================================")
print("Pick your move: 1 = Thunder Strike, 2 = Royal Shield, 3 = Attitude Stare")
move = input("Enter 1, 2, or 3: ")

if move == "1":
    dad_move = "Thunder Strike"
elif move == "2":
    dad_move = "Royal Shield"
else:
    dad_move = "Attitude Stare"

ai_move = random.choice(["Laser Beam", "System Glitch", "Cyber Storm"])

print("\n" + name.upper() + " uses: " + dad_move)
time.sleep(1)
print("AI System uses: " + ai_move)
time.sleep(1.5)

print("\nCLASHING...")
for freq in range(300, 1100, 200):
    try: winsound.Beep(freq, 150)
    except: pass

print("\nWINNER: " + name.upper() + "! (Score: 1,000,000 - 0)")
print("AI System says: I surrender! Nobody beats Suhas's Dad!\n")
print("CREDITS: Game & Magic by Suhas Krishna python code dad pls tell did you like it or not")
