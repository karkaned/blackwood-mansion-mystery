# Your Name: Maksat Ermekov
# Date: November 26, 2026
# Module 10 - Final Project
# Class definition for the player's detective state


class Detective:
    """Represents the private investigator and tracks clues, items, and progress."""

    def __init__(self, name="Detective"):
        self.name = name
        self.clues = []
        self.inventory = []
        self.mistakes = 0
        self.case_solved = False

    def add_clue(self, clue):
        if clue not in self.clues:
            self.clues.append(clue)
            print(f"[Clue Added]: {clue}")
        else:
            print(f"[Note]: You have already recorded '{clue}'.")

    def add_item(self, item):
        if item not in self.inventory:
            self.inventory.append(item)
            print(f"[Item Acquired]: {item}")

    def has_item(self, item):
        return item in self.inventory

    def has_clue(self, clue):
        return clue in self.clues

    def record_mistake(self):
        self.mistakes += 1

    def show_case_summary(self):
        print("\n--- CASE FILE SUMMARY ---")
        print(f"Investigator: {self.name}")
        print(f"Mistakes made: {self.mistakes}")
        print("Clues collected:")
        if self.clues:
            for clue in self.clues:
                print(f"  - {clue}")
        else:
            print("  (None)")

        print("Inventory:")
        if self.inventory:
            for item in self.inventory:
                print(f"  - {item}")
        else:
            print("  (Empty)")
        print("-------------------------\n")