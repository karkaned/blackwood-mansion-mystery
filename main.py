# Your Name: Maksat Ermekov
# Date: November 26, 2026
# Module 10 - Final Project
# Main game controller for Blackwood Mansion Mystery

from detective import Detective
from chapter1_study import run_chapter1
from chapter2_drawing_room import run_chapter2
from chapter3_library import run_chapter3
from chapter4_basement import run_chapter4
from chapter5_ending import run_chapter5

# Global chapter routing table mapping chapter keys to chapter runner functions
CHAPTER_MAP = {
    "chapter1": run_chapter1,
    "chapter2": run_chapter2,
    "chapter3": run_chapter3,
    "chapter4": run_chapter4,
    "chapter5": run_chapter5,
}


def start_game():
    """Initializes the player object and runs the main chapter state loop."""
    print("==========================================")
    print("   WELCOME TO BLACKWOOD MANSION MYSTERY   ")
    print("==========================================")

    player_name = input("Enter your detective's name (or press Enter for 'Detective'): ").strip()
    if not player_name:
        player_name = "Detective"

    player = Detective(player_name)
    current_chapter = "chapter1"

    while current_chapter in CHAPTER_MAP:
        chapter_function = CHAPTER_MAP[current_chapter]
        current_chapter = chapter_function(player)

    if current_chapter == "victory":
        print("\n==========================================")
        print(f" CONGRATULATIONS, {player.name.upper()}! CASE SOLVED! ")
        print("==========================================")
        player.show_case_summary()
    else:
        print("\n==========================================")
        print("               GAME OVER                  ")
        print("==========================================")
        player.show_case_summary()


def main():
    """Allows replaying the adventure game after completion or game over."""
    while True:
        start_game()
        again = input("Would you like to play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you for playing Blackwood Mansion Mystery!")
            break


if __name__ == "__main__":
    main()