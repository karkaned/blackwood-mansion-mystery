# Your Name: Maksat Ermekov
# Date: November 26, 2026
# Module 10 - Final Project
# Chapter 2: The Drawing Room

from detective import Detective


def interrogate_butler(player):
    print("\nYou question the nervous butler.")
    print("You compare the torn fabric with the cuff of his jacket.")
    print("The fabric matches his jacket! He admits he saw someone")
    print("fleeing toward the library and hands you the library key.")
    player.add_clue("Torn fabric matches the butler's jacket")
    player.add_item("Library Key")
    return "chapter3"


def accuse_butler(player):
    print("\nYou accuse the butler immediately without enough evidence.")
    print("You made a mistake!")
    print("The butler panics and locks you out of the drawing room.")
    print("You must return to the study to regroup.")
    player.record_mistake()
    return "chapter1"


def run_chapter2(player=None):
    if player is None:
        player = Detective()

    print("\n=== CHAPTER 2: THE DRAWING ROOM ===")
    print("The torn fabric leads you down a dimly lit corridor.")
    print("The remaining guests are gathered in the drawing room.")
    print("You encounter a nervous butler holding a silver candlestick.")

    while True:
        print("\nWhat would you like to do?")
        print("1. Interrogate the butler about the fabric")
        print("2. Accuse the butler immediately")
        print("3. Go back to the study")

        choice = input("Choose 1-3: ").strip()

        if choice == "1":
            return interrogate_butler(player)

        elif choice == "2":
            return accuse_butler(player)

        elif choice == "3":
            print("\nYou return to the study.")
            return "chapter1"

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    run_chapter2()