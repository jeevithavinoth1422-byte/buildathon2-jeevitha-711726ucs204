import pygame
import random
import time

pygame.init()

# Window
WIDTH, HEIGHT = 900, 550
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Typing Speed Racer")

# Colors
WHITE = (255, 255, 255)
BLACK = (30, 30, 30)
GREEN = (0, 200, 100)
RED = (230, 60, 60)
YELLOW = (255, 200, 0)
BLUE = (50, 120, 255)
GREY = (200, 200, 200)
ROAD = (60, 60, 60)

# Fonts
font_big = pygame.font.SysFont("arial", 42, bold=True)
font_mid = pygame.font.SysFont("arial", 32)
font_small = pygame.font.SysFont("arial", 24)

# Words
WORDS = ["python", "computer", "keyboard", "speed", "racer", "college",
         "program", "typing", "winner", "game", "student", "project",
         "laptop", "mouse", "screen", "coding", "future", "learn",
         "brave", "quick", "smart", "happy", "energy", "power"]

clock = pygame.time.Clock()

def get_new_word():
    return random.choice(WORDS)

def draw_car(x, y):
    # Simple car using shapes - no image needed
    pygame.draw.rect(screen, RED, (x, y, 110, 45), border_radius=10)
    pygame.draw.rect(screen, BLUE, (x+20, y-20, 60, 25), border_radius=8)
    pygame.draw.circle(screen, BLACK, (x+25, y+45), 14)
    pygame.draw.circle(screen, WHITE, (x+25, y+45), 6)
    pygame.draw.circle(screen, BLACK, (x+85, y+45), 14)
    pygame.draw.circle(screen, WHITE, (x+85, y+45), 6)

def main():
    word = get_new_word()
    typed = ""
    score = 0
    correct_chars = 0
    total_chars = 0
    car_x = 50
    start_time = time.time()
    game_time = 60  # 60 seconds
    running = True
    game_over = False

    while running:
        elapsed = time.time() - start_time
        remaining = int(game_time - elapsed)

        if remaining <= 0:
            game_over = True

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if not game_over and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    typed = typed[:-1]
                elif event.key == pygame.K_RETURN:
                    pass
                else:
                    if event.unicode.isalpha():
                        typed += event.unicode.lower()
                        total_chars += 1
                        # Check correct character
                        if len(typed) <= len(word) and typed[-1] == word[len(typed)-1]:
                            correct_chars += 1

                        # Word completed correctly
                        if typed == word:
                            score += 10
                            car_x += 70
                            if car_x > 700:
                                car_x = 700
                            word = get_new_word()
                            typed = ""
                        # Wrong word - reset if length exceeded
                        elif len(typed) >= len(word):
                            typed = ""

                # Space to skip word
                if event.key == pygame.K_SPACE:
                    typed = ""

        # --- Drawing ---
        screen.fill(WHITE)

        # Top bar
        pygame.draw.rect(screen, BLACK, (0, 0, WIDTH, 70))
        time_text = font_small.render(f"Time: {max(0, remaining)}s", True, YELLOW)
        score_text = font_small.render(f"Score: {score}", True, WHITE)
        screen.blit(time_text, (30, 25))
        screen.blit(score_text, (750, 25))

        if game_over:
            # Game Over Screen
            accuracy = round((correct_chars / total_chars * 100), 1) if total_chars > 0 else 0
            wpm = round((correct_chars / 5) / 1, 1)  # 60 sec = 1 min

            over = font_big.render("RACE FINISHED!", True, BLACK)
            s1 = font_mid.render(f"Final Score: {score}", True, GREEN)
            s2 = font_mid.render(f"Accuracy: {accuracy}%", True, BLUE)
            s3 = font_mid.render(f"Speed: {wpm} WPM", True, RED)
            s4 = font_small.render("Press X to Close", True, BLACK)

            screen.blit(over, (300, 150))
            screen.blit(s1, (330, 230))
            screen.blit(s2, (330, 280))
            screen.blit(s3, (330, 330))
            screen.blit(s4, (350, 410))

            keys = pygame.key.get_pressed()
            if keys[pygame.K_x]:
                running = False

        else:
            # Word to type
            title = font_small.render("Type this word:", True, BLACK)
            screen.blit(title, (350, 110))
            word_text = font_big.render(word, True, BLUE)
            screen.blit(word_text, (350, 150))

            # Typed text - green if correct
            color = GREEN if word.startswith(typed) else RED
            typed_text = font_mid.render(typed, True, color)
            screen.blit(typed_text, (350, 220))

            hint = font_small.render("Tip: SPACE = Skip word | BACKSPACE = Delete", True, GREY)
            screen.blit(hint, (250, 270))

            # Road
            pygame.draw.rect(screen, ROAD, (0, 350, WIDTH, 120))
            # Road lines
            for i in range(0, WIDTH, 80):
                pygame.draw.rect(screen, YELLOW, (i, 405, 40, 8))

            # Finish line
            pygame.draw.rect(screen, WHITE, (780, 350, 10, 120))
            flag = font_small.render("FINISH", True, BLACK)
            screen.blit(flag, (760, 320))

            # Car
            draw_car(car_x, 360)

        pygame.display.update()
        clock.tick(60)

    pygame.quit()

main()