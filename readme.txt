================================================================================
TECHNICAL DOCUMENTATION: BLACKWOOD MANSION MYSTERY (ADVENTURE GAME)
Author: Maksat Ermekov
Course: Computer Science - Module 10 Final Project
Date: November 26, 2026
================================================================================

1. WHERE THE CODE IS HOSTED
--------------------------------------------------------------------------------
The source code and documentation for this project are hosted in a public
GitHub repository (uncompressed/non-zipped):
Repository URL: https://github.com/karkaned/blackwood-mansion-mystery
(Note: Replace with your exact repository link after pushing the final commit.)

The final submission package is also archived as a single ZIP file containing
all Python modules and this readme.txt file for LMS submission.


2. EXTERNAL SERVICES
--------------------------------------------------------------------------------
This application does not rely on any external web services, third-party APIs,
cloud databases, or external Python packages. It runs 100% locally using only
the standard Python runtime environment.


3. LANGUAGES AND TECHNOLOGIES
--------------------------------------------------------------------------------
- Programming Language: Python 3 (Python 3.8 or higher recommended)
- Paradigm: Procedural & Object-Oriented Programming (OOP)
- Standard Library Modules: None required beyond built-in Python I/O (input/print)
  and standard data structures (lists, dictionaries, strings).
- Version Control: Git & GitHub


4. SYSTEM REQUIREMENTS AND SUPPORTED APPLICATIONS
--------------------------------------------------------------------------------
- Operating Systems: Windows 10/11, macOS, or Linux (Ubuntu/Debian/etc.)
- Hardware Requirements: Minimal (any standard PC capable of running Python 3;
  < 5 MB disk space, < 50 MB RAM).
- Supported Applications / IDEs:
  - Command Prompt / PowerShell / Windows Terminal
  - macOS Terminal / Linux Bash Shell
  - Visual Studio Code (VS Code)
  - PyCharm or IDLE


5. CODING / NAMING CONVENTIONS
--------------------------------------------------------------------------------
The codebase follows standard Python PEP 8 style guidelines:
- File / Module Names: lowercase with underscores (snake_case), organized by
  responsibility and chapter order:
    * main.py
    * detective.py
    * chapter1_study.py
    * chapter2_drawing_room.py
    * chapter3_library.py
    * chapter4_basement.py
    * chapter5_ending.py
    * readme.txt
- Class Names: CapitalizedWords / PascalCase (e.g., Detective).
- Function & Variable Names: lowercase with underscores / snake_case
  (e.g., run_chapter1, examine_body, add_clue, current_chapter).
- Constants / Global Mappings: UPPERCASE_WITH_UNDERSCORES (e.g., CHAPTER_MAP).
- Standalone Entry Guards: Every module includes `if __name__ == "__main__":`
  so individual chapters can be tested independently without launching the full
  game.


6. HOW TO RUN / BUILD / DEPLOY THE PROGRAM
--------------------------------------------------------------------------------
- Build Step: Python is an interpreted language, so no compilation or build
  step is required.
- Deployment / Setup:
  1. Clone the repository from GitHub or extract the submitted ZIP archive into
     a single local folder.
  2. Verify that all seven .py files reside in the exact same directory so
     cross-module imports resolve properly.
- Running via Terminal / Command Prompt:
  Navigate to the project directory and execute:
      python main.py
  (On macOS/Linux, use `python3 main.py` if `python` points to Python 2.)


7. AN OVERVIEW OF THE ARCHITECTURE
--------------------------------------------------------------------------------
The project uses a modular, state-driven architecture separated into three
logical layers:

A. Entry Point & State Router (`main.py`)
   - Holds the global `CHAPTER_MAP` dictionary that maps string chapter keys
     ("chapter1" through "chapter5") to their respective runner functions.
   - Instantiates a single `Detective` object (`player`) at the start of a session
     and passes it across chapters so clues, items, and mistakes persist.
   - Runs a central `while` loop that transitions between chapters based on the
     string returned by each chapter function, terminating on "victory" or
     "game_over".

B. Player State Model (`detective.py`)
   - Defines the `Detective` class.
   - Attributes: `name` (str), `clues` (list), `inventory` (list), `mistakes`
     (int), and `case_solved` (bool).
   - Methods: `add_clue()`, `add_item()`, `has_item()`, `has_clue()`,
     `record_mistake()`, and `show_case_summary()`.

C. Chapter Modules (`chapter1_study.py` - `chapter5_ending.py`)
   - Each chapter is isolated in its own Python file and exposes a primary
     `run_chapterX(player=None)` function along with helper action functions
     (e.g., `examine_body`, `interrogate_butler`, `search_bookshelves`,
     `confront_suspect`, `write_final_report`).
   - Chapter navigation supports forward progression, backtracking to previous
     rooms (e.g., returning from Chapter 2 to Chapter 1), failure states
     ("game_over"), and final completion ("victory").


8. HOW TO START THE PROGRAM (START THE GAME)
--------------------------------------------------------------------------------
1. Open a terminal (or VS Code integrated terminal) in the folder containing
   `main.py`.
2. Run the command:
       python main.py
3. When prompted, type your detective's name and press Enter (or simply press
   Enter to use the default name "Detective").
4. Read the narrative text for Chapter 1 and enter the number corresponding to
   your chosen action (e.g., 1, 2, 3, or 4), then press Enter.
5. Continue investigating rooms, collecting clues, and interrogating suspects
   until you solve the murder or reach a Game Over screen.
6. At the end of the game, enter `y` to play again or `n` to exit.
================================================================================