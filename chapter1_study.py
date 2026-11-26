# Your Name: Maksat Ermekov
# Date: November 26, 2026
# Module 10 - Final Project
# Chapter 1: The Study

from detective import Detective


def examine_body(player):
    print("\nYou examine Lord Blackwood's body.")
    print("You find a torn piece of fabric clutched in his hand.")
    print("This clue may help identify the killer.")
    player.add_clue("Torn piece of dark fabric")
    return "chapter2"


def check_windows(player):
    print("\nYou check the windows.")
    print("You find muddy footprints outside on the ledge.")
    player.add_clue("Muddy footprints outside the study window")


def search_desk(player):
    print("\nYou search the mahogany desk.")
    print("You discover a threatening letter addressed to Lord Blackwood.")
    player.add_clue("Threatening letter found in the desk")


def run_chapter1(player=None):
    if player is None:
        player = Detective()

    print("\n=== CHAPTER 1: THE STUDY ===")
    print("The grandfather clock struck midnight as the heavy rain")
    print("lashed against the windows of the gloomy study.")
    print("Lord Blackwood is lying dead on the floor.")
    print("The study door is locked from the inside.")

    while True:
        print("\nWhat would you like to do?")
        print("1. Examine the body")
        print("2. Check the windows")
        print("3. Search the desk")
        print("4. Leave the room and call the police")

        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            return examine_body(player)

        elif choice == "2":
            check_windows(player)

        elif choice == "3":
            search_desk(player)

        elif choice == "4":
            print("\nYou leave the mansion to call the police.")
            print("While you are gone, the killer escapes into the night. Game Over!")
            return "game_over"

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    run_chapter1()