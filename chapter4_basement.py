# Your Name: Maksat Ermekov
# Date: November 26, 2026
# Module 10 - Final Project
# Chapter 4: The Basement

from detective import Detective


def confront_suspect(player):
    print("\nYou step into the light and confront the suspect.")
    print("You present the financial records from the secret diary.")
    print("Realizing the blackmail scheme is exposed, the suspect confesses!")
    print("You secure the murder weapon and escort the culprit upstairs.")
    player.add_clue("Culprit confession and recovered murder weapon")
    player.add_item("Murder Weapon (Evidence)")
    return "chapter5"


def sneak_behind_suspect(player):
    print("\nYou try to sneak up behind the suspect in the dark.")
    print("Unfortunately, you slip on the damp stone floor.")
    print("Your action fails, though the suspect remains cornered in the basement.")
    player.record_mistake()


def run_chapter4(player=None):
    if player is None:
        player = Detective()

    print("\n=== CHAPTER 4: THE BASEMENT ===")
    print("The diary points directly to the mansion's dark basement.")
    print("You descend the creaking wooden stairs quietly.")
    print("At the bottom, you catch someone trying to hide the murder weapon.")

    while True:
        print("\nWhat would you like to do?")
        print("1. Confront the suspect and show the evidence")
        print("2. Try to sneak up behind the suspect")
        print("3. Go back upstairs to the library")

        choice = input("Choose 1-3: ").strip()

        if choice == "1":
            return confront_suspect(player)

        elif choice == "2":
            sneak_behind_suspect(player)

        elif choice == "3":
            print("\nYou return upstairs to the library.")
            return "chapter3"

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    run_chapter4()