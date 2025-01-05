import pygame
import random
import sys
import requests

# Initialize Pygame
pygame.init()

# Set up the window dimensions
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Hangman Game")

# Define colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (150, 0, 0)
GREEN = (0, 128, 0)
SKYBLUE = (135, 206, 235)
GREY= (100, 100, 100)

# Font text sizes
FONT_LARGE = pygame.font.Font(None, 48)
FONT_MEDIUM = pygame.font.Font(None, 36)
FONT_SMALL = pygame.font.Font(None, 24)

# Function to fetch a random word from the URL
def get_random_word():
    url = "https://www.mit.edu/~ecprice/wordlist.10000"
    response = requests.get(url)

    if response.status_code == 200:
        word_list = response.text.split()

        if word_list:
            word = random.choice(word_list).lower()
            return word
        else:
            print("Word list is empty")
            return None
    else:
        print(f"Failed to retrieve the webpage.")
        return None

# Function to draw the hangman figure based on remaining lives
def draw_hangman(screen, lives):
    # Base structure of the hangman (gallows)
    pygame.draw.line(screen, WHITE, (100, 500), (300, 500), 5)
    pygame.draw.line(screen, WHITE, (200, 500), (200, 100), 5)
    pygame.draw.line(screen, WHITE, (200, 100), (350, 100), 5)
    pygame.draw.line(screen, WHITE, (350, 100), (350, 150), 5)

    # Draw parts of the hangman figure based on lives remaining
    if lives < 6:
        pygame.draw.circle(screen, WHITE, (350, 180), 30, 5)  # Head
    if lives < 5:
        pygame.draw.line(screen, WHITE, (350, 210), (350, 350), 5)  # Body
    if lives < 4:
        pygame.draw.line(screen, WHITE, (350, 250), (300, 300), 5)  # Left leg
    if lives < 3:
        pygame.draw.line(screen, WHITE, (350, 250), (400, 300), 5)  # Right leg
    if lives < 2:
        pygame.draw.line(screen, WHITE, (350, 350), (300, 450), 5)  # Left arm
    if lives < 1:
        pygame.draw.line(screen, WHITE, (350, 350), (400, 450), 5)  # Right arm

# Function to reset the game state
def reset_game():
    word = get_random_word()  # Get a random word
    guesses = ["_"] * len(word)  # Initialize the guesses with underscores
    wrong_guesses = []  # List to store incorrect guesses
    lives = 6  # Start with 6 lives
    game_over = False
    won = False
    hint_used = False
    hint_button = pygame.Rect(650, 90, 100, 40)
    return word, guesses, wrong_guesses, lives, game_over, won, hint_used, hint_button

# Function to use a hint and reveal a random letter in the word
def use_hint(word, guesses, hint_used):
    if not hint_used and "_" in guesses:
        hidden_indices = [i for i, guess in enumerate(guesses) if guess == "_"]
        reveal_index = random.choice(hidden_indices)
        guesses[reveal_index] = word[reveal_index]
        hint_used = True
    return guesses, hint_used

# Function to handle the letter guess logic
def guess_letter(letter, word, guesses, wrong_guesses, lives):
    if letter in word:
        # If the guessed letter is in the word, update the guesses
        for i, char in enumerate(word):
            if char == letter:
                guesses[i] = letter

        # Check if the player has won
        if "_" not in guesses:
            return guesses, wrong_guesses, lives, True, True  # Game over with a win

    else:
        # If the letter is not in the word, reduce lives
        if letter not in wrong_guesses:
            wrong_guesses.append(letter)
            lives -= 1

            # Check if the player has lost
            if lives == 0:
                return guesses, wrong_guesses, lives, True, False  # Game over with a loss

    return guesses, wrong_guesses, lives, False, False  # Continue the game

def draw_hint_button(screen, hint_button, hint_used):
    hint_color = WHITE if not hint_used else GREY
    pygame.draw.rect(screen, hint_color, hint_button)
    hint_text = FONT_MEDIUM.render("HINT", True, BLACK)
    screen.blit(hint_text, (hint_button.x + (hint_button.width - hint_text.get_width()) // 2,
                           hint_button.y + (hint_button.height - hint_text.get_height()) // 2))

# Main game loop
def main():
    word, guesses, wrong_guesses, lives, game_over, won, hint_used, hint_button = reset_game()

    while True:
        screen.fill(SKYBLUE)  # Set the background color

        title_surface = FONT_LARGE.render("Welcome To Hangman Game", True, WHITE)
        screen.blit(title_surface, (WINDOW_WIDTH // 2 - title_surface.get_width() // 2 + 2, 20))

        # Handle events (user input)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                # If the user clicks the hint button, use the hint
                if hint_button.collidepoint(event.pos) and not hint_used and not game_over:
                    guesses, hint_used = use_hint(word, guesses, hint_used)

            if event.type == pygame.KEYDOWN:
                if not game_over:
                    if event.key >= pygame.K_a and event.key <= pygame.K_z:
                        letter = chr(event.key)
                        guesses, wrong_guesses, lives, game_over, won = guess_letter(letter, word, guesses, wrong_guesses, lives)
                else:
                    # If the game is over, pressing space restarts the game
                    if event.key == pygame.K_SPACE:
                        word, guesses, wrong_guesses, lives, game_over, won, hint_used, hint_button = reset_game()

        draw_hangman(screen, lives)

        word_surface = FONT_LARGE.render(" ".join(guesses), True, WHITE)
        screen.blit(word_surface, (430, 400))

        wrong_guesses_text = "Wrong guesses: " + " ".join(wrong_guesses)
        wrong_surface = FONT_MEDIUM.render(wrong_guesses_text, True, BLACK)
        screen.blit(wrong_surface, (430, 450))

        lives_surface = FONT_MEDIUM.render(f"Lives: {lives}", True, WHITE)
        screen.blit(lives_surface, (400, 65))

        draw_hint_button(screen, hint_button, hint_used)

        if game_over:
            # If the game is over, display the appropriate message
            if won:
                message1 = "You Won!"
                message2 = "Press SPACE to play again"
                color = GREEN
            else:
                message1 = "Game Over!"
                message2 = f"The word was {word}. Press SPACE to play again"
                color = RED

            message1_surface = FONT_MEDIUM.render(message1, True, color)
            message2_surface = FONT_MEDIUM.render(message2, True, color)

            screen.blit(message1_surface, (WINDOW_WIDTH // 2 - message1_surface.get_width() // 2, 530))
            screen.blit(message2_surface, (WINDOW_WIDTH // 2 - message2_surface.get_width() // 2, 555))

        pygame.display.flip()  # Update the display

if __name__ == "__main__":
    main()
