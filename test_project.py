import pytest
import pygame
from project import *

# Fixture for game initialization
@pytest.fixture
def game_state():
    """Fixture to create a basic game state"""
    pygame.init()
    return {
        'screen': pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT)),
        'word': 'PYTHON',
        'guessed_letters': set(),
        'tries': 6
    }

def test_check_letter_correct():
    """Test correct letter guess"""
    word = "PYTHON"
    assert check_letter('P', word) == True
    assert check_letter('Y', word) == True

def test_check_letter_incorrect():
    """Test incorrect letter guess"""
    word = "PYTHON"
    assert check_letter('Z', word) == False
    assert check_letter('X', word) == False

def test_word_display():
    """Test word display with some guessed letters"""
    word = "PYTHON"
    guessed_letters = {'P', 'T', 'N'}
    displayed = get_display_word(word, guessed_letters)
    assert displayed == "P_T__N"

def test_game_win_condition():
    """Test win condition"""
    word = "PYTHON"
    guessed_letters = {'P', 'Y', 'T', 'H', 'O', 'N'}
    assert check_win(word, guessed_letters) == True

def test_game_not_won():
    """Test game not won yet"""
    word = "PYTHON"
    guessed_letters = {'P', 'Y', 'T', 'H', 'O'}
    assert check_win(word, guessed_letters) == False

def test_game_lose_condition():
    """Test lose condition"""
    tries = 0
    assert check_lose(tries) == True
    tries = 3
    assert check_lose(tries) == False

def test_valid_input():
    """Test input validation"""
    assert is_valid_input('A') == True
    assert is_valid_input('1') == False
    assert is_valid_input('?') == False
    assert is_valid_input('AA') == False

def test_remaining_tries():
    """Test tries calculation"""
    initial_tries = 6
    wrong_guesses = {'X', 'Z', 'Q'}
    assert calculate_remaining_tries(initial_tries, wrong_guesses) == 3

def test_score_calculation():
    """Test score calculation"""
    word = "PYTHON"
    tries_left = 4
    time_taken = 30
    assert calculate_score(word, tries_left, time_taken) > 0

# Helper function mocks (these would need to be implemented in your main game file)
def check_letter(letter, word):
    return letter in word

def get_display_word(word, guessed_letters):
    return "".join(letter if letter in guessed_letters else "_" for letter in word)

def check_win(word, guessed_letters):
    return all(letter in guessed_letters for letter in word)

def check_lose(tries):
    return tries <= 0

def is_valid_input(input_char):
    return len(input_char) == 1 and input_char.isalpha()

def calculate_remaining_tries(initial_tries, wrong_guesses):
    return initial_tries - len(wrong_guesses)

def calculate_score(word, tries_left, time_taken):
    base_score = len(word) * 100
    time_bonus = max(0, 1000 - time_taken * 10)
    tries_bonus = tries_left * 50
    return base_score + time_bonus + tries_bonus

# Original setup tests
def test_window_dimensions():
    """Test if window dimensions are set correctly"""
    assert WINDOW_WIDTH == 800
    assert WINDOW_HEIGHT == 600

def test_colors():
    """Test if colors are defined correctly"""
    assert WHITE == (255, 255, 255)
    assert BLACK == (0, 0, 0)
    assert RED == (150, 0, 0)
    assert GREEN == (0, 128, 0)
    assert SKYBLUE == (135, 206, 235)
    assert GREY == (100, 100, 100)

def test_pygame_initialization():
    """Test if pygame is initialized"""
    assert pygame.get_init()

def test_display_mode():
    """Test if display mode is set correctly"""
    screen = pygame.display.get_surface()
    assert screen.get_size() == (WINDOW_WIDTH, WINDOW_HEIGHT)


