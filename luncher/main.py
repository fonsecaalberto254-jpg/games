import adventure_game_1232
import t
import my_selection_2342
import sys as exit
print("updated 2/5/2026")
print("added: random_game")
print()
choice=input("press enter to continue or type 'credits' to view credits: ")
if choice=="credits":
    print("credits: made by Bryan Fonseca")
    input("press enter to continue: ")

class mainmenu():
    def menu():
        print("|welcome to code drive|")
        print("|selection choices are as followed|")
        print("|1. RPG|")
        print("|2. RANDGAME|")
        GC=input("enter your choice: ")
        if GC.upper()=="RPG":
            pass
        if GC.upper()=="RANDGAME":
            my_selection_2342.choices.select()
mu=mainmenu
mu.menu()