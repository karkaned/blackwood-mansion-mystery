# Your Name: Maksat Ermekov
# Date: November 26, 2026
# Module 10 - Final Project
# Chapter 3: The Library

from detective import Detective


def search_bookshelves(player):
    print("\nYou search behind the towering oak bookshelves.")
    print("You discover a secret leather-bound diary.")
    print("The diary contains important financial records.")
    print("The records reveal a blackmail scheme leading to the basement.")
    player.add_clue("Secret diary with blackmail financial records")
    player.add_item("Secret Diary")
    return "chapter4"


def inspect_fireplace(player):
    print("\nYou inspect the dying embers in the fireplace.")
    print("You find the burnt ashes of an important financial document.")
    player.add_clue("Burnt document ashes in the library fireplace")


def wait_in_library(player):
    print("\nYou sit down in an armchair and wait.")
    print("Nothing happens, and you lose valuable investigation time.")
    player.record_mistake()


def run_chapter3(player=None):
    if player is None:
        player = Detective()

    print("\n=== CHAPTER 3: THE LIBRARY ===")
    print("The library key opens a heavy oak door that smells of old parchment.")
    print("Inside, you find a hidden wall safe standing wide open and empty.")

    while True:
        print("\nWhat would you like to do?")
        print("1. Search behind the bookshelves")
        print("2. Inspect the fireplace")
        print("3. Sit down and wait")
        print("4. Return to the drawing room")

        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            return search_bookshelves(player)

        elif choice == "2":
            inspect_fireplace(player)

        elif choice == "3":
            wait_in_library(player)

        elif choice == "4":
            print("\nYou return to the drawing room.")
            return "chapter2"

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    run_chapter3()