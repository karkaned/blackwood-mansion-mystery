# Your Name: Maksat Ermekov
# Date: November 26, 2026
# Module 10 - Final Project
# Chapter 5: The Ending

from detective import Detective


def review_case_notes(player):
    print("\nYou open your notebook and carefully review every clue.")
    player.show_case_summary()
    print("Every piece of evidence aligns. The investigation is officially closed!")


def accept_reward(player):
    print("\nThe Blackwood estate representative thanks you for solving the murder.")
    print("You graciously accept the reward for your detective work.")
    player.case_solved = True
    return "victory"


def write_final_report(player):
    print("\nYou sit down and write a detailed final report for the police.")
    print("With the culprit and murder weapon in custody, justice is served.")
    player.case_solved = True
    return "victory"


def run_chapter5(player=None):
    if player is None:
        player = Detective()

    print("\n=== CHAPTER 5: THE ENDING ===")
    print("Sirens wailed in the distance as the storm finally cleared,")
    print("revealing the truth beneath the shadows of Blackwood Mansion.")
    print("In the front hall, you hand the culprit and the murder weapon")
    print("over to the local authorities.")

    while True:
        print("\nHow would you like to conclude the case?")
        print("1. Review the case notes")
        print("2. Accept the reward from the estate")
        print("3. Write the final report")

        choice = input("Choose 1-3: ").strip()

        if choice == "1":
            review_case_notes(player)

        elif choice == "2":
            return accept_reward(player)

        elif choice == "3":
            return write_final_report(player)

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    run_chapter5()