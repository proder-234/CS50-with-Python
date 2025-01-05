 # PROJECT TITLE: HANGMAN GAME
    #### Video Demo:  https://www.canva.com/design/DAGbULU_5_A/O2NH5cdrxkIHdYmTsP6s1Q/edit?ui=eyJEIjp7IlEiOnsiQSI6dHJ1ZX19fQ
    #### Description:
    Hangman Game in Python
    Welcome to the Python Hangman game! This project is built using Pygame. The objective of the game is to guess the hidden word by suggesting letters. You have a limited number of wrong guesses before the game ends.

    Features
    A graphical interface using Pygame to visualize the hangman and game state.
    Fetches a random word from an online word list hosted by MIT (http://www.mit.edu/~ecprice/wordlist.10000).
    Allows the player to guess letters, see incorrect guesses, and use a hint.
    Displays a "Game Over" screen with the option to restart the game.

    Installation
    Prerequisites
    Before running the game, ensure that Python 3.6+ and Pygame are installed on your system. You can install Pygame and any other necessary libraries using pip.

    Step 1: Clone the repository
    Clone the repository to your local machine:
    git clone https://github.com/yourusername/hangman-python.git
    cd hangman-python

    Step 2: Set up a virtual environment (Optional but recommended)
    Creating a virtual environment will keep your project dependencies isolated.

    Create a virtual environment:
    python3 -m venv venv

    Activate the virtual environment:
    On macOS/Linux:
    source venv/bin/activate
    On Windows:
    venv\Scripts\activate

    Step 3: Install required dependencies
    Once the virtual environment is activated, install the required dependencies:
    pip install -r requirements.txt
    This will install Pygame and requests, which are needed to run the game.

    Running the Game
    To start the game, run the main.py script:
    python main.py
    This will launch the Hangman game window, and you can start playing!

    Running Tests
    You can run tests using pytest. The test cases are located in the file test_project.py.

    Step 1: Install the test dependencies (if not already done)
    If you haven’t already installed the test dependencies, you can use the following command:
    pip install -r requirements.txt

    Step 2: Run the tests
    To run the tests using pytest, execute the following command:
    pytest


